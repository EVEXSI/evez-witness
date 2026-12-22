# Counterfactual Treasury: minimum-cost decisive measurements and impossibility certificates

**EVEZ research project — Steven Crawford-Maggard.** AI-assisted technical note, 2026-12-22, v0.1. Unreviewed working material.

## Abstract
A measurement plan need not identify the complete underlying state if its purpose is to decide a two-label question. We consider deterministic finite hypotheses, binary measurements, arbitrary positive measurement costs and a target label. A plan is decisive precisely when it separates every pair of hypotheses with different labels. This leads to a finite weighted covering problem with a direct impossibility certificate: two opposite-label hypotheses with identical full signatures. In a new synthetic benchmark, exhaustive selection and an independently implemented projection test agree for 25,600 subsets. A cost-weighted greedy planner is strictly more expensive in 42 of 77 feasible cases; 23 cases are impossible under the available measurements.

## Formulation
Let X be a finite set of hypotheses with binary labels y and binary measurement signatures x. Every coordinate j has positive cost c_j. A nonadaptive plan Q is decisive if each group with the same projected signature on Q has a single label.

Equivalently, for each pair (a,b) with y(a) != y(b), Q must contain at least one coordinate on which x(a) differs from x(b).

Necessity: a conflicting pair with equal projections would need different answers to the same input. Sufficiency: if no conflicting pair shares a projection, the label is constant within each nonempty group. Thus we can treat the conflicting pairs as a covering universe, each coordinate as the set of pairs it distinguishes, and minimize total coordinate cost. If any opposite-label pair has identical complete signatures, no subset can resolve it; retain that pair as the impossibility witness. Otherwise all coordinates are feasible.

The exhaustive implementation tries every subset, selecting the cheapest with a deterministic tie-break. The comparison greedily chooses the greatest number of remaining conflicting pairs removed per unit of cost. Its greedy candidate is checked by the same independent projection criterion. These are offline, nonadaptive plans under a noiseless table model.

## Executed fresh synthetic experiment
Use xorshift32 seed 319. Each of 100 cases contains six hypotheses, alternating binary target labels, eight candidate binary measurements whose values are generated from the random stream, and costs uniformly sampled by residue from 1–9. Every fifth case is assigned one opposite-label collision; other collisions can occur naturally. Check all 256 subsets for each case using two independent predicates: pair coverage and projection-group label consistency.

| Result | Value |
|---|---:|
| Cases | 100 |
| Subsets checked | 25,600 |
| Decisive plan exists | 77 |
| Impossible (full-signature conflicting pair) | 23 |
| Greedy strictly costlier among feasible cases | 42 |
| Exact summed cost on feasible cases | 579 |
| Greedy summed cost on same cases | 687 |
| Full-measurement summed cost on same cases | 3,023 |

The exact plan saves 108 synthetic units relative to greedy across the same cases, approximately 15.72%, and 2,444 units relative to the full plan, approximately 80.85%. These are not estimated savings from a real provider. In the first greedy counterexample, the exact plan costs 9 units (one coordinate), while greedy chooses four coordinates costing 18. The full signatures and plan masks are included in the output.

## Replay
Save this JavaScript as treasury.js and run node treasury.js. The independent projection-group predicate checks every subset against the opposite-pair predicate. The impossible cases assert a complete-signature collision and that greedy cannot cover it. No packages, models, accounts, personal data, or network are used.

