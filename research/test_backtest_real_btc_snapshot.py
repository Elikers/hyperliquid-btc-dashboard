import json
import unittest
from datetime import datetime,timezone

from research.backtest_real_btc_snapshot import (
    backtest_research, validated_candles, select_raw_snapshots,
    _exit_simulation, _exit_simulation_next_open,
    _summarize_next_open_sensitivity, decode_snapshot_zip,
    fetch_latest_snapshots, SOURCE)
from research.factors import STEPS


def synthetic():
    # Real replay is performed from a GitHub market-data archive, never this fixture.
    length={"15m":1700,"30m":850,"1h":650}
    base=1792972800000
    return {tf:{
        "market":"HYPERLIQUID:BTCUSDC.P","coin":"BTC",
        "source":SOURCE,"timeframe":tf,
        "researchOnly":True,"viprasolVerified":False,"discordEligible":False,
        "capturedAtUtc":datetime.fromtimestamp(
            (base+1700*STEPS["15m"]+10000)/1000,timezone.utc).isoformat(),
        "closedCandles":[{"t":base+i*step,"T":base+(i+1)*step-1,
                          "o":100+i/100,"h":101+i/100,
                          "l":99+i/100,"c":100+i/100,"v":10}
                        for i in range(n)],
        "lastCloseMs":base+n*step-1,
    } for tf,(n,step) in ((tf,(length[tf],STEPS[tf])) for tf in length)}


