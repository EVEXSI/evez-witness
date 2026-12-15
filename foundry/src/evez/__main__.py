"""CLI: reproduce public fixtures and check release hashes without extra dependencies."""
import argparse
import hashlib
import json
from pathlib import Path
from .benchmark import report
from .core import verify


def repo():
    return Path(__file__).resolve().parents[2]


def read_jsonl(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def replay(root):
    # data/generate.py is a deliberately standalone module, not imported as a package.
    import runpy
    g = runpy.run_path(str(root / "data" / "generate.py"))
    cases, labels = g["produce"]()
    for fname, rows in (("observed.jsonl", cases), ("oracle.jsonl", labels)):
        raw = g["encode_jsonl"](rows)
        if raw != (root / "data" / fname).read_bytes():
            raise SystemExit(f"REPLAY FAILED: {fname} differs from seeded generation")
    actual = report(cases, labels)
    want = json.loads((root / "release" / "results.json").read_text())
    if actual != want:
        raise SystemExit("REPLAY FAILED: benchmark differs from frozen results")
    print(json.dumps({"result": "PASS", "cases": len(cases), "methods": actual["methods"],
                      "known_failure": "hidden_shared (declared roots cannot reveal hidden common cause)"}, indent=2, sort_keys=True))


def check_release(root):
    manifest = json.loads((root / "release" / "manifest.json").read_text())
    expected = manifest["files"]
    ignored_dirs = {"__pycache__", ".git", ".pytest_cache", ".venv", "build", "dist"}
    observed = {}
    for p in sorted(root.rglob("*")):
        if not p.is_file() or any(a in ignored_dirs or a.endswith(".egg-info") for a in p.relative_to(root).parts):
            continue
        rel = p.relative_to(root).as_posix()
        if rel == "release/manifest.json":
            continue
        observed[rel] = hashlib.sha256(p.read_bytes()).hexdigest()
    if observed != expected:
        missing = sorted(set(expected) - set(observed))
        extra = sorted(set(observed) - set(expected))
        wrong = sorted(p for p in expected.keys() & observed.keys() if expected[p] != observed[p])
        raise SystemExit(f"HASH CHECK FAILED: missing={missing}, extra={extra}, modified={wrong}")
    checksum_txt = "".join(f"{observed[n]}  {n}\n" for n in sorted(observed) if n != "release/checksums.sha256")
    if (root / "release" / "checksums.sha256").read_text() != checksum_txt:
        raise SystemExit("HASH CHECK FAILED: checksums.sha256 diverged")
    print(f"HASH CHECK PASS: {len(expected)} files match release/manifest.json")


def main():
    p = argparse.ArgumentParser(description="EVEZ synthetic witness concordance reference")
    sub = p.add_subparsers(dest="cmd", required=True)
    v = sub.add_parser("verify", help="read observed cases JSONL and output per-case verdict JSONL")
    v.add_argument("input", type=Path)
    sub.add_parser("replay", help="regenerate cases and recompute frozen benchmark")
    sub.add_parser("check-release", help="verify listed local file SHA-256 hashes")
    args = p.parse_args()
    if args.cmd == "verify":
        for case in read_jsonl(args.input):
            print(json.dumps({"case_id": case["case_id"], **verify(case)}, sort_keys=True))
    elif args.cmd == "replay":
        replay(repo())
    else:
        check_release(repo())


if __name__ == "__main__":
    main()
