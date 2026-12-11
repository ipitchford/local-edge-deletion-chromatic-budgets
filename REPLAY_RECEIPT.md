# Replay receipt (release 0.1.0-candidate)

Fresh copy of the frozen candidate, run from `code/` on 2026-12-11T12:53:00Z (ended 2026-12-11T12:53:21Z):

    uv run --with python-sat --with matplotlib python -B run_all.py

- Interpreter: CPython 3.11.14 (via uv), python-sat 1.9.dev27 matplotlib 3.11.2; nauty 2.9.3 (`geng`, Homebrew); one thread; macOS (arm64).
- Result: exit 0, ends `ALL CHECKS PASSED`. `local_checks.py`, `separator.py` and `indep_checks.py` reproduced their recorded outputs in `code/results/` exactly; `figures.py` regenerated both figures into a temporary folder (not byte-compared). Wall time about 20 seconds. The package files were unchanged by the run.
- Negative controls: an altered recorded value (edge count 10329 changed to 10330) gives `SOME CHECKS FAILED` and exit 1; replacing the antipodal adjacency of the lattice graphs by ordinary adjacency makes `indep_checks.py` stop with `FAIL: Lemma 4.1`; the three check scripts use explicit checks rather than `assert`, and reproduce their recorded outputs under `python -O`.
- After the replay only the DOI line in manuscript.tex, the rebuilt manuscript.pdf, the DOI paragraph in README.md, the DOI and file links in AI_INDEX.md, SHA256SUMS and these release records changed; no code or recorded output changed.
- `indep_checks.py` calls nauty's `geng` at the fixed path `/opt/homebrew/bin/geng`; README.md does not list this dependency (see ENVIRONMENT.txt).
- GitHub CI (Linux, CPython 3.12 via uv, nauty from the Ubuntu archive linked to that path) runs `sha256sum -c SHA256SUMS` and the same `run_all.py` command on every push.
