"""Independent finite checks for the local edge-bipartisation paper. MIT licence.
Exact integer/rational arithmetic except where a float is printed as a diagnostic.
Requires python-sat (pysat) for colourability tests. Run: python -B indep_checks.py"""
import itertools, math, random, sys
from collections import deque
from fractions import Fraction
from pysat.solvers import Cadical153

def fail(msg):
    print("FAIL:", msg); sys.exit(1)

# ---------- 1. Budget exponent beta via the running ratio R(N) ----------
def running_R(fvals, N):
    """R(n) for n<=N, with F(n)=min_{m>=n} f(m) computed on [1, N2] (caller supplies long enough list)."""
    F = fvals[:]  # suffix minima
    for i in range(len(F) - 2, 0, -1):
        F[i] = min(F[i], F[i + 1])
    R, cur = [0] * (N + 1), Fraction(1)
    for n in range(1, N + 1):
        cur = max(cur, Fraction(n) / max(1, F[n]))
        R[n] = cur
    return R
# sqrt budget: R(m^2) = m exactly (F(n)=sqrt n is increasing). Use exact integer comparison n/F(n)=sqrt n.
for m in range(1, 11):
    # max_{n<=m^2} sqrt(n) = m
    if max(math.isqrt(n) for n in range(1, m * m + 1)) != m: fail("sqrt budget")
print("1a sqrt budget: R(m^2)=m for m=1..10 (exact)")
# staircase a_{i+1}=a_i^2, f(n)=a_i on [a_i,a_{i+1}); R(N) at N=a_i^{3/2}
a = [2, 4, 16, 256, 65536]
def stair_R(N):
    # running max of n/F(n); F = f since f nondecreasing; on [a_i, a_{i+1}) ratio n/a_i max at right end
    best = Fraction(1)
    for i in range(len(a) - 1):
        lo, hi = a[i], a[i + 1] - 1
        if lo > N: break
        best = max(best, Fraction(min(hi, N), a[i]))
    return best
