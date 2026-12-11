# What is checked, and how

Every theorem in the paper is proved in the text. The computations below test finite instances of the constructions and of individual proof steps; they cannot prove an asymptotic statement, and none is presented as a proof. Exact decisions (colourability, odd girth, bipartiteness) are made by exhaustive search or by a SAT solver; no floating-point value decides any check.

| Statement | Proof | Finite check | Script and recorded output |
|---|---|---|---|
| Definition 2.1 and examples (square-root budget, staircase, the corrected degenerate example) | Section 2 | R(m²) = m exactly for f = √n; staircase ratio log R/log N = 1/3 at the plateau ends; the recursion a_{i+1} = ⌈a_i^{1+1/i}⌉ stays at powers of 2 (the reason the example uses exponents 1 + i^{−1/2}) | `indep_checks.py` → `results/indep_checks.txt`; `local_checks.py` (power-budget endpoints, staircase subsequence) |
| Theorem 2.2, necessity (β = 0 is needed) | Section 3 | random-partition split probabilities (exact, 720 orders) | `local_checks.py` |
| Theorem 2.2, sufficiency; Lemma 4.1 (lattice graphs B_{d,M}) | Section 4 | for (d, M) = (1,2), (1,3), (1,5), (2,2), (2,3), (3,2): vertex count, maximum degree ≤ 3^{d+1}, odd girth ≥ 2M, chromatic number exactly d + 2 (SAT), hyperplane cut cost below the bound | `indep_checks.py` |
| Theorem 5.1 (expanding layers) | Section 5 | a = 1 and (M, R) = (4, 2), (4, 3), (8, 2): not 3-colourable, 4-colourable, bipartite after deleting the edges incident with height 0, odd girth 5, 5, 7; edge count 10329 for (4, 3) agrees with the earlier report | `indep_checks.py`, `local_checks.py` |
| Corollary 2.3, Remark 5.2, Theorem 5.3 | Sections 2 and 5 | covered by the rows above at small scale only | — |
| Theorem 6.1 (signed graphs) | Section 6 | two-sheet cover of all 4096 signed graphs on 4 vertices: odd girth ≥ negative girth and χ_b ≤ χ − 1; derived signed graphs of all 21 connected graphs on 7 to 9 vertices with odd girth ≥ 7: 3g₋ ≥ odd girth and χ ≤ χ_b + 1 | `indep_checks.py`, `local_checks.py` |
| Proposition 7.1, Lemma B.1 (separator exchange) | Appendix B | every active subset, optimum and centre for all 1024 labelled ambient graphs on 5 vertices, radius 1 | `separator.py` |
| Proposition 2.4 (irregular budgets) | Sections 3 and 4 | none beyond the rows above | — |

No part of the paper is formally verified. The Lean formalisations mentioned in Section 1 concern earlier results by others (the negative answer to Erdős problem #74 and the square-root case); this paper does not rely on them.
