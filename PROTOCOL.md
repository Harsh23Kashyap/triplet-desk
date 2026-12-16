# Triplet Desk — prospective conversion audit

Frozen before census execution,16December2026. This is a mathematical input/conversion diagnostic, not the IDEAlign human-alignment benchmark. Full source text and all figures/tables were read before this protocol. Versioned paper2509.02855v2 Figure1 shows unordered i<j denominator; Equation4 shows ordered i!=j. Both interpretations are retained. No assertion about which convention produced the authors' results; that evaluation code and expert data are unavailable in the pinned public snapshot3b1c7c2.

## Inputs, fixed independently of outcomes

A. All21^3=9,261 generic symmetric nonnegative affinity triples (AB,AC,BC), each edge in{0,1/20,...,1}; include allzero, no cherry-picking. Generic affinities are not assumed feasible cosine Gram matrices. Mark exact PSD feasibility using determinant1+2abc−a²−b²−c²>=0, with edge magnitudes<=1. Do not discard infeasible triples: distinguish their meaning.

B. Fourteen distinct exact rational2Dunit vectors: ((1−t²)/(1+t²),2t/(1+t²)) for integer t=−6..6, plus(−1,0). All364unordered triples of distinct vectors. Compute exact dotproduct edges, including negatives. Their Gram matrices are PSD by construction; this tests valid cosine inputs, not human or textual semantic similarity. No clipping/shifting of cosines.

C. All six permutations of item labels for every basecase, as invariance checks. No stochastic model, learned parameter, newexpertlabel, paidAPI, or tuning. Exact rational arithmetic except declared floating softmax/Hellinger diagnostics. No statisticalCI for this finite census.

## Methods and known algebra BEFORE outcomes

1. Literal Equation4: qA=1−(a+b)/(2T),qB=1−(a+c)/(2T),qC=1−(b+c)/(2T),T=a+b+c; undefined ifT=0. These weights sum2, not1. Do not compute a standard Hellinger distance from unnormalizedweights or call them probabilities.
2. Normalize literal weights by their sum: pA=(T+c)/(4T), etc. For nonnegativeinput/T>0 eachp∈[1/4,1/2]. This ceiling is known analytically and is not an empirical discovery. No claim this version was used by sourceauthors.
3. Figure1 unordered interpretation: pA=1−(a+b)/T=c/T, pB=b/T,pC=a/T. This is the ordinary opposite-edge control already represented in the paper, not a new correction/algorithm. Undefined ifT=0. On signedcosines test validity separately: mixedsigns can yield invalidprobabilities.
4. Domain guard: use method3 only when all affinityedges>=0,T>0; otherwise abstain. Abstention is not correctness or expertalignment. This guard restricts validnegative-cosine inputs and may abstain even if algebraic ratios happen to make a valid distribution; count that cost.
5. Uniform(1/3 each) always-defined baseline. No semantic correctness asserted.
6. Ordinary softmax over negative incident-affinity sums, fixedtemperature1; stable maxsubtraction. Alwaysfinitevalid for these boundedinputs. This is a standardcontrol, not a learned/improvedmetric. Float tolerance1e−12 fornormalization/equivariance only; fixed atfreeze.

## Endpoints

Primary: for each method, exact/declaredfloat validity counts (defined, nonnegative, sum1), separated by inputfamily and PSD status. Everycase retained. Record guardabstention count, not as success. Literal massidentity and normalizedliteral range checked for all applicable nonnegativecases, not inferred from a few examples.

Secondary: all six labelpermutations equivariance and positive scalinginvariance×7 for ratio methods; strongFigure1/oppositeedge equality. Report the knownnormalizedliteral onehot Hellinger lowerbound sqrt(1−sqrt(1/2))≈.541196, conditional on nonnegativeinput and uniformrenormalization. No match of that constant to a source table can establish causation or implementationdetails. For validdistributions only, optionally Hellinger tothreeunanimousunitreferencevectors plusuniform; these are authoredreferences, not expertdata, no aggregate predictiongain claim. No sourceannotation text is required/published.

## Execution and checks

Commit protocol, deterministic inputgenerator, collector and independentchecker before census. Save first complete outputs before analysis; preserve failures and anyprospectiveamendment. Independentchecker does not import collector: builds a symmetric3×3matrix, sums offdiagonals underboth conventions, recomputes allfractions, Gram feasibility, validity, permutations, aggregatecounts. Fresh complete repeat must match scientificoutputbytes; timing excluded. Seal original inputs/code/results.

Application: an inputreview desk with actual savedexamples, arbitraryusertriplet sandbox clearlymarked unsaved, twoformula conventions sidebyside, mass/negativeinput/PSD checks, simplex orbargraph, finiteclicktoplayexplanation and memoexport. A comparison tool, not a teachercoach or expertreplacement. Researchquestion/finding/action first, details on demand. NativebrowserQA and actualartifact/local/hosted parity precede publication. Rawpaper andunlicensedsource remain private. Preservepublicattribution, advisingrestriction, original294contactexclusions; noemail/forms/LinkedIn/Slack writes.
