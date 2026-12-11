"""Rerun every finite check of the local edge-deletion paper and compare with code/results/.
Usage (from this folder):  uv run --with python-sat --with matplotlib python -B run_all.py
Exits non-zero on any failure or mismatch. MIT licence."""
import subprocess, sys, tempfile, time
from pathlib import Path
here = Path(__file__).resolve().parent
jobs = ["local_checks.py", "separator.py", "indep_checks.py"]
ok = True
for name in jobs:
    t = time.perf_counter()
    out = subprocess.run([sys.executable, "-B", name], cwd=here, capture_output=True, text=True)
    ref = (here / "results" / (Path(name).stem + ".txt")).read_text()
    same = out.returncode == 0 and out.stdout == ref
    ok &= same
    print(f"{name}: exit {out.returncode}, {time.perf_counter() - t:.1f} s, {'matches recorded output' if same else 'MISMATCH'}")
    if not same: print(out.stdout[-2000:], out.stderr[-2000:])
with tempfile.TemporaryDirectory() as d:
    fig = subprocess.run([sys.executable, "-B", "figures.py", d], cwd=here, capture_output=True, text=True)
    print("figures.py:", "ok" if fig.returncode == 0 else "FAILED (matplotlib missing?)")
print("ALL CHECKS PASSED" if ok else "SOME CHECKS FAILED")
sys.exit(0 if ok else 1)
