# Anchor Topology: minimum-cost binary verification under declared common-mode faults

**EVEZ research project — Steven Crawford-Maggard.** AI-assisted technical note, 2026-12-22, v0.1. Unreviewed research material.

## Abstract
Source diversity alone does not ensure that independent conclusions remain distinguishable after measurement failures. This note independently implements a finite synthetic specialization of EVEZ Anchor Topology, originally documented in the December 21 research archive. A weighted exhaustive search chooses a minimum-cost set of binary references whose two complementary signatures have disjoint possible observations under a declared failure model. The exact separation criterion agrees with explicit corruption enumeration at all 51,100 candidate subsets in 100 newly generated cases. The selected plans resolve every evaluated declared-fault observation, at higher mean cost than a three-reference baseline. An omitted global failure removes the guarantee entirely.

## Model and criterion
Use two hypotheses with opposite binary signatures over a set of nine abstract reference measurements. A choice Q selects a nonempty subset; cost is additive. A declared domain A is a set of measurements whose bits can be corrupted arbitrarily together. In addition to corruption of one domain (or none), allow at most r=1 individual bit error outside it. The aim is recovery of the true signature, or abstention when ambiguity remains.

For opposite-label hypotheses with separating coordinates D, their possible outputs are disjoint exactly when, for every pair of admissible domains A and B,

$$|(Q\cap D)\setminus(A\cup B)|>2r.$$

Proof for this stated model: outside the union, any observation common to the two hypotheses must reconcile each differing bit using one of the two explanations' independent error budgets. If more than 2r such bits exist, this is impossible. Conversely, at most 2r differing bits can be partitioned between the budgets. Inside the union, assign the shared observation using the constrained side's uncorrupted bit; where both are unconstrained, choose either. Thus the two observation sets intersect exactly when the strict condition fails. Here D is the full reference set because the signatures are complements.

This criterion is a finite special case of disjoint uncertainty sets, not a general-purpose field reliability or security guarantee. The optimizer enumerates all subsets, filters by this criterion, and minimizes additive cost, using numerical bitmask as a deterministic tie-break.

## New reproduction
The original Python files and exact generator were not available to this run. The preceding archive reports 3,302/3,302 unique correct outputs; that value is not independently reproduced here. Instead, this note defines a fresh JavaScript generator with explicit seed 641 (xorshift32). Each of 100 architectures has nine references, costs 1–4 inclusive, five declared domains of cardinality 1–3 (overlap and repetition permitted), and an empty domain representing no shared failure. Every nonempty reference subset is considered. These are deliberately finite synthetic examples.

For each subset, directly enumerate all admissible projected error masks, including arbitrary subsets of one fault domain and zero or one extra outside bit. Independently test whether the two signatures' output sets intersect. Compare the result with the analytic criterion. For the selected minimum-cost subset and the three cheapest references, count unique correct and ambiguous outcomes over the distinct masks for each underlying signature. Do not mistake mask counts for empirical probabilities.

## Results

| Quantity | Newly executed experiment |
|---|---:|
| Architectures | 100 |
| Candidate subsets | 51,100 |
| Analytic vs direct enumeration agreements | 51,100 |
| Optimized correct unique outputs | 2,466 |
| Optimized ambiguous outputs | 0 |
| Baseline correct unique outputs | 162 |
| Baseline ambiguous outputs | 1,276 |
| Mean optimized cost | 9.33 |
| Mean baseline cost | 4.13 |

The baseline abstains rather than emitting a false unique verdict. The optimized method is about 2.26 times as expensive because it satisfies a stronger assurance target. Evaluation denominators differ across chosen subsets and are not a matched statistical sample.

### Negative control: omitted global fault
Add a domain containing every reference. The separation criterion fails for all selected architectures, and direct enumeration yields ambiguity. Separately, if a full inversion occurs but the decoder is still configured for the old model, every formerly unique observation is mapped to the opposite signature: 2,466 wrong unique outcomes by symmetry of the two complementary signature sets. This is a constructive limitation of the declared-fault guarantee, not a claim about any live installation.

## Reproducibility
Save this block as anchor-topology.js and run node anchor-topology.js. No packages, network, credentials, or live systems are involved. The analytic criterion and direct corrupted-observation enumerator are compared for every candidate. The cost optimization is exhaustive, not assumed.


