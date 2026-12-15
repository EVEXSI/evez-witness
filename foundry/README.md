# EVEZ Foundry: Witness Court (v0.1.0 release candidate)

**Status:** functional, reproducible **local release candidate**; **not yet publicly published, independently replicated, or rights-approved**. This package implements the smallest testable slice of the [EVEZ Research & Engineering Open-Source Release Blueprint](https://chatgpt.com/space/page_ac007d345e108191a224e0b61dd137ce).

A dependency-aware evidence concordance rule and a deterministic rights-clean **synthetic** benchmark. No model weights, cloud credentials, source media, alleged ancient decodings, or claims of supernatural information transfer are included. This tool measures *agreement under declared provenance*, not truth. Multiple agents repeating one common source count as one witness. An undisclosed common cause can still defeat the rule, and the benchmark intentionally demonstrates that failure.

## Reproduce, offline (Python 3.10+; only standard library)

```bash
# from repository root; no pip, token, network, or paid API required
PYTHONPATH=src python -m unittest discover -s tests -v
PYTHONPATH=src python -m evez replay
PYTHONPATH=src python -m evez check-release
PYTHONPATH=src python -m evez verify data/observed.jsonl
```

On Windows PowerShell, set `$env:PYTHONPATH='src'` before these commands. Optional installation: `python -m pip install -e .` (a network-isolated build may require preinstalled setuptools).

`replay` regenerates both JSONL files with a fixed seed, compares their bytes, evaluates the dependency-aware rule and row-count baseline, and checks the frozen `release/results.json`. `check-release` checks SHA-256 of distributed files against the manifest; it does **not** authenticate authorship or assess truth.

## What the output means

- `supported` = at least two distinct **declared** roots support, no refuting or ambiguous roots, valid known provenance.
- `refuted` = symmetric rule for refuting evidence.
- `underdetermined` = provenance, independence or agreement is inadequate to make either limited conclusion.
- No score constitutes proof of a real-world claim. Hidden root dependence is invisible to this checker without external evidence.

The public test corpus is deliberately small and *not* an independent blind test. It is a transparent reproducibility and regression fixture, not a scientific effectiveness estimate. Eight pairs of distinct synthetic realities have identical observed evidence but contrasting oracle outcomes; the `hidden_shared` cases deliberately produce false acceptance. See [evidence register](docs/EVIDENCE.md), [threat model](docs/THREAT_MODEL.md), [release gates](docs/RELEASE_CHECKLIST.md) and [dataset card](data/README.md).

## Package components

| Component | Purpose |
|---|---|
| `src/evez/` | Rule-based verifier, row-majority baseline, CLI and metrics |
| `data/generate.py` + `data/*.jsonl` | deterministic observed inputs and separate public oracle |
| `tests/` | unit, metamorphic, adversarial and replay checks |
| `release/results.json` | exact local reproducibility receipt and disclosed failure |
| `release/manifest.json` | per-file SHA-256 hashes; excludes itself to avoid recursion |
| `rights.csv` + `LICENSE` + `DATA_LICENSE.md` | asset-by-asset rights inventory and chosen license *candidates* |
| `.github/workflows/ci.yml` | automated offline replay on two Python versions |

## Licensing and attribution

This package is prepared **for approval** under Apache-2.0 for newly authored software and CC BY 4.0 for newly generated synthetic cases/documentation. They are not blanket grants over historical EVEZ artifacts. Before any public publication, the copyright holder must authorize the release, audit source/asset rights, fill `rights.csv` review fields and confirm the proposed author/citation information. Keep all source recordings, personal media and third-party weights **out** unless separately cleared. See [release gates](docs/RELEASE_CHECKLIST.md).

## Scope and future interfaces

First publish: one canonical code repository with this offline package, then a versioned dataset card. A Hugging Face Space demo and Hermes adapter are **follow-up milestones**, not features silently implied by this ZIP. Historical EVEZ 2,000-case numbers remain **reported**, not reproduced here. No GitHub or Hugging Face repository was created by this package build.

Security reports: see [SECURITY.md](SECURITY.md). Revisions are welcome with failing fixtures and provenance receipts.
