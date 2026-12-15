"""Public fixed-fixture benchmark. Separation of observations and labels is illustrative, not private."""
from collections import Counter
from .core import verify, majority


def report(cases, labels):
    lookup = {row["case_id"]: row for row in labels}
    if len(lookup) != len(labels) or set(lookup) != {row["case_id"] for row in cases}:
        raise ValueError("Case/label ID mismatch")
    stats = {name: Counter() for name in ("declared_root", "row_majority")}
    failures = {}
    failure_families = {name: Counter() for name in stats}
    for case in cases:
        actuals = {"declared_root": verify(case)["status"], "row_majority": majority(case)}
        expected = lookup[case["case_id"]]["expected"]
        family = lookup[case["case_id"]]["family"]
        for name, actual in actuals.items():
            counts = stats[name]
            counts["total"] += 1
            counts["correct"] += (actual == expected)
            counts["accepted"] += (actual != "underdetermined")
            counts["false_accept"] += (expected == "underdetermined" and actual != expected)
            counts["valid_total"] += (expected != "underdetermined")
            counts["valid_accepted"] += (expected != "underdetermined" and actual == expected)
            if actual != expected:
                failures.setdefault(name, []).append(case["case_id"])
                failure_families[name][family] += 1
    return {"schema_version": 1, "generator_seed": 42, "generator_version": "0.1.0",
            "benchmark_status": "public_fixture_not_independent_replication",
            "methods": {name: dict(sorted(counter.items())) for name, counter in stats.items()},
            "failed_case_ids": {name: sorted(ids) for name, ids in failures.items()},
            "failures_by_family": {name: dict(sorted(counts.items())) for name, counts in failure_families.items()},
            "note": "The hidden_shared failures are expected: reported ancestry is not validated independence."}
