# Source-aware consensus: an exact witness-replication experiment

**EVEZ research project — Steven Crawford-Maggard.** AI-assisted technical note, 2026-12-22. Version 0.1. Unreviewed working material; not a claim of scientific priority or field validation.

## Abstract
A consensus system that counts repeated reports as independent evidence may understate its false-acceptance rate. We demonstrate this using a fully specified finite model and exact enumeration, not operational data. With independent source error probability 0.1, a five-source majority has conditional false acceptance 0.00856. When three rows reproduce one root and the remaining two rows have distinct independent roots, the row-majority rate becomes 0.1. Counting each known root once produces 0.028. A shared two-percent failure shock raises the three-root rate to 0.04744 even after duplicate grouping. Grouping exact provenance roots prevents simple replication from transferring voting power, but does not establish statistical independence.

## Method
Consider the null hypothesis under which a positive vote is incorrect. Let the latent source votes be independent Bernoulli(0.1), conditional on no common shock. Each root has a positive integer multiplicity, representing identical copies rather than fresh observations. A strict majority accepts when the weighted positive count exceeds half the sum of multiplicities. Enumerate every binary vector; a vector with $k$ positive roots out of $n$ has probability $9^{n-k}/10^n$.

For independent five, this gives 
$$P(\text{false accept})=\frac{10\cdot 9^2+5\cdot9+1}{10^5}=0.00856.$$
For weights (3,1,1), the repeated root alone determines the majority (0.1). For equal root weights (1,1,1) the answer is $(3\cdot9+1)/10^3=0.028$. For equal multiplicity (3,3,3) the decision is unchanged.

As a separate synthetic intervention, suppose that with probability $q=0.02$ every root emits an incorrect positive, otherwise using the independent model. Then $P_q=q+(1-q)P_0$. This deliberately violates unconditional independence.

## Results

| Condition | False-accept probability under the null |
|---|---:|
| Five independent roots, one row each | 0.856% |
| Three roots, weights (3,1,1) | 10.000% |
| Same roots, one vote each | 2.800% |
| Three roots, uniform weights (3,3,3) | 2.800% |
| Three roots, count once, with 2% common shock | 4.744% |
| Five independent roots absent shock, plus 2% shock | 2.83888% |

These are conditional probabilities computed from the stipulated model, not observed error rates of EVEZ, humans, LLMs or legal institutions. Comparing the replicated five-row case to the nominal five-independent-root model gives 11.68 times the false-acceptance rate, despite identical row count. All six results can be recalculated without randomized sampling.

## Reproduction and falsifier
Save the following JavaScript block as `witness-replay.js` and run `node witness-replay.js`. No dependencies, network or private data. The loop uses exact integer weights and a decimal conversion only for presentation. The four original cases and common-shock arithmetic are checked with assertions; equal replication is a negative control. This exact code was executed in a JavaScript environment on 2026-12-22.

```js
const emit = value => console.log(JSON.stringify(value));
function tally(weights) {
  const n = weights.length, total = weights.reduce((a,b)=>a+b,0);
  let bad = 0n;
  for (let mask=0; mask<2**n; mask++) {
    let k=0, votes=0;
    for(let i=0;i<n;i++) if(mask & (1<<i)) { k++; votes+=weights[i]; }
    if(votes*2>total) bad+=9n**BigInt(n-k);
  }
  return [bad,10n**BigInt(n)];
}
function dec(pair){return Number(pair[0])/Number(pair[1]);}
function commonShock(pair){return [pair[1]+49n*pair[0],50n*pair[1]];}
const cases={
  independentFive:tally([1,1,1,1,1]),
  oneRootCopiedThreeTimes:tally([3,1,1]),
  oneVotePerRoot:tally([1,1,1]),
  equalReplicationOfThree:tally([3,3,3]),
};
if(dec(cases.independentFive)!==0.00856 || dec(cases.oneRootCopiedThreeTimes)!==0.1 ||
   dec(cases.oneVotePerRoot)!==0.028 || dec(cases.equalReplicationOfThree)!==0.028)
  throw new Error("enumeration failed");
const shock = commonShock(cases.oneVotePerRoot);
if(shock[0]*100000n!==4744n*shock[1]) throw new Error("common shock mismatch");
emit(Object.fromEntries(Object.entries(cases).map(([name,pair])=>[name,dec(pair)])));
emit({threeRootsWithTwoPercentCommonShock:dec(shock),fiveRootsWithTwoPercentCommonShock:dec(commonShock(cases.independentFive))});
```

Expected output:
```
{"independentFive":0.00856,"oneRootCopiedThreeTimes":0.1,"oneVotePerRoot":0.028,"equalReplicationOfThree":0.028}
{"threeRootsWithTwoPercentCommonShock":0.04744,"fiveRootsWithTwoPercentCommonShock":0.0283888}
```

## Implications and limits
An auditable consensus implementation should retain root IDs, observation time, source transformations, disagreement and unknown dependency status. Exact duplicate rows cannot establish additional source independence. Unknown roots are not presumed independent. This finite calculation assumes known roots, perfect copying within a root, equal conditional error probabilities, binary votes, and a simple common shock. Real evidence channels may be partially dependent, have unequal error rates, or lack a ground-truth label. This note does not establish that source grouping generally improves performance; it illustrates a specific failure mode and a control against that mode. A follow-on benchmark should model unknown and partially shared roots and report error, abstention and coverage together on blinded data.

## Related work
The limitations of majority voting under dependence are already established. See L. I. Kuncheva, C. J. Whitaker, C. A. Shipp and R. P. W. Duin, “Limits on the Majority Vote Accuracy in Classifier Fusion,” *Pattern Analysis and Applications* 6 (2003), 22–31, [author-hosted paper](https://lucykuncheva.co.uk/papers/lkpaa.pdf). See also A. Narasimhamurthy, “Theoretical bounds of majority voting performance for a binary classification problem,” *IEEE TPAMI* 27 (2005), 1988–1995, [DOI](https://doi.org/10.1109/TPAMI.2005.249). The contribution here is a compact reproducible illustration for an evidence ledger's explicit root-multiplicity handling, not a new general majority-vote theorem.

## Provenance
No private correspondence, personal telemetry, credentials, institutional accusations or operational logs were included. The experiment uses invented binary source outcomes and exact enumeration. If any figure differs on reproduction under the stated assumptions, record the correction beside this version.
