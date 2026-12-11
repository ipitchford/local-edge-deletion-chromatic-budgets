# Record of AI-assisted checking

This file records how the manuscript was checked. All of the checking was AI-assisted. **It is not peer review.** No human referee has assessed the paper. The file lists the objections raised and what was done about each.

## What was done

1. **Structured multi-role review of the earlier technical report.** Five roles were covered: editor, proof rigour, domain specialist (chromatic number, odd girth and local sparsity), a cross-disciplinary perspective (metric partitions and topological methods) and a devil's advocate. No step of any proof was found to be false. The objections concerned positioning against recent work on Erdős problem #74, exposition, small errors in examples and remarks, and implicit choices of constants.
2. **Independent proof audits by a second AI system, two rounds.** Round 1 audited both directions of the classification theorem, the window equivalence and examples, the new proposition on irregular budgets, the expanding-layer theorem, the square-root corollary, the finite Gallai–Lovász theorem, the signed-graph theorem and the separator lemma with its proposition. Round 2 audited the rewritten manuscript against the earlier report, to catch damage done by rewriting. The auditor was asked only for counterexamples and gaps.
3. **Source check.** The 1982 problem of Erdős, Hajnal and Szemerédi (Definition 3.1 and Problem 3) and Erdős's later formulations were read at source, as were the Erdős problems entry #74, the paper of Adamczewski and Bloom (arXiv:2609.25050) and the Left to Solve entries. Bibliographic records were taken from Crossref and arXiv. The 1982 paper of Rödl is cited only for the attribution recorded on the Erdős problems website.
4. **Independent computations.** Checks written for this release (`code/indep_checks.py`: exact search and a SAT solver) cover the lattice graphs, the expanding-layer graphs at three sizes, the budget examples and the signed-graph inequalities. The checks that accompanied the earlier report were re-run in a fresh copy, matched their recorded outputs, and are included.

## Objections and dispositions

### Correctness and scope

| Objection | Disposition |
|---|---|
| An example budget defined by a_{i+1} = ⌈a_i^{1+1/i}⌉ degenerates: from a_1 = 2 it gives a_i = 2^i. | The example now uses exponents 1 + i^{−1/2}, and the degeneration is noted. |
| In the expanding-layer construction the end faces of the box were assigned to the poles without saying which; the opposite assignment fails. | The face at height R + 1 maps to P₊ (joined to height −R) and the face at −R − 1 to P₋; stated in Theorem 5.1 and Figure 2. |
| The odd girth of a block was stated without accounting for cycles through the poles. | Stated as at least min(R, M/C_a); cycles through the poles have length at least 2R + 3. |
| The square-root remark could be read as saying that exactly four colours survive at coefficient one. | Remark 5.2: χ_e ≤ 5, and χ_e ≥ 4 is possible; whether five is possible at coefficient one is open. |
| Several proof details were implicit: the length of root paths, which piece a vertex belongs to, the colouring of the part outside the layers, and the order of the constants in the separator proposition. | Each is now explicit (Theorem 3.3 proof; Appendix B lists D, θ, δ, J₀, ε, c_d, J in order). |
| The irregular-budget proposition (new) missed the case β = 1. | Every divergent budget allows three colours (a disjoint union of odd cycles of growing lengths), so the range at β = 1 is {3, 4}; added to Proposition 2.4 with proof. |
| Second audit: the uniform deletion bound of Theorem 2.2 was stated for finite graphs, but with the budget checked only at existing subset sizes it fails (explicit counterexample from irregular budgets). | b_G(n) is now the maximum over sets of at most n vertices, which for infinite graphs is the original quantity and for finite graphs amounts to padding; with this definition the statement holds. |
| Second audit: the rewritten expanding-layer construction said "delete the edges at height zero"; deleting only edges with both ends at height zero leaves odd cycles (explicit 7-cycle for M = 4, R = 2). | Corrected to the edges incident with height zero, as in the earlier report and as checked by the scripts. |
| Second audit: the converse of the window equivalence used A ≤ N^{1/K} with N = ⌊A^K⌋. | Integer K and N = A^K. |
| Second audit: Table 1 and Section 1 overstated or under-qualified several comparisons (the window at integer 1/β; three colours are sharp for every divergent budget; the order log n/log log n is indicated, not proved, by Adamczewski and Bloom; the Erdős–Hajnal–Szemerédi bound is O(n^{3/2}), not n^{3/2}; parameter ranges of the girth orders in Section 6). | All corrected. |
| The inequality m/R(N) ≤ F(m) in the sufficiency proof was used without being displayed. | Written out in the proof. |

### Positioning and claims

| Objection | Disposition |
|---|---|
| The paper could be read as the first resolution of Erdős problem #74. | Section 1 states that Adamczewski and Bloom gave the negative answer and credits the Left to Solve results for the square-root budget; the contribution is the classification of budgets and the sharp colour counts. |
| The comparison with Adamczewski and Bloom came before the main theorem. | Moved after Theorem 2.2 and made precise: their three-colour bound at about log n/log log n is not implied here, and four colours survive at O(log n). |
| "Characterise all budgets" overstated the result for irregular budgets. | The classification is of when infinite chromatic number is possible; for the number of surviving colours the paper gives the exact value for power budgets and a one-colour window in general (Proposition 2.4). |
| The εn result is due to Rödl. | Credited as recorded on the Erdős problems website. |
| Missing references (metric partitions, signed graphs, topological lower bounds; the dates of two cited papers). | Added from Crossref and arXiv records, among them Bartal, Matoušek and Zaslavsky; the years of Calinescu–Karloff–Rabani (2005) and Csorba (2007) were corrected. |

### Presentation

| Objection | Disposition |
|---|---|
| A technical report with no introduction for non-specialists. | Plain-language introduction (the question, what was known, what is new, how to read), a claims table, a notation table, two figures and a sentence at the start of each section saying what it does. Long estimates moved to Appendix B. |
| Production narration and internal process material. | Removed. The paper carries one AI-assistance statement. |

### Declined or left open

- Whether β alone determines the surviving number of colours for irregular budgets (the staircase example is a natural test case), whether five colours can survive under b_G(n) ≤ √n, and the transition from three to four colours between log n/log log n and log n remain open (Section 8).
- A three-colour corollary for d = 1 by the packing method was considered and not pursued: packing alone does not yield it.
