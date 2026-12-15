import unittest
from evez.core import verify, majority


def n(i, root, stance="support", parents=None):
    return {"id": i, "root_id": root, "stance": stance, "parents": parents or []}


def case(*e):
    return {"evidence": list(e)}


class WitnessRules(unittest.TestCase):
    def test_two_roots_support(self):
        self.assertEqual(verify(case(n("x", "a"), n("y", "b")))["status"], "supported")

    def test_two_roots_refute(self):
        self.assertEqual(verify(case(n("x", "a", "refute"), n("y", "b", "refute")))["status"], "refuted")

    def test_duplicate_root_not_independent(self):
        c = case(n("x", "a"), n("y", "a"), n("z", "a"))
        self.assertEqual(verify(c)["status"], "underdetermined")
        self.assertEqual(majority(c), "supported")

    def test_unknown_root_abstains(self):
        self.assertEqual(verify(case(n("x", "a"), n("y", None)))["reason"], "unknown_root")

    def test_contradiction_abstains(self):
        self.assertEqual(verify(case(n("x", "a"), n("y", "b", "refute")))["reason"], "opposing_roots")

    def test_same_root_conflict_abstains(self):
        self.assertEqual(verify(case(n("x", "a"), n("y", "a", "refute"), n("z", "b")))["reason"], "same_root_conflict")

    def test_cycle_abstains(self):
        self.assertEqual(verify(case(n("x", "a", parents=["y"]), n("y", "a", parents=["x"]), n("z", "b")))["reason"], "ancestry_cycle")

    def test_lineage_mismatch_abstains(self):
        self.assertEqual(verify(case(n("x", "a", parents=["y"]), n("y", "b")))["reason"], "lineage_mismatch")

    def test_missing_parent_abstains(self):
        self.assertEqual(verify(case(n("x", "a", parents=["absent"]), n("y", "b")))["reason"], "missing_parent")

    def test_identity_collision_abstains(self):
        self.assertEqual(verify(case(n("same", "a"), n("same", "b")))["reason"], "id_collision")

    def test_invariance_under_order_and_root_duplication(self):
        original = case(n("x", "a"), n("y", "b"))
        shuffled = case(n("y", "b"), n("x", "a"), n("z", "a"))
        self.assertEqual(verify(original)["status"], verify(shuffled)["status"])

    def test_hidden_common_cause_is_not_detectable(self):
        # This is a NEGATIVE test: checker incorrectly accepts it because
        # the independently-looking roots conceal shared synthetic ancestry.
        hidden = case(n("x", "claimed-a"), n("y", "claimed-b"))
        self.assertEqual(verify(hidden)["status"], "supported")
        # This unit proves only that the algorithm sees two declared roots.
        # test_replay independently verifies that the oracle marks this case unsafe.


if __name__ == "__main__":
    unittest.main()
