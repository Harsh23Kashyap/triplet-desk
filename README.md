# Triplet Desk

[Open the review desk](https://harsh23kashyap.github.io/triplet-desk/)

An exact input/conversion audit related to Nam, Langlois, Malamut, Tan and Demszky's *IDEAlign*, arXiv:2509.02855v2. The paper's Figure 1 and Equation 4 use different denominator conventions. This project distinguishes them; it does not establish which implementation produced the authors' reported results.

## What was tested

9,261 generic nonnegative affinity triples and 364 valid cosine triples from exact rational unit vectors, each under all six item permutations. The study tests normalization, signed outputs, zero totals, cosine Gram feasibility and abstention. It has no source expert labels, newly generated model annotations or semantic-accuracy result.

In the constructed cosine grid, the figure's ratio conversion is invalid in 161/364 cases. A nonnegative-domain guard abstains in 178/364, including 17 whose signed ratios happen to be valid. Uniform and ordinary softmax are valid on all 364. Validity does not mean accuracy. The figure's ordinary opposite-edge mapping is a strong control already in the source, not a new correction.

See FINDINGS.md and the prospectively frozen PROTOCOL.md. The protocol's algebraic mass/range predictions were known before the census, not discovered from its counts. No claim that these grid frequencies describe real text embeddings.

## Interactive application

Inspect five illustrative saved cases or search the complete census. Enter exact fractions or decimals in a separate exploratory sandbox. Review the triangle of inputs, formula convention, output mass, signed probabilities, cosine feasibility and the guard's coverage cost. Save a local review and export its exact values and evidence hash. No notes are transmitted.

Saved evidence is loaded in hash-verified bundles. The browser's exact rational arithmetic matches all 9,625 cases across six methods. Invalid or undefined outputs do not get a probability chart or standard Hellinger distance. Reference distances use authored one-hot/uniform examples, not teacher judgments.

## Reproduce

Python 3.11+ standard library and Node 18+; no package installation, model weights or paid service.

```
python study.py --out reproduction-results
python check.py reproduction-results
node check_browser_math.mjs
python scripts/check_saved.py
python scripts/build_site.py
python -m http.server 8000 --directory site
```

The collector refuses an existing destination. Original first-results are retained. The independent checker does not import collector logic; it reconstructs matrix sums, exact fractions, input coverage, Gram determinants, validity, permutations and authored-reference distances. A complete local repeat produced byte-identical outputs. CI runs a fresh complete census, compares inputs and summary bytes exactly, every rational/primary field exactly, and only floating diagnostic leaves within 1e−12, checks browser arithmetic and the full projection, then publishes the site.

## Scope and sources

Versioned paper: https://arxiv.org/abs/2509.02855v2

Inspected snapshot: https://github.com/EduNLP/IDEAlign/tree/3b1c7c2cbdf7eab7253d3b66d8d6b5f2e6c86444

The inspected source has an update warning and does not contain the expert data or conversion evaluator. No paper PDF, original classroom data or unlicensed upstream code is redistributed. This is an independently written mathematical audit, not the paper's human-alignment benchmark. Dora Demszky's external master's advising restriction is respected; this repository does not imply an opening or endorsement.

Native local checks cover example/method controls, sandbox errors, search, pagination, note recovery, actual JSON export, editor cancellation, missing-case retry, keyboard entry and phone/tablet/200% text layouts. Manual spoken screen-reader testing, OS reduced-motion emulation, performance measurement and exhaustive editor formatting remain gaps.