```js
const emit = value => console.log(JSON.stringify(value));
const N=9,FULL=(1<<N)-1, r=1;
let seed=641;
function rand(n){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return (seed>>>0)%n;}
function bits(x){let n=0;while(x){x&=x-1;n++;}return n;}
function sample(){const costs=Array.from({length:N},()=>1+rand(4));
  const domains=[0];
  for(let j=0;j<5;j++){let x=0,k=1+rand(3);while(bits(x)<k)x|=1<<rand(N);domains.push(x);}
  return {costs,domains};
}
function corrupt(q,domains){
  const s=new Set();
  for(const full of domains){const d=q&full;
    for(let p=d;;p=(p-1)&d){
      s.add(p);for(let b=1;b<=q;b<<=1)if((q&b)&&!(d&b))s.add(p|b);
      if(!p)break;
    }
  }
  return s;
}
function criterion(q,domains){
  return domains.every(a=>domains.every(b=>bits(q&~(a|b))>2*r));
}
function assess(q,domains){
  const a=corrupt(q,domains);let good=0,ambiguous=0,globalWrong=0;
  for(const e of a){
    const overlap=a.has(e^q);
    if(overlap)ambiguous+=2;
    else {good+=2;globalWrong+=2;}
  }
  return {good,ambiguous,globalWrong};
}
const result={architectures:100,subsets:0,agreement:0,robustCost:0,baselineCost:0,robustGood:0,robustAmbiguous:0,baselineGood:0,baselineAmbiguous:0,globalWrong:0};
for(let i=0;i<100;i++){
  const {costs,domains}=sample();
  const cost=q=>costs.reduce((s,c,j)=>s+((q>>j)&1)*c,0);
  let best=null;
  for(let q=1;q<=FULL;q++){
    const criterionOK=criterion(q,domains), obs=assess(q,domains);result.subsets++;
    if(criterionOK!==(obs.ambiguous===0))throw Error("criterion discrepancy");
    result.agreement++;
    if(criterionOK&&(!best||cost(q)<cost(best)||cost(q)===cost(best)&&q<best))best=q;
  }
  if(!best)throw Error("full infeasible");
  const baseline=costs.map((c,j)=>({c,j})).sort((a,b)=>a.c-b.c||a.j-b.j).slice(0,3).reduce((q,a)=>q|(1<<a.j),0);
  const a=assess(best,domains),b=assess(baseline,domains);
  result.robustCost+=cost(best);result.baselineCost+=cost(baseline);
  result.robustGood+=a.good;result.robustAmbiguous+=a.ambiguous;
  result.baselineGood+=b.good;result.baselineAmbiguous+=b.ambiguous;result.globalWrong+=a.globalWrong;
  if(criterion(best,[...domains,FULL])||assess(best,[...domains,FULL]).ambiguous===0)throw Error("global counterexample failed");
}
emit(result);
```

Expected output:
```json
{"architectures":100,"subsets":51100,"agreement":51100,"robustCost":933,"baselineCost":413,"robustGood":2466,"robustAmbiguous":0,"baselineGood":162,"baselineAmbiguous":1276,"globalWrong":2466}
```

## Relation to prior work and limitations
The shared-risk-group literature establishes the importance of dependencies when assessing redundancy; see S. Dharanikota, R. Jain and Y. Xue, [Achieving Diversity in Optical Networks Using Shared Risk Groups (2001)](https://www.cse.wustl.edu/~jain/papers/srgpaper.htm) and [ITU-T G.7715/Y.1706 (2002)](https://www.itu.int/rec/T-REC-G.7715-200206-I/en). The present note applies the common-mode distinction to discrete scientific evidence verification and provides a tiny exact implementation. It does not assert that these ideas are novel in fault-tolerant coding or optimization.

The cases are synthetic, the fault inventory is stipulated, the signatures are complementary, and exhaustive subset search grows exponentially. The results cannot be used as an empirical rate of human or model error, a deployment claim, or evidence that undeclared dependencies are absent. Independent external replication, arbitrary noncomplementary signatures and quantitative validation of real dependency inventories remain open.

The paper contains no private logs, identifiers, sensor records or agency material. Its number claims are executable; if reproduction differs under the same seed and generator, publish the correction beside the original.
