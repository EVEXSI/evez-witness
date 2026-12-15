# Publication milestones and licensing decision gates

This page is a **release gate**, not evidence that external publication occurred.

| Milestone | Acceptance proof | State on this build |
|---|---|---|
| M0: scope, local rights inventory | fixed 0.1.0 source set, explicit exclusions, all files in `rights.csv` | **Prepared**, owner approval pending |
| M1: executable kernel | standard-library verifier, baseline, canonical synthetic generator, CLI, tests | **Completed locally** |
| M2: deterministic evidence | byte-identical dataset regeneration, frozen metrics, hashes, known counterexamples | **Completed locally** |
| M3: cross-machine CI | clean clone on Python 3.11 and 3.12, audit clean dependencies and no credentials | **Not run externally**; workflow supplied |
| M4: independent replication | non-author runs commands, files run receipt and counterexample review | **Outstanding** |
| M5: public GitHub/HF release | license/ownership approval, exact tagged commit and SHA, dataset card, named account confirmation, explicit publication approval | **Not published** |
| M6: optional UI/Hermes | offline viewer and least-privilege adapter; separately tested | **Deferred** |

## Decisions required before publishing

1. **Authorship/authority:** confirm which copyright owner(s) may license newly created code, documentation and data; review AI-assisted content and contributor rights. Fill `rights.csv` with owner, reviewer and approval date. The presence of a `LICENSE` file alone does not prove authority to license historic material.
2. **Code:** confirm **Apache-2.0** (including patent grant and required notices) or deliberately substitute another OSI-approved license; document rationale and update metadata/NOTICE consistently.
3. **Data/documentation:** confirm **CC BY 4.0** and the exact attribution; this never covers historical footage/subtitles by implication. If an item cannot be cleared, exclude it from the public bundle.
4. **External dependencies/model weights:** no weights or third-party corpora bundled. Every new dependency needs pinned revision, redistribution terms, license compatibility and license-notice handling before inclusion.
5. **Privacy:** personally identifiable materials, images, audio and identifiable third parties are excluded by default; require specific permission and a documented redaction/consent decision for each asset.
6. **Publicity:** public GitHub, Hugging Face dataset/Space and social announcements require separate owner authorization. Never infer a successful launch from repository names or drafts.

## Local acceptance

Run from a fresh unpacked copy with Python 3.10+: 

```
PYTHONPATH=src python -m unittest discover -s tests -v
PYTHONPATH=src python -m evez replay
PYTHONPATH=src python -m evez check-release
```

Attach the terminal log, Python version, OS, timezone, tree hash, exact ZIP SHA-256, discrepancies and reviewer signature (if any). Recompute hashes after any change. Don't call same-author repeated execution independent replication.

## Proposed destinations, not created

- GitHub: `EVEZ666/evez-foundry` (check actual ownership and availability).
- Hugging Face dataset: `EVEZ666/adversarial-benchmarks` (check namespace rights; use `data/README.md` as card).
- Hugging Face Space: `EVEZ666/witness-court` (optional follow-up, not part of current package).
- Hugging Face model repository: **none** until an actual trained artifact with rights and training receipt exists.

Publication order: rights review → clean replay/CI → independent rerun → approval → tag `v0.1.0` and record immutable release and dataset URLs/digests. If a gate fails, publish the failure only after review; do not relabel it as success.
