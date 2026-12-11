"""Figures for the local edge-deletion paper. MIT licence. Deterministic."""
import sys, itertools
import matplotlib; matplotlib.use("pdf")
import matplotlib.pyplot as plt
out = sys.argv[1]
plt.rcParams.update({"font.size": 9, "font.family": "serif", "pdf.fonttype": 42})
# Figure 1: largest chi_e against budget exponent 1-1/t
fig, ax = plt.subplots(figsize=(6.0, 3.1))
for a in range(1, 7):
    t0, t1 = a, a + 1
    ax.plot([1 - 1 / t0, 1 - 1 / t1], [a + 3, a + 3], color="#173E43", lw=2)
    ax.plot([1 - 1 / t0], [a + 3], "o", color="#173E43", ms=4, mfc="white")
ax.annotate("integer $t$: value $t+3$\nwith some constant", xy=(0.5, 5), xytext=(0.55, 3.3), fontsize=7.5,
            arrowprops=dict(arrowstyle="->", lw=0.7))
ax.plot([0.0], [3], "s", color="#842F59", ms=5)
ax.annotate("$\\log n/\\log\\log n$: $\\chi\\leq 3$ (Adamczewski--Bloom)", xy=(0.0, 3), xytext=(0.06, 2.85), fontsize=7.5,
            arrowprops=dict(arrowstyle="->", lw=0.7))
ax.plot([0.0], [4], "^", color="#173E43", ms=5)
ax.annotate("$O(\\log n)$: $\\chi_{\\rm e}\\geq 4$ possible", xy=(0.0, 4), xytext=(0.04, 4.6), fontsize=7.5,
            arrowprops=dict(arrowstyle="->", lw=0.7))
ax.set_xlim(-0.02, 0.9); ax.set_ylim(2.5, 10.5)
ax.set_xlabel("budget exponent $1-1/t$ in $b_G(n)=O(n^{1-1/t})$")
ax.set_ylabel("largest possible $\\chi_{\\rm e}(G)$")
ax.text(0.62, 9.6, "$n^{1-o(1)}$ budgets: $\\chi_{\\rm e}=\\infty$ possible\nas $t\\to\\infty$ (Theorem 2.2)", fontsize=7.5)
ax.grid(alpha=0.25, lw=0.5)
fig.tight_layout(); fig.savefig(out + "/figure1.pdf"); plt.close(fig)
# Figure 2: one block for a=1 (boundaries of squares at heights -2..2, mesh doubling away from 0)
fig, ax = plt.subplots(figsize=(6.2, 2.05))
M, R = 2, 2
for h in range(-R, R + 1):
    L = 2 ** abs(h) * M
    pts = [u for u in itertools.product(range(-L, L + 1), repeat=2) if max(map(abs, u)) == L]
    cx = 2.7 * h
    xs = [cx + 0.95 * u[0] / L for u in pts]; ys = [0.95 * u[1] / L for u in pts]
    ax.plot(xs, ys, ".", ms=2.2 if abs(h) == 2 else 3.2, color="#173E43")
    ax.text(cx, -1.5, f"$h={h}$", ha="center", fontsize=8)
    ax.text(cx, -1.95, f"mesh $1/{L}$", ha="center", fontsize=7.5)
xl, xr = -2.7 * R - 1.9, 2.7 * R + 1.9
for y in (-0.95, -0.3, 0.3, 0.95):
    ax.plot([xl, -2.7 * R - 0.95], [0, y], lw=0.4, color="#842F59")
    ax.plot([xr, 2.7 * R + 0.95], [0, y], lw=0.4, color="#842F59")
ax.plot([xl], [0], "o", color="#842F59"); ax.text(xl, 0.25, "$P_+$", ha="center", fontsize=8)
ax.plot([xr], [0], "o", color="#842F59"); ax.text(xr, 0.25, "$P_-$", ha="center", fontsize=8)
ax.text(0, 1.25, "$(u,h)\\sim(v,k)$ when $|h+k|\\leq1$ and $u\\approx-v$;  $P_+$ meets height $-R$, $P_-$ meets height $R$, and $P_+P_-$ is an edge", ha="center", fontsize=7.2)
ax.set_xlim(-8.2, 8.2); ax.set_ylim(-2.15, 1.45); ax.set_aspect("equal"); ax.axis("off")
fig.tight_layout(pad=0.2); fig.savefig(out + "/figure2.pdf"); plt.close(fig)
print("figures written")
