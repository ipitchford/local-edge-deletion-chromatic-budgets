# AI index

- Title: Local edge deletions and finite chromatic number: a classification of bipartisation budgets
- Version 0.1.0-candidate. DOI: [10.5281/zenodo.25091168](https://doi.org/10.5281/zenodo.25091168) (all versions [10.5281/zenodo.25091167](https://doi.org/10.5281/zenodo.25091167)). Files: [manuscript.pdf](manuscript.pdf) ([source](manuscript.tex)), [VERIFICATION.md](VERIFICATION.md), [REVIEW.md](REVIEW.md), [code/run_all.py](code/run_all.py), [code/results/](code/results/), [LICENSE.md](LICENSE.md), [SHA256SUMS](SHA256SUMS).
- Author: Anonymous. Date: 11 December 2026. Licence: text CC0-1.0, code MIT.
- Status: AI-assisted research; internally checked by AI-assisted review and proof audits; not peer reviewed; not formally verified.
- Field: graph theory (chromatic number, odd cycles, edge deletion; Erdős problem #74).
- Question: for which functions f does some graph of infinite chromatic number have every n-vertex subgraph made bipartite by at most f(n) edge deletions?
- Main result: such a graph exists if and only if the budget exponent β(f) = liminf log R(N)/log N is zero, where R(N) = max over n ≤ N of n/max(1, F(n)) and F is the tail minimum of f (Theorem 2.2).
- Further results: exact surviving colour count ⌊t⌋ + 3 for budgets O(n^{1−1/t}) (Corollary 2.3); a one-colour window for irregular budgets (Proposition 2.4); sharp expanding-layer constructions (Theorem 5.1); the finite Gallai–Lovász exponent 1 − 1/(k − 3) (Theorem 5.3); signed graphs (Theorem 6.1); a separator refinement near critical powers (Proposition 7.1).
- Prior work credited: Erdős–Hajnal–Szemerédi 1982; Lovász; Rödl (as attributed on the Erdős problems site); Adamczewski–Bloom 2026 (negative answer to #74); Left to Solve formalisations for the square-root budget.
- Not claimed: first resolution of Erdős #74; whether β alone fixes the colour count; five colours under √n at coefficient one.
- Checks: `code/run_all.py` (finite instances only; exact arithmetic and SAT).
