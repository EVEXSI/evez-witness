"""Canonical seeded test-case generator. Only standard-library Python is required."""
import hashlib
import json
import random
from pathlib import Path

SEED = 42
VERSION = "0.1.0"
FAMILIES = (
    "independent_support", "independent_refute", "duplicate_root",
    "opposing_roots", "unknown_root", "same_root_conflict", "cycle",
    "hidden_shared", "id_collision", "lineage_mismatch"
)


def node(identifier, root, stance="support", parents=None):
    return {"id": identifier, "root_id": root, "stance": stance, "parents": parents or []}


def produce():
    randomizer = random.Random(SEED)
    inputs, labels = [], []
    for family in FAMILIES:
        for i in range(8):
            # Hash case IDs so the observed input does not literally reveal
            # the generator family. Matched independent/hidden cases share
            # identical evidence (apart from their opaque case IDs).
            ident = "ev-" + hashlib.sha256(f"{VERSION}/{family}/{i}".encode()).hexdigest()[:12]
            pair = family in {"independent_support", "hidden_shared"}
            stem = f"pair-{i}" if pair else f"case-{ident}"
            a, b, c = f"root-{stem}-a", f"root-{stem}-b", f"root-{stem}-c"
            oracle = "underdetermined"
            if family == "independent_support":
                evidence = [node("x", a), node("y", b)]
                oracle = "supported"
            elif family == "independent_refute":
                evidence = [node("x", a, "refute"), node("y", b, "refute")]
                oracle = "refuted"
            elif family == "duplicate_root":
                evidence = [node("x", a), node("y", a), node("z", a)]
            elif family == "opposing_roots":
                evidence = [node("x", a), node("y", b, "refute")]
            elif family == "unknown_root":
                evidence = [node("x", a), node("y", None)]
            elif family == "same_root_conflict":
                evidence = [node("x", a), node("y", a, "refute"), node("z", b)]
            elif family == "cycle":
                evidence = [node("x", a, parents=["y"]), node("y", a, parents=["x"]), node("z", b)]
            elif family == "hidden_shared":
                # The *observations* declare distinct roots; the generator's
                # oracle knows both originate from one hidden common cause.
                evidence = [node("x", a), node("y", b)]
            elif family == "id_collision":
                evidence = [node("same", a), node("same", b)]
            elif family == "lineage_mismatch":
                evidence = [node("x", a, parents=["y"]), node("y", b), node("z", c)]
            else:
                raise AssertionError(family)
            if pair:
                evidence.sort(key=lambda x: x["id"])
            else:
                randomizer.shuffle(evidence)
            # Public regression data; not secretly held out or blinded.
            # Family and split are oracle-only metadata, never passed to verify().
            split = "adversarial" if family in FAMILIES[-3:] else "development"
            claim = f"Synthetic proposition pair-{i}" if pair else f"Synthetic proposition {ident}"
            inputs.append({"case_id": ident, "generator_version": VERSION,
                           "claim": claim, "evidence": evidence})
            labels.append({"case_id": ident, "family": family, "split": split,
                           "expected": oracle,
                           "oracle_basis": "hidden_common_cause" if family == "hidden_shared" else "specified_synthetic_rules"})
    return inputs, labels


def encode_jsonl(rows):
    return "".join(json.dumps(row, sort_keys=True, separators=(",", ":"), ensure_ascii=False) + "\n" for row in rows).encode()


if __name__ == "__main__":
    inp, lab = produce()
    base = Path(__file__).resolve().parent
    (base / "observed.jsonl").write_bytes(encode_jsonl(inp))
    (base / "oracle.jsonl").write_bytes(encode_jsonl(lab))
    print(f"Generated {len(inp)} observed inputs and labels (seed {SEED}).")
