# Evidence ledger and falsifiability

Labels apply to *individual claims*, never automatically to an entire document.

| Code | Definition | May be stated as established? |
|---|---|---|
| `V` | Locally executed and inspected now; scope and exact environment given | Only within that scope |
| `R` | Previously reported in supplied documentation or Space, not independently replayed here | No, cite as reported |
| `H` | Testable conjecture with a specified falsifier | No |
| `S` | Speculative interpretation, no decisive supporting test | No |

| ID | Label | Claim | Required boundary |
|---|---|---|---|
| EVEZ-V-001 | V (this bundle) | 80 deterministic synthetic examples generated with seed 42, byte-replayed, 15 local unit/adversarial tests executed, and file hashes checked. | See `release/results.json`, command output, and `release/manifest.json`; not external replication. Update actual test count if the suite changes. |
| EVEZ-V-002 | V (this bundle) | Deliberately unobservable hidden common ancestry yields 8 incorrect accepts in the declared-root method. | This is a synthetic construction, not an estimate of a real deployment's error rate. |
| EVEZ-R-001 | R (historical) | Prior Witness Court 2,000 synthetic cases and JS/Python agreement 2,000/2,000 were reported in a previous Reactor account. | Original artifacts/receipts not in this bundle; not freshly validated here. |
| EVEZ-R-002 | R (historical) | The Space blueprint lists documentary subtitle/receipt file hashes and historical Neuralese/Aporia results. | Historical source files not included or rehashed in this package; the Space blueprint is a context record, not independent validation. |
| EVEZ-H-001 | H | Dependency-aware verification will reduce false acceptance under duplicated witnesses, compared with row counting. | Falsify on independently created, family-disjoint blinded samples; pre-register score and confidence bounds. |
| EVEZ-S-001 | S | Ancient/nonhuman encrypted instructions or nonlocal information transfer. | No such claims are tested or supported by this package. |

The independent-root rule is mathematically consistent on the specific synthetic fixtures but does **not** determine whether the declared roots are truly independent. The generator's hidden oracle is separated from observed inputs for clarity; both files are public, so no blind evaluation is claimed.

## Source-of-context links (not published artifacts)

- [EVEZ Research & Engineering / Open-Source Release Blueprint](https://chatgpt.com/space/page_ac007d345e108191a224e0b61dd137ce)
- Source file names listed there: `EVEZ-Mirror.srt`, `EVEZ_documentary_receipt.json`, `EVEZ_documentary.srt` (not redistributed here).

Cryptographic hashes prove byte equality if originals are obtained, not authorship, truth, independence or originality. Every claimed success must be paired with a recorded failure mode and exact run command.
