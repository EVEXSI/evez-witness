# Threat model and non-goals

**In-scope adversary:** repeats one source as multiple witnesses, swaps claimed roots, submits conflicting records with the same identifier, forges parentage, introduces a cycle, or withholds ancestry information. Invalid, conflicting or unknown declared parentage produces `underdetermined`. Counts refer to roots in the **untrusted input**.

**Out-of-scope but demonstrated:** two allegedly independent sources secretly share one upstream source (`hidden_shared`). Without external attestation or randomized interventions, the same observed input can arise from independent and dependent realities. An observed-only checker cannot distinguish them. The intentionally incorrect accepts appear in `release/results.json`; do not hide them with only overall accuracy.

**Not provided:** signature verification, independent audit, causal discovery, provenance-chain trust, detection of coordinated deception, historical attribution, scientific inference, or authenticated external data retrieval. This is NOT a safety-critical decision engine. Source signatures, when later added, will only authenticate content/key identity, not factual accuracy or independence.

Human oversight must be able to contest the result. Unknown roots are not guessed independent. For any consequential decision, obtain additional primary evidence and qualified review. Do not use the tool to assign criminality, medical eligibility or public accusations.
