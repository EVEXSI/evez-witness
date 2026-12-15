import json
import runpy
import unittest
from pathlib import Path
from evez.benchmark import report

ROOT = Path(__file__).resolve().parents[1]


class Replay(unittest.TestCase):
    def test_regenerate_exact_bytes(self):
        gen = runpy.run_path(str(ROOT / "data" / "generate.py"))
        cases, labels = gen["produce"]()
        self.assertEqual(len(cases), 80)
        self.assertEqual(gen["encode_jsonl"](cases), (ROOT / "data" / "observed.jsonl").read_bytes())
        self.assertEqual(gen["encode_jsonl"](labels), (ROOT / "data" / "oracle.jsonl").read_bytes())

    def test_frozen_metrics_and_disclosed_failure(self):
        gen = runpy.run_path(str(ROOT / "data" / "generate.py"))
        actual = report(*gen["produce"]())
        want = json.loads((ROOT / "release" / "results.json").read_text())
        self.assertEqual(actual, want)
        self.assertEqual(actual["failures_by_family"]["declared_root"], {"hidden_shared": 8})

    def test_indistinguishable_world_pair(self):
        gen = runpy.run_path(str(ROOT / "data" / "generate.py"))
        observed, oracle = gen["produce"]()
        lookup = {x["case_id"]: x for x in observed}
        ind = [x for x in oracle if x["family"] == "independent_support"]
        hidden = [x for x in oracle if x["family"] == "hidden_shared"]
        self.assertEqual(len(ind), len(hidden))
        for good, bad in zip(ind, hidden):
            clean = {k: v for k, v in lookup[good["case_id"]].items() if k != "case_id"}
            deceptive = {k: v for k, v in lookup[bad["case_id"]].items() if k != "case_id"}
            self.assertEqual(clean, deceptive)
            self.assertEqual(good["expected"], "supported")
            self.assertEqual(bad["expected"], "underdetermined")


if __name__ == "__main__":
    unittest.main()
