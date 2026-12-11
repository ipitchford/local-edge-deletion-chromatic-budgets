# Local edge deletions and finite chromatic number: a classification of bipartisation budgets

Start with **manuscript.pdf**.

Version 0.1.0-candidate. DOI [10.5281/zenodo.25091168](https://doi.org/10.5281/zenodo.25091168) (all versions: [10.5281/zenodo.25091167](https://doi.org/10.5281/zenodo.25091167)).

A graph is bipartite when its vertices split into two classes with every edge running between them. Erdős, Hajnal and Szemerédi asked in 1982 how "locally bipartite" a graph of infinite chromatic number can be: if every n-vertex subgraph can be made bipartite by deleting at most f(n) edges, must the chromatic number stay finite when f grows slowly? Erdős later asked whether this can happen for every function f tending to infinity (problem #74 on the Erdős problems website). Adamczewski and Bloom answered that question negatively in 2026: some slowly growing budgets force chromatic number at most three. The paper determines exactly which budgets allow infinite chromatic number.

Main results:

- **Classification of budgets (Theorem 2.2).** Write F for the tail minimum of the budget and β for the lower exponent of n/F(n) (Definition 2.1). An infinitely chromatic graph with every n-vertex subgraph made bipartite by at most f(n) deletions exists if and only if β = 0. No regularity of f is assumed.
- **Few colours for power budgets (Corollary 2.3).** For budgets O(n^{1−1/t}) the largest chromatic number that survives every finite edge deletion is exactly ⌊t⌋ + 3, with some constant. For irregular budgets the exponent β fixes this number to within one colour (Proposition 2.4, new in this release).
- **Sharp constructions (Theorems 5.1 and 5.3).** Expanding-layer graphs attain the bound; in particular a square-root budget allows chromatic number at least four after any finite deletion, and at most five. For finite k-chromatic graphs of large odd girth the exponent 1 − 1/(k − 3) is best possible under two natural formulations, improving the exponent 1 − 1/(k − 2) of Lovász's example.
- **Signed graphs (Theorem 6.1)** and a **deterministic separator lemma near the critical power (Proposition 7.1)**.

**What is not claimed.** This is not the first negative answer to Erdős problem #74; that answer is due to Adamczewski and Bloom, and other partial results are credited in Section 1. Whether β alone determines the surviving chromatic number for irregular budgets, the exact value 4 or 5 for the square-root budget at coefficient 1, and logarithmic budgets remain open (Section 8). The scripts check finite instances only and prove no asymptotic statement.

The research, proofs, computations and drafting were carried out with AI assistance. The manuscript has not been peer reviewed and is not formally verified; `REVIEW.md` records the AI-assisted checking that was done. Author: Anonymous.

## Reproduce the checks

From `code/`:

~~~sh
uv run --with python-sat --with matplotlib python -B run_all.py
~~~

`local_checks.py` and `separator.py` need only the Python standard library; `indep_checks.py` uses the SAT solver package `python-sat` (CaDiCaL) for exact colourability decisions; `figures.py` needs Matplotlib. The run takes about 20 seconds, compares every output with `code/results/`, and ends with "ALL CHECKS PASSED".

- `local_checks.py`: exact finite tests of the constructions (expanding layers for a = 1, signed two-sheet covers, staircase and power-budget endpoint checks, random partition split probabilities).
- `separator.py`: exhaustive tests of the local exchange and redundancy steps in Lemma B.1 and Proposition 7.1 on all labelled ambient graphs on five vertices.
- `indep_checks.py`: independently written checks. Square-root and staircase budgets; the lattice graphs B_{d,M} (order, degrees, odd girth, chromatic number exactly d + 2 by SAT, cut costs); expanding-layer graphs for (M, R) = (4, 2), (4, 3), (8, 2) (not 3-colourable, 4-colourable, bipartite after deleting the middle-height edges); two-sheet covers of all 4096 signed graphs on four vertices; derived signed graphs of every connected graph on 7 to 9 vertices with odd girth at least 7.
- `figures.py`: `figure1.pdf` and `figure2.pdf`.

To rebuild the PDF: `latexmk -pdf manuscript.tex` (the bibliography is inside the source).

## Files

- `manuscript.tex`, `manuscript.pdf`, `figure1.pdf`, `figure2.pdf`: the paper.
- `code/`: scripts and `results/` (recorded outputs).
- `REVIEW.md`: the record of AI-assisted checking. It is not peer review.
- `VERIFICATION.md`: which statement is checked how.
- `AI_INDEX.md`: a short structured summary for automated readers.
- `LICENSE.md`, `licences/`: CC0 1.0 for text, figures and outputs, MIT for code, and the font licences.
- `SHA256SUMS`: digests of every other file.
