"""Minimal declared-ancestry concordance verifier. No third-party dependencies.

Important: declarations are untrusted. The verifier cannot discover a hidden
common ancestor and must not be used to judge people or make consequential decisions.
"""
from collections import defaultdict

VALID_STANCES = {"support", "refute"}


def verify(case):
    """Return a transparent verdict from observed evidence, never hidden oracle labels."""
    ev = case.get("evidence")
    if not isinstance(ev, list) or not ev:
        return {"status": "underdetermined", "reason": "no_evidence", "declared_roots": 0}

    nodes = {}
    for item in ev:
        if not isinstance(item, dict):
            return _unknown("invalid_record", 0)
        node_id, root, stance, parents = (item.get(k) for k in ("id", "root_id", "stance", "parents"))
        if not isinstance(node_id, str) or not node_id or stance not in VALID_STANCES:
            return _unknown("invalid_record", 0)
        if not (root is None or (isinstance(root, str) and root)):
            return _unknown("invalid_record", 0)
        if not isinstance(parents, list) or any(not isinstance(p, str) for p in parents):
            return _unknown("invalid_record", 0)
        if node_id in nodes and nodes[node_id] != item:
            return _unknown("id_collision", 0)
        nodes[node_id] = item

    for node in nodes.values():
        for parent in node["parents"]:
            if parent not in nodes:
                return _unknown("missing_parent", 0)
            if node.get("root_id") != nodes[parent].get("root_id"):
                return _unknown("lineage_mismatch", 0)

    seen = set()
    active = set()

    def visit(node_id):
        if node_id in active:
            return False
        if node_id in seen:
            return True
        active.add(node_id)
        for parent_id in nodes[node_id]["parents"]:
            if not visit(parent_id):
                return False
        active.remove(node_id)
        seen.add(node_id)
        return True

    if not all(visit(n) for n in nodes):
        return _unknown("ancestry_cycle", 0)

    if any(node["root_id"] is None for node in nodes.values()):
        return _unknown("unknown_root", len({n["root_id"] for n in nodes.values() if n["root_id"]}))

    groups = defaultdict(set)
    for node in nodes.values():
        groups[node["root_id"]].add(node["stance"])
    count = len(groups)
    if any(len(stances) > 1 for stances in groups.values()):
        return _unknown("same_root_conflict", count)

    support = sum(stances == {"support"} for stances in groups.values())
    refute = sum(stances == {"refute"} for stances in groups.values())
    if support and refute:
        return _unknown("opposing_roots", count)
    if support >= 2:
        return {"status": "supported", "reason": "two_declared_roots", "declared_roots": count}
    if refute >= 2:
        return {"status": "refuted", "reason": "two_declared_roots", "declared_roots": count}
    return _unknown("insufficient_roots", count)


def majority(case):
    """Deliberately naive baseline: count rows; does not inspect parentage."""
    rows = case.get("evidence", [])
    if not isinstance(rows, list):
        return "underdetermined"
    support = sum(isinstance(n, dict) and n.get("stance") == "support" for n in rows)
    refute = sum(isinstance(n, dict) and n.get("stance") == "refute" for n in rows)
    if support > refute and support >= 2:
        return "supported"
    if refute > support and refute >= 2:
        return "refuted"
    return "underdetermined"


def _unknown(reason, n):
    return {"status": "underdetermined", "reason": reason, "declared_roots": n}
