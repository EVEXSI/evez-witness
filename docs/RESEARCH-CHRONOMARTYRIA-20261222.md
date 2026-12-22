# Chronomartyria: minimax readiness under a two-outcome preparation budget

**EVEZ research project — Steven Crawford-Maggard.** AI-assisted technical note, 2026-12-22, v0.1. Unreviewed working material.

## Abstract
When one of two possible deterministic outputs will be selected by later evidence, part of the work can be performed in advance. We derive an exact finite minimax bound on the remaining work, assuming independently divisible branch preparation and a fixed acquisition budget. The formula matches exhaustive allocation in all 68,921 tested combinations. In an illustrative timing model, the cold path is 27 ms; 26 work units of valid preparation reduce the worst selected path to 14 ms, while full preparation reduces it to 2 ms. If the selected preparation is invalid, the cold path remains possible. These are model results, not measured end-to-end system latency.

## Model and bound
Branches A and B require a and b nonnegative integer work units. Before evidence arrives, allocate x to A and y to B with 0<=x<=a, 0<=y<=b, and x+y<=B, where B is the total preparation budget (not elapsed wall time). Preparation is private, side-effect-free, resumable and valid for the observed outcome. Only after evidence selects an outcome can the corresponding result be released. Let h be a fixed validation and handoff cost in the illustration.

The maximum residual across either selected branch is max(a-x,b-y). Achieving residual at most t requires x>=a-t when positive and y>=b-t when positive, hence

`max(0,a-t) + max(0,b-t) <= B`.

It also requires t>=0, t>=a-B, t>=b-B and 2t>=a+b-B. Conversely, these four inequalities imply the budget condition: if both a-t and b-t are positive, use the sum inequality; if only one is positive, use its single-branch inequality. Thus the exact optimal integer residual is

`max(0, a-B, b-B, ceil((a+b-B)/2))`.

The modeled worst post-evidence path adds h. This is preparation rather than prediction: the result cannot be released before the actual decision.

## Example and negative control
Set a=b=25 modeled ms of serial work and h=2 modeled ms. The branch preparation budget is expressed in work-equivalent milliseconds, not measured elapsed time.

| Preparation budget | Allocation | Fresh worst post-evidence time |
|---:|---:|---:|
| 0 | 0, 0 | 27 ms |
| 26 | 13, 13 | 14 ms |
| 50 | 25, 25 | 2 ms |

For a strict target below 15 modeled ms, residual must be at most 12, so 13 units of preparation per branch are necessary and sufficient in this example. If the prepared state is stale, the selected branch must be recomputed; it has a worst cold cost of 27 modeled ms, excluding any additional invalidation overhead. Therefore the sub-15 target is conditional on valid preparation, stable inputs and all modeled costs holding. No negative latency or evidence prediction occurs.

## Executable reproduction
Save the following as readiness.js and run node readiness.js. Enumerate a,b=0..40 and every integer preparation budget from 0 to a+b; independently exhaust possible allocations to compare the formula with the achieved maximum residual. The threshold and cold-fallback example are checked. No paid calls, hardware signals, or external services are used.

```js
const emit=value=>console.log(JSON.stringify(value));
function lowerBound(a,b,B){
 return Math.max(0,a-B,b-B,Math.ceil((a+b-B)/2));
}
function exhaustive(a,b,B){
 let best=Infinity, bestAlloc=null;
 for(let x=0;x<=Math.min(a,B);x++){
   const y=Math.min(b,B-x);
   const left=Math.max(a-x,b-y);
   if(left<best){best=left;bestAlloc=[x,y];}
 }
 return {remaining:best,alloc:bestAlloc};
}
let verified=0;
for(let a=0;a<=40;a++)for(let b=0;b<=40;b++)for(let B=0;B<=a+b;B++){
 const e=exhaustive(a,b,B),m=lowerBound(a,b,B);
 if(e.remaining!==m)throw Error("lower bound not tight");
 if(e.alloc[0]+e.alloc[1]>B||Math.max(a-e.alloc[0],b-e.alloc[1])!==m)throw Error("allocation");
 verified++;
}
const h=2, a=25,b=25,strict=15;
const stages=[];
for(let B=0;B<=a+b;B++){
 const e=exhaustive(a,b,B);
 stages.push({B,worstFresh:h+e.remaining,alloc:e.alloc});
}
const first=stages.find(x=>x.worstFresh<strict);
if(first.B!==26||first.worstFresh!==14)throw Error("threshold");
const result={verified,cold:h+Math.max(a,b),threshold:first,full:stages.at(-1),worstIfChosenPrepInvalid:h+Math.max(a,b)};
emit(result);
```

Expected output:
```json
{"verified":68921,"cold":27,"threshold":{"B":26,"worstFresh":14,"alloc":[13,13]},"full":{"B":50,"worstFresh":2,"alloc":[25,25]},"worstIfChosenPrepInvalid":27}
```

## Related work and scope
Speculative execution has established precedent. See G. Barish and C. A. Knoblock, [Speculative plan execution for information gathering](https://doi.org/10.1016/j.artint.2007.08.002), *Artificial Intelligence* 172 (2008), 413–453. The present note uses a deliberately simple two-branch, divisible-work formulation as a transparent reproducibility example motivated by EVEZ Chronomartyria. It is not a first-invention claim or a benchmark of that paper.

The model assumes that both outcomes can be prepared independently before evidence, the budget is available in advance, and the useful work remains valid. Actual systems may have indivisible tasks, dependencies, queueing, resource contention, costs of validation, stale state, and external latency. A production evaluation would measure full decision-to-delivery latency, prework and discarded work, cache freshness, memory and tail distributions against a cold baseline, with a stale-result negative control. It should separately account for authorization and actions; preparation must not execute external actions in either branch.

The published source contains no private logs, sensor data, credentials or claims about runtime performance. The 68,921 cases verify the allocation mathematics, not a physical 15-ms guarantee. A disagreement under the stated model is a reason to correct the publication.