for i in range(1, 4):
    N = math.isqrt(a[i] ** 3)  # a_i^{3/2}
    R = stair_R(N)
    print(f"1b staircase a_i={a[i]}: N=a_i^1.5={N}, R(N)={R}, log R/log N={math.log(R)/math.log(N):.6f}")
    # check the minimum of log R/log N over N in [a_i, a_{i+1}) is attained near a_i^{3/2}
    Ns = [a[i] + j * (a[i + 1] - a[i]) // 400 for j in range(400)]
    mn = min(math.log(stair_R(n)) / math.log(n) for n in Ns)
    print(f"   min over a grid of N in [a_i,a_(i+1)): {mn:.6f}")
# the bundle's alternative example a_{i+1}=ceil(a_i^{1+1/i}) degenerates to powers of two
b_ = [2]
for i in range(1, 8):
    x = b_[-1]; e = Fraction(i + 1, i)
    # exact ceil of x^{(i+1)/i}: smallest integer y with y^i >= x^{i+1}
    y = round(x ** float(e))
    while y ** i < x ** (i + 1): y += 1
    while (y - 1) ** i >= x ** (i + 1): y -= 1
    b_.append(y)
print("1c a_{i+1}=ceil(a_i^{1+1/i}) from a_1=2:", b_, "(powers of two: example degenerate)")

# ---------- helpers ----------
def colourable(n, edges, c):
    s = Cadical153(); var = lambda v, k: v * c + k + 1
    for v in range(n): s.add_clause([var(v, k) for k in range(c)])
    for u, v in edges:
        for k in range(c): s.add_clause([-var(u, k), -var(v, k)])
    # symmetry: vertex 0 colour 0
    if n: s.add_clause([var(0, 0)])
    r = s.solve(); s.delete(); return r
def odd_girth(n, adj):
    best = math.inf
    for s0 in range(n):
        dist = {s0: 0}; par = {s0: -1}; q = deque([s0])
        while q:
            u = q.popleft()
            for w in adj[u]:
                if w not in dist: dist[w] = dist[u] + 1; q.append(w)
                elif dist[w] == dist[u]: best = min(best, 2 * dist[u] + 1)
    return best  # shortest odd closed walk = shortest odd cycle
def bipartite(n, adj):
    col = [-1] * n
    for s0 in range(n):
        if col[s0] >= 0: continue
        col[s0] = 0; q = deque([s0])
        while q:
            u = q.popleft()
            for w in adj[u]:
                if col[w] < 0: col[w] = 1 - col[u]; q.append(w)
                elif col[w] == col[u]: return False
    return True

rng = random.Random(6)
# ---------- 2. Lemma 4.1: the lattice Borsuk graph B_{d,M} ----------
def Bgraph(d, M):
    V = [x for x in itertools.product(range(-M, M + 1), repeat=d + 1) if max(map(abs, x)) == M]
    idx = {x: i for i, x in enumerate(V)}
    E = []
    for i, x in enumerate(V):
        for j in range(i + 1, len(V)):
            y = V[j]
            if max(abs(p + q) for p, q in zip(x, y)) <= 1: E.append((i, j))
    return V, E
for d, M in [(1, 2), (1, 3), (1, 5), (2, 2), (2, 3), (3, 2)]:
    V, E = Bgraph(d, M); n = len(V); adj = [[] for _ in range(n)]
    for u, v in E: adj[u].append(v); adj[v].append(u)
    if n != (2 * M + 1) ** (d + 1) - (2 * M - 1) ** (d + 1): fail("order")
    maxdeg = max(map(len, adj)); og = odd_girth(n, adj)
    chi_low = not colourable(n, E, d + 1); chi_up = colourable(n, E, d + 2)
    # deterministic witness of the edge bound on the whole graph: best sign(a.x) colouring over a grid of a
    best = min(sum(1 for u, v in E if (sum(c * t for c, t in zip(av, V[u])) > 0) == (sum(c * t for c, t in zip(av, V[v])) > 0))
               for av in [[rng.uniform(-1, 1) for _ in range(d + 1)] for _ in range(300)])
    print(f"2 B_({d},{M}): n={n} edges={len(E)} maxdeg={maxdeg}<=3^{d+1}={3**(d+1)} oddgirth={og}>=2M={2*M} "
          f"chi={'%d'%(d+2) if chi_low and chi_up else '?'} best_hyperplane_cut_cost={best} vs (d+1)*n*maxdeg/(2M)={(d+1)*n*maxdeg/(2*M):.1f}")
    if not (chi_low and maxdeg <= 3 ** (d + 1) and og >= 2 * M): fail("Lemma 4.1")

# ---------- 3. Theorem 5.1: expanding layers ----------
def layers(a, M, R):
    pts = []; idx = {}
    for h in range(-R, R + 1):
        L = 2 ** abs(h) * M
        for u in itertools.product(range(-L, L + 1), repeat=a + 1):
            if max(map(abs, u)) == L:
                idx[(u, h)] = len(pts); pts.append((u, h, L))
    n = len(pts); E = set(); byh = {}
    for i, (u, h, L) in enumerate(pts): byh.setdefault(h, []).append(i)
    for i, (u, h, L) in enumerate(pts):
        for k in (-h - 1, -h, -h + 1):
            for j in byh.get(k, []):
                if j <= i: continue
                v, _, L2 = pts[j]; m = min(L, L2)
                # ||u/L + v/L2||_inf <= 3/m, exact integer form: |u_c*L2 + v_c*L| * m <= 3*L*L2
                if all(abs(uc * L2 + vc * L) * m <= 3 * L * L2 for uc, vc in zip(u, v)): E.add((i, j))
    Pp, Pm = n, n + 1  # P+ joined to height -R, P- to height +R, poles adjacent
    E |= {(i, Pp) for i in byh[-R]} | {(i, Pm) for i in byh[R]} | {(Pp, Pm)}
    return pts, sorted(E), n + 2
for a_, M, R in [(1, 4, 2), (1, 4, 3), (1, 8, 2)]:
    pts, E, n = layers(a_, M, R); adj = [[] for _ in range(n)]
    for u, v in E: adj[u].append(v); adj[v].append(u)
    not3 = not colourable(n, E, a_ + 2); col4 = colourable(n, E, a_ + 3)
    E0 = [(u, v) for u, v in E if u < len(pts) and v < len(pts) and (pts[u][1] == 0 or pts[v][1] == 0)]
    rest = [[] for _ in range(n)]
    for u, v in E:
        if (u, v) not in set(E0): rest[u].append(v); rest[v].append(u)
    bip = bipartite(n, rest)
    maxdeg_np = max(len(adj[i]) for i in range(len(pts)))
    og = odd_girth(n, adj)
    print(f"3 layers a={a_} M={M} R={R}: n={n} edges={len(E)} not {a_+2}-colourable={not3} {a_+3}-colourable={col4} "
          f"height-0 edges={len(E0)} rest bipartite={bip} max nonpole degree={maxdeg_np} odd girth={og}")
    if not (not3 and bip): fail("Theorem 5.1 small case")

# ---------- 4. Theorem 6.1: signed reductions on small cases ----------
def neg_girth_and_balanced(n, sedges):
    """sedges: list of (u,v,sign). Returns shortest negative closed walk length (= negative girth) via
    BFS in the sign double cover, and chi_b by brute force."""
    nb = [[] for _ in range(n)]
    for u, v, s in sedges: nb[u].append((v, s)); nb[v].append((u, s))
    g = math.inf
    for s0 in range(n):
        dist = {(s0, 1): 0}; q = deque([(s0, 1)])
        while q:
            x, t = q.popleft()
            for y, s in nb[x]:
                st = (y, t * s)
                if st not in dist: dist[st] = dist[(x, t)] + 1; q.append(st)
        if (s0, -1) in dist: g = min(g, dist[(s0, -1)])
    def balanced(S):
        S = set(S); sg = {}
        for s0 in S:
            if s0 in sg: continue
            sg[s0] = 1; q = deque([s0])
            while q:
                x = q.popleft()
                for y, s in nb[x]:
                    if y not in S: continue
                    if y not in sg: sg[y] = sg[x] * s; q.append(y)
                    elif sg[y] != sg[x] * s: return False
        return True
    chib = None
    for c in range(1, n + 1):
        for lab in itertools.product(range(c), repeat=n):
            if lab[0] != 0: continue
            if all(balanced([v for v in range(n) if lab[v] == k]) for k in range(c)): chib = c; break
        if chib: break
    return g, chib
def chromatic(n, E):
    for c in range(1, n + 1):
        if colourable(n, E, c): return c
pairs4 = list(itertools.combinations(range(4), 2)); cnt = 0
for states in itertools.product(range(4), repeat=6):  # none, +, -, both
    sed = []
    for (u, v), st in zip(pairs4, states):
        if st in (1, 3): sed.append((u, v, 1))
        if st in (2, 3): sed.append((u, v, -1))
    g, chib = neg_girth_and_balanced(4, sed)
    # two-sheet cover: (x,a) -> index 2x + (a==-1); pairs adjacent; edge xy sign s joins (x,a)-(y,-s a)
    cov = set((2 * x, 2 * x + 1) for x in range(4))
    for u, v, s in sed:
        for aa in (1, -1):
            bb = -s * aa
            i, j = 2 * u + (aa == -1), 2 * v + (bb == -1)
            cov.add((min(i, j), max(i, j)))
    cov = sorted(cov); adj = [[] for _ in range(8)]
    for i, j in cov: adj[i].append(j); adj[j].append(i)
    og = odd_girth(8, adj); chi = chromatic(8, cov)
    if not (og >= g and chib <= chi - 1): fail(f"double cover {states}")
    cnt += 1
print(f"4a two-sheet cover: odd girth >= negative girth and chi_b <= chi-1 on all {cnt} signed graphs on 4 vertices")
import subprocess
def geng_graphs(n):
    out = subprocess.run(["/opt/homebrew/bin/geng", "-ctq", str(n)], capture_output=True, text=True).stdout
    for g6 in out.split():
        nn = ord(g6[0]) - 63; bits = []
        for ch in g6[1:]:
            x = ord(ch) - 63; bits += [(x >> (5 - t)) & 1 for t in range(6)]
        E = []; b = 0
        for v in range(1, nn):
            for u in range(v):
                if bits[b]: E.append((u, v))
                b += 1
        yield nn, E
tested = 0
for nn in (7, 8, 9):
    for n, E in geng_graphs(nn):
        adj = [[] for _ in range(n)]
        for u, v in E: adj[u].append(v); adj[v].append(u)
        og = odd_girth(n, adj)
        if og < 7 or og == math.inf: continue
        sed = set(); reach = {}
        for x in range(n):
            reach = {0: {x}}
            for j in (1, 2, 3):
                reach[j] = {w for y in reach[j - 1] for w in adj[y]}
                for y in reach[j]:
                    if y != x: sed.add((min(x, y), max(x, y), (-1) ** j))
        g, chib = neg_girth_and_balanced(n, sorted(sed)); chi = chromatic(n, E)
        if not (3 * g >= og and chi <= chib + 1): fail("derived signed graph")
        tested += 1
print(f"4b derived signed graph: 3 g_- >= odd girth and chi <= chi_b+1 on all {tested} connected graphs with 7-9 vertices and odd girth >= 7 (nauty geng -ct)")
print("ALL INDEPENDENT LOCAL CHECKS PASSED")