```js
const emit=value=>console.log(JSON.stringify(value));
let seed=319;
function rnd(n){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)%n}
const count=8, full=(1<<count)-1;
function cost(q,c){return c.reduce((s,x,i)=>s+((q>>i)&1)*x,0);}
function pairs(w){
 const a=[];for(let i=0;i<w.length;i++)for(let j=i+1;j<w.length;j++)if(w[i].y!==w[j].y)a.push(w[i].x^w[j].x);
 return a;
}
function groupCheck(q,w) {
 const m=new Map();for(const x of w){const k=x.x&q;if(m.has(k)&&m.get(k)!==x.y)return false;m.set(k,x.y);}return true;
}
function greedy(p,c){
 let q=0,left=[...p];
 while(left.length){
   let best=-1,n=0;
   for(let j=0;j<c.length;j++)if(!(q&(1<<j))){
      const k=left.filter(x=>x&(1<<j)).length;
      if(k>0&&(best<0||k*c[best]>n*c[j])){best=j;n=k;}
   }
   if(best<0)return null;
   q|=1<<best;left=left.filter(x=>!(x&(1<<best)));
 }
 return q;
}
const o={cases:100,subsetChecks:0,feasible:0,impossible:0,greedyStrictlyCostlier:0,exactTotal:0,greedyTotal:0,fullTotal:0,firstGreedyCounterexample:null};
for(let i=0;i<100;i++){
 const w=Array.from({length:6},(_,j)=>({x:rnd(256),y:j%2}));
 if(i%5===0)w[1].x=w[0].x;
 const c=Array.from({length:8},()=>1+rnd(9)),p=pairs(w);
 let best=null;
 for(let q=0;q<=full;q++){
   const ok=p.every(d=>!!(d&q));o.subsetChecks++;
   if(ok!==groupCheck(q,w))throw Error("group oracle mismatch");
   if(ok&&(best===null||cost(q,c)<cost(best,c)))best=q;
 }
 const g=greedy(p,c);
 if(best===null){if(g!==null||!p.includes(0))throw Error("impossibility");o.impossible++;continue;}
 if(g===null||!groupCheck(g,w)||cost(best,c)>cost(g,c))throw Error("optimizer");
 o.feasible++;o.exactTotal+=cost(best,c);o.greedyTotal+=cost(g,c);o.fullTotal+=cost(full,c);
 if(cost(g,c)>cost(best,c)){o.greedyStrictlyCostlier++;if(o.firstGreedyCounterexample===null)o.firstGreedyCounterexample={worlds:w,costs:c,exactMask:best,greedyMask:g,exactCost:cost(best,c),greedyCost:cost(g,c)};}
}
if(o.feasible+o.impossible!==100||o.subsetChecks!==25600||!o.firstGreedyCounterexample)throw Error("coverage");
emit(o);
```

Expected output:
```json
{"cases":100,"subsetChecks":25600,"feasible":77,"impossible":23,"greedyStrictlyCostlier":42,"exactTotal":579,"greedyTotal":687,"fullTotal":3023,"firstGreedyCounterexample":{"worlds":[{"x":194,"y":0},{"x":109,"y":1},{"x":182,"y":0},{"x":119,"y":1},{"x":106,"y":0},{"x":203,"y":1}],"costs":[9,9,5,8,3,4,1,8],"exactMask":1,"greedyMask":108,"exactCost":9,"greedyCost":18}}
```

## Related work and limitations
This example is in the established family of minimum test cover and weighted set cover problems. See K. M. J. de Bontridder et al., [Approximation algorithms for the test cover problem](https://ir.cwi.nl/pub/18037/), *Mathematical Programming* 98 (2003). Unlike fully identifying every item, the objective here only separates pairs with opposite decision labels; it is a restricted universe of pair tests. This is a finite reproducible illustration, not a claim of a new optimization problem or general superiority over greedy algorithms.

The implementation is a new synthetic specialization inspired by the Counterfactual Treasury and measurement-planning research archive, not a reproduction of the archived planning-state or latency benchmarks. The cost model is additive, the labels and signatures are assumed known and noiseless, and the plan is nonadaptive. None of the results establish field reliability. Exhaustive search scales exponentially with the number of coordinates. Partial information, uncertain labels, costs dependent on previous actions, noisy observations and dynamic stopping require a separate model.

The safe action in impossible cases is to record the unresolved label and identify which additional kind of measurement might distinguish the pair, not to fabricate certainty. No private records, operational telemetry, credentials or external case material are included. Any reproduction discrepancy under the stated seed and assumptions should be published beside the result.