class RealHistoricalResearchTests(unittest.TestCase):
    def test_reject_mixed_capture_instants(self):
        sample=synthetic()
        sample["1h"]["capturedAtUtc"]="2026-11-22T00:00:00+00:00"
        with self.assertRaises(ValueError):
            validated_candles(sample)

    def test_reject_trading_flags(self):
        sample=synthetic()
        sample["15m"]["discordEligible"]=True
        with self.assertRaises(ValueError):
            validated_candles(sample)

    def test_snapshot_artifacts_only_main_and_run_match(self):
        items=[
            {"id":1,"name":"btc-research-candles-10","expired":False,
             "created_at":"2026-11-21T23:00:00Z","workflow_run":{"id":10,"head_branch":"main"}},
            {"id":2,"name":"btc-paper-evidence-11","expired":False,
             "created_at":"2026-11-21T23:00:00Z","workflow_run":{"id":11,"head_branch":"main"}},
            {"id":3,"name":"btc-research-candles-22","expired":False,
             "created_at":"2026-11-21T23:00:00Z","workflow_run":{"id":22,"head_branch":"feature"}}
        ]
        self.assertEqual([x[1] for x in select_raw_snapshots(items)],[1])

    def test_long_intrabar_stop_precedes_target(self):
        candidate={"hypotheticalDirection":"LONG","hypotheticalRiskLadder":{
            "entry":100,"stop":99,"targets":[101,102,103]}}
        out=_exit_simulation(candidate,[{"o":100,"h":105,"l":98}])
        self.assertEqual(out["status"],"SL")
        self.assertEqual(out["grossR"],-1)
        self.assertLess(out["oneWayCostsNetR"]["7"],-1)

    def test_gap_open_is_adversely_priced(self):
        candidate={"hypotheticalDirection":"LONG","hypotheticalRiskLadder":{
            "entry":100,"stop":99,"targets":[101,102,103]}}
        out=_exit_simulation(candidate,[{"o":97,"h":100,"l":96}])
        self.assertEqual(out["grossR"],-3)

    def test_no_forward_bars_cannot_be_realized(self):
        candidate={"hypotheticalDirection":"SHORT","hypotheticalRiskLadder":{
            "entry":100,"stop":101,"targets":[99,98,97]}}
        out=_exit_simulation(candidate,[])
        self.assertEqual(out["status"],"OPEN")
        self.assertIsNone(out["grossR"])

    def test_breakeven_only_after_prior_tp1(self):
        candidate={"hypotheticalDirection":"LONG","hypotheticalRiskLadder":{
            "entry":100,"stop":99,"targets":[101,102,103]}}
        out=_exit_simulation(candidate,[{"o":100,"h":101.5,"l":99.5},
                                        {"o":100.2,"h":100.5,"l":99.9}])
        self.assertEqual(out["status"],"BE")
        self.assertLess(out["oneWayCostsNetR"]["7"],0)

    def test_next_open_sensitivity_reanchors_long_levels_and_tp3(self):
        candidate={"hypotheticalDirection":"LONG","hypotheticalRiskLadder":{
            "entry":100,"stop":99,"targets":[101,102,103]}}
        out=_exit_simulation_next_open(candidate,[
            {"o":102,"h":105.5,"l":101.5}])
        self.assertEqual(out["entryPrice"],102)
        self.assertEqual(out["stop"],101)
        self.assertEqual(out["targets"],[103,104,105])
        self.assertEqual(out["status"],"TP3")
        self.assertEqual(out["grossR"],3)
        self.assertTrue(out["oneWayCostsNetR"]["7"]<3)

    def test_next_open_sensitivity_supports_short_side(self):
        candidate={"hypotheticalDirection":"SHORT","hypotheticalRiskLadder":{
            "entry":100,"stop":101,"targets":[99,98,97]}}
        out=_exit_simulation_next_open(candidate,[
            {"o":98,"h":98.5,"l":94.5}])
        self.assertEqual(out["entryPrice"],98)
        self.assertEqual(out["stop"],99)
        self.assertEqual(out["targets"],[97,96,95])
        self.assertEqual(out["status"],"TP3")
        self.assertEqual(out["grossR"],3)

    def test_next_open_sensitivity_keeps_stop_first(self):
        candidate={"hypotheticalDirection":"LONG","hypotheticalRiskLadder":{
            "entry":100,"stop":99,"targets":[101,102,103]}}
        out=_exit_simulation_next_open(candidate,[
            {"o":102,"h":105.5,"l":100.5}])
        self.assertEqual(out["status"],"SL")
        self.assertEqual(out["exitPrice"],101)
        self.assertEqual(out["grossR"],-1)

    def test_next_open_sensitivity_prices_adverse_stop_gap(self):
        candidate={"hypotheticalDirection":"LONG","hypotheticalRiskLadder":{
            "entry":100,"stop":99,"targets":[101,102,103]}}
        out=_exit_simulation_next_open(candidate,[
            {"o":102,"h":102.5,"l":101.5},
            {"o":97,"h":99,"l":96}])
        self.assertEqual(out["status"],"SL")
        self.assertEqual(out["exitPrice"],97)
        self.assertEqual(out["grossR"],-5)

    def test_next_open_sensitivity_without_next_bar_is_unresolved(self):
        candidate={"hypotheticalDirection":"SHORT","hypotheticalRiskLadder":{
            "entry":100,"stop":101,"targets":[99,98,97]}}
        out=_exit_simulation_next_open(candidate,[])
        self.assertEqual(out["status"],"NO_NEXT_BAR")
        self.assertIsNone(out["grossR"])
        self.assertIsNone(out["entryPrice"])

    def test_next_open_summary_counts_only_resolved_outcomes(self):
        summary=_summarize_next_open_sensitivity([
            {"status":"TP3","grossR":3.0,
             "oneWayCostsNetR":{"0":3.0,"7":2.9,"15":2.8}},
            {"status":"OPEN","grossR":None,"oneWayCostsNetR":None},
            {"status":"NO_NEXT_BAR","grossR":None,"oneWayCostsNetR":None},
        ])
        self.assertEqual(summary["candidateCount"],3)
        self.assertEqual(summary["resolvedTrades"],1)
        self.assertEqual(summary["unresolvedTrades"],2)
        self.assertEqual(summary["outcomes"],{"TP3":1,"OPEN":1,"NO_NEXT_BAR":1})
        self.assertEqual(summary["grossRSum"],3.0)
        self.assertEqual(summary["illustrativeNetRSumByOneWayCostBps"]["7"],2.9)
        self.assertTrue(summary["historicalSensitivityOnly"])
        self.assertTrue(summary["notForwardEvidence"])

    def test_reject_unsupported_market_repo(self):
        with self.assertRaises(ValueError):
            fetch_latest_snapshots("../bad","fake")

    def test_failed_empty_record_is_not_performance(self):
        with self.assertRaises(ValueError):
            backtest_research({})


    def test_backtest_with_no_candidates_builds_empty_next_open_summaries(self):
        # Exercise the historical replay's empty-candidate aggregation path.
        # This catches regressions of the earlier missing-Counter NameError.
        total_ms = 650 * STEPS["1h"]
        captured = datetime.fromtimestamp(
            (total_ms + 10_000) / 1000, timezone.utc).isoformat()
        snapshots = {}
        for tf, step in STEPS.items():
            count = total_ms // step
            candles = [
                {"t": i * step, "T": (i + 1) * step - 1,
                 "o": 100.0, "h": 101.0, "l": 99.0,
                 "c": 100.0, "v": 10.0}
                for i in range(count)
            ]
            snapshots[tf] = {
                "market": "HYPERLIQUID:BTCUSDC.P",
                "coin": "BTC", "source": SOURCE, "timeframe": tf,
                "researchOnly": True, "viprasolVerified": False,
                "discordEligible": False, "capturedAtUtc": captured,
                "closedCandles": candles, "lastCloseMs": candles[-1]["T"],
            }
        result = backtest_research(snapshots)
        for tf in STEPS:
            frame = result["timeframes"][tf]
            summary = frame["nextOpenSensitivity"]
            self.assertEqual(frame["hypotheticalCandidates"], 0)
            self.assertEqual(summary["candidateCount"], 0)
            self.assertEqual(summary["resolvedTrades"], 0)
            self.assertEqual(summary["outcomes"], {})
            self.assertTrue(summary["historicalSensitivityOnly"])
            self.assertTrue(summary["notForwardEvidence"])


if __name__=="__main__":
    unittest.main()
