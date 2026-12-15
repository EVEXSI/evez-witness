---
license: cc-by-4.0
language:
  - en
pretty_name: EVEZ Witness Court Public Synthetic Regression Cases v0.1.0
tags:
  - synthetic
  - provenance
  - evidence-verification
  - reproducibility
---
# EVEZ Witness Court: public synthetic regression fixtures

**80 cases, 10 generator families, 8 cases per family, seed 42.** This is a small public fixture, *not* a private held-out test. `observed.jsonl` contains observations with opaque case IDs; `oracle.jsonl` contains synthetic expected outcomes, family and split metadata. Eight observed pairs are identical apart from case ID but differ in the oracle because hidden common ancestry is unobservable. IDs join the files. Generated exclusively with Python stdlib; no external third-party data, human records or training text.

`split=development` (56 cases) and `split=adversarial` (24 cases) in the oracle are descriptive partitions by attack family, **not statistically independent test/training splits**. Results from these cases cannot establish model generalization. Families: independent support/refutation, repeated root, opposing roots, missing root, conflicting root, ancestry cycle, concealed common cause, ID collision, conflicting lineage.

## Intended and inappropriate uses

Use for debugging, executable examples, regression checks, transparent baseline comparison and adversarial failure documentation. Do not use to infer real-world truth, discredit individuals, assert external scientific novelty, measure societal fairness, or claim independent replication. `hidden_shared` intentionally has an oracle value `underdetermined` that is unobservable to the verifier. Synthetic root IDs are only claims about sources; they do not authenticate origin.

## Regenerate

`python data/generate.py` creates the two files. Run `PYTHONPATH=src python -m evez replay` to compare generation byte-for-byte and reproduce metrics. Deterministic cross-Python JSON formatting is covered by the frozen hashes. If regeneration differs, retain the difference and investigate rather than silently overwriting the reference labels.

## Attribution and license

Candidate license **Creative Commons Attribution 4.0 International (CC BY 4.0)** for this newly generated synthetic dataset, subject to holder approval and rights review; see `../DATA_LICENSE.md`. Public publication requires final attribution confirmation. Copyright attribution proposed: EVEZ Research & Engineering contributors (2026).
