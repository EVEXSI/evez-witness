# Axiomatricide: when an instrument check fails to transfer

**EVEZ research project — Steven Crawford-Maggard.** AI-assisted technical note, 2026-12-22, v0.1. Unreviewed working material.

## Abstract
A measurement may be noisy or systematically inverted. Testing a measuring instrument on an unrelated reference condition does not necessarily resolve those uncertainties. We construct a finite exact example in which a correctly transferred calibration makes a fixed decision policy better, while the same nominal calibration applied to a mismatched condition makes it worse. Under the stipulated model, misclassification falls from 0.23 to 0.095 when calibration transfers, but increases to 0.257 when it does not. Charging a normalized calibration cost of 0.04 gives a break-even transfer fraction of 67/162 for this policy. No real instrument or agency data is involved.

## Model
Let X be a uniformly distributed binary target and Z be a latent instrument inversion bit, independent of X, with P(Z=1)=0.2. Independent flips Ny and Nc have probability 0.05 each and are independent of both X and Z. The observed target bit is Y = X XOR Z XOR Ny.

The uncalibrated rule predicts Y. A calibrated rule predicts Y XOR C, where C is a reference measurement on a known-zero test condition.

There are two explicitly separate models for C:
- Representative (transfer): C = Z XOR Nc.
- Mismatched (no transfer): C = Nc. The calibration is performed under a condition in which the target's inversion is not shared.

These are fixed decision policies, not an optimized policy for every joint distribution. One incorrect binary prediction costs one normalized unit; using a calibration costs an additional 0.04 units.

## Exact error and loss
Without calibration, the error event is Z XOR Ny; its probability is 0.2(0.95)+0.8(0.05)=0.23. Under representative calibration, Z cancels; the residual error is Ny XOR Nc, giving 2(0.05)(0.95)=0.095. Under mismatch, C is independent of the uncalibrated error bit, so error is 0.23(0.95)+0.77(0.05)=0.257.

| Policy / condition | Error | Error + calibration cost |
|---|---:|---:|
| Uncalibrated | 0.230 | 0.230 |
| Calibrated with representative reference | 0.095 | 0.135 |
| Calibrated with mismatched reference | 0.257 | 0.297 |

If the representative model applies with probability t and the mismatch model with probability 1-t (independent of the modeled latent variables), the fixed calibrated policy has loss 0.297 - 0.162t. It beats the uncalibrated rule only when t>67/162 ≈ 0.41358. At equality, the modeled costs are equal. This threshold is not a universal decision criterion; it depends on the specified probabilities, cost and chosen policy.

## Reproduction
Save the following JavaScript as axiomatricide.js and execute node axiomatricide.js. The enumeration covers each of the 16 configurations of X, Z, Ny, Nc under both reference models and both policies. Integer probability weights avoid sampling noise; the reported numbers are expected losses, not observed device statistics. The assertions include the negative control that the uncalibrated rule must be unaffected by the reference model.

```js
const emit=value=>console.log(JSON.stringify(value));
function enumerate(transfer, useCal) {
  let wrong = 0n, total = 0n;
  for (let x=0;x<2;x++) for(let z=0;z<2;z++)
    for(let ny=0;ny<2;ny++) for(let nc=0;nc<2;nc++){
      const w=BigInt((z?1:4)*(ny?1:19)*(nc?1:19));
      const y=x^z^ny, c=(transfer?z:0)^nc;
      const estimate=useCal?(y^c):y;
      total+=w;if(estimate!==x)wrong+=w;
    }
  return {wrong,total};
}
const plain=enumerate(true,false), control=enumerate(false,false),
cal=enumerate(true,true), mismatched=enumerate(false,true);
const eq=(p,q)=>p.wrong*q.total===q.wrong*p.total;
if(!eq(plain,control)||plain.wrong*100n!==23n*plain.total)throw Error("plain");
if(cal.wrong*1000n!==95n*cal.total)throw Error("cal");
if(mismatched.wrong*1000n!==257n*mismatched.total)throw Error("mismatch");
const out={plain:Number(plain.wrong)/Number(plain.total),calibrated:Number(cal.wrong)/Number(cal.total),
unrepresentative:Number(mismatched.wrong)/Number(mismatched.total),
calibrationCost:0.04,breakEvenTransfer:67/162};
emit(out);
```

Expected output:
```json
{"plain":0.23,"calibrated":0.095,"unrepresentative":0.257,"calibrationCost":0.04,"breakEvenTransfer":0.41358024691358025}
```

## Research lineage and limitations
This is a new compact analytical experiment motivated by the EVEZ Axiomatricide archive of December 21, 2026. The prior multidimensional POMDP benchmark was not reproduced in this note; its numerical results are not asserted here. The illustrative inversion model is not the original blind-instrument observation model. Prior art already treats model and observation uncertainty explicitly: S. Ross, B. Chaib-draa and J. Pineau, [Bayes-Adaptive POMDPs](https://proceedings.neurips.cc/paper/2007/hash/3b3dbaf68507998acd6a5a5254ab2d76-Abstract.html), NeurIPS 2007; [Robust Finite-State Controllers for Uncertain POMDPs](https://doi.org/10.1609/aaai.v35i13.17401), AAAI 2021. We make no first-invention claim.

No real fault or instrument accuracy was measured. Results are conditional on a binary target, independent errors, fixed rules, and two simple reference models. Real validation would need independently labeled test environments, a transfer model, appropriate decision costs, and abstention when the reference model cannot be identified. The key practical lesson is to verify that a calibration transfers to the condition it is used to interpret.

No private correspondence, sensor data, operational records, credentials, or unverified accusations are included. The claim is falsifiable by the supplied exact calculation; any discrepancy under the specified assumptions should be published beside the original.
