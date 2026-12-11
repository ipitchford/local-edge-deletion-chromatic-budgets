"""Exact finite tests of the chromatic paper, using only Python's standard library.
The tests are deliberately independent of the asymptotic constants in the proof.
"""
from itertools import combinations, product, permutations
from fractions import Fraction as Q
from collections import deque
from math import factorial
from random import Random

def require(b):
    if not b: raise AssertionError("failed mathematical check")

def neg_girth(n, E):
    arcs = [[] for _ in range(n)]
    for u,v,s in E:
        arcs[u].append((v,s)); arcs[v].append((u,s))
    best=10**6
    for u in range(n):
        q=deque([(u,1)]); d={(u,1):0}
        while q:
            i,s=q.popleft()
            if (i,s)==(u,-1):
                best=min(best,d[i,s])
                break
            for j,t in arcs[i]:
                if (j,s*t) not in d:
                    d[j,s*t]=d[i,s]+1
                    q.append((j,s*t))
    return best

def chrom(n,E):
    # Every independent mask, then exact minimum cover by disjoint masks
    forbidden=[(1<<i)|(1<<j) for i,j in E]
    good=[not any(x&mask==x for x in forbidden) for mask in range(1<<n)]
    return partition(good)
def partition(good):
    best=[0]*len(good)
    for z in range(1,len(good)):
        if good[z]: best[z]=1; continue
        b=z.bit_count()
        i=(z-1)&z
        while i:
            if good[i]: b=min(b,1+best[z^i])
            i=(i-1)&z
        best[z]=b
    return best[-1]
def balanced(n,E):
    good=[False]*(1<<n)
    for s in product((-1,0,1),repeat=n):
        if all(s[i]*s[j] in (0,t) for i,j,t in E):
            good[sum((x!=0)<<i for i,x in enumerate(s))]=True
    return partition(good)

def lifts():
    n=4
    pairs=list(combinations(range(n),2))
    counts=[0]*5
    for code in product(range(4),repeat=len(pairs)):
        E=[(u,v,s) for (u,v),c in zip(pairs,code) for s in (1,-1) if c&(1 if s==1 else 2)]
        F={(2*i,2*i+1) for i in range(n)}
        for i,j,s in E:
            for a in (0,1):
                F.add((2*i+a,2*j+(a if s==-1 else 1-a)))
        b=balanced(n,E); counts[b]+=1
        require(chrom(2*n,F)>=b+1)
        require(neg_girth(2*n,[(i,j,-1) for i,j in F])>=neg_girth(n,E))
    print('Signed lift graphs with digons on 4 vertices:',sum(counts),'by balanced number 1..4:',counts[1:])
    # Short walk reduction in the other direction including non-bipartite examples
    examples=0
    for n in range(3,10):
        for extra in [False,True]:
            N=n+int(extra)
            H={tuple(sorted((i,(i+1)%n))) for i in range(n)}
            if extra:H.add((0,n))
            if n%2 and n<7:continue
            P=set()
            for i in range(N):
                front={i}
                for t in [1,2,3]:
                    front={y for x in front for y in range(N) if tuple(sorted((x,y))) in H}
                    for j in front:
                        if i<j:P.add((i,j,(-1)**t))
            require(balanced(N,P)+1>=chrom(N,H))
            require(3*neg_girth(N,P)>=neg_girth(N,[(u,v,-1) for u,v in H]))
            examples+=1
    print('Signed cube on cycles, with and without one leaf:',examples)

def partition_test():
    # Integral over the random radius is exact: distances and interval ends are integers.
    N=6; B=4; r=1
    D=[[abs(a-b) for a in [0,1,4,7,9,12]] for b in [0,1,4,7,9,12]]
    p=[0]*N
    for order in permutations(range(N)):
        for U in range(B,2*B):
            keys=[next(a for a in order if D[x][a]<=U) for x in range(N)]
            for x in range(N):
                p[x]+=len({keys[y] for y in range(N) if D[x][y]<=r})>1
    prob=[Q(v,factorial(N)*B) for v in p]
    for x in range(N):
        # per-rank intersection lengths, a stricter bound than the harmonic estimate
        q=sum(Q(max(0,min(2*B,h+r)-max(B,h-r)),B*i) for i,h in enumerate(sorted(D[x]),1))
        require(prob[x]<=q)
    print('Exact split probabilities, 720 orders and 4 radius intervals:',*[str(v) for v in prob])

def cone(a,M,R):
    # Check the rounding homomorphism on all fine-grid comparable neighbouring pairs
    # on the box. In a unit cube such pairs exhaust the edges of the staircase subdivision.
    L=2**R*M
    def rnd(x,f): return (1 if x>0 else -1)*((2*abs(x)+f-1)//(2*f))
    def pi(p):
        h=p[-1]
        if abs(h)==R+1: return h,()
        return h,tuple(rnd(v,2**(R-abs(h))) for v in p[:-1])
    def neg(q):return -q[0],tuple(-u for u in q[1])
    def adj(x,y):
        if x==y:return False
        h,u=x; k,v=y
        if not u and not v:return h==-k
        if not u:return k==(-R if h>0 else R)
        if not v:return adj(y,x)
        l1=M*2**abs(h);l2=M*2**abs(k)
        return abs(h+k)<=1 and all(abs(i*l2+j*l1)<=3*max(l1,l2) for i,j in zip(u,v))
    axes=[L]*(a+1)+[R+1]
    points=set()
    for j,A in enumerate(axes):
        for x in (-A,A):
            points.update(product(*[range(-b,b+1) if k!=j else [x] for k,b in enumerate(axes)]))
    imgs={p:pi(p) for p in points}
    require(len(set(imgs.values()))==2+sum((2*M*2**abs(h)+1)**(a+1)-(2*M*2**abs(h)-1)**(a+1) for h in range(-R,R+1)))
    cnt=0
    deltas=list(product((0,1),repeat=len(axes)))
    for p,z in imgs.items():
        require(imgs[tuple(-i for i in p)]==neg(z))
        for dv in deltas:
            q=tuple(x+y for x,y in zip(p,dv))
            if q not in imgs:continue
            if not any(abs(x)==bound and x==y for x,y,bound in zip(p,q,axes)): continue
            require(adj(z,neg(imgs[q])))
            cnt+=1
    print('Cone (a,M,R)',(a,M,R),'fine vertices, images, incidence tests incl self:',len(points),len(set(imgs.values())),cnt)
    if a==1:
        # Independent check of the large-set cut and pole conventions, all unordered edges
        V=sorted(set(imgs.values()))
        edges=[(x,y) for x,y in combinations(V,2) if adj(x,y)]
        rem=[(x,y) for x,y in edges if x[0] and y[0]]
        require(all(x[0]*y[0]<0 for x,y in rem))
        print('Cone edges, equator-cut edges:',len(edges),len(edges)-len(rem))
        # The walk criterion on every selected small sample after deleting poles
        # verifies the same-polarity slab cut above an omitted height.
        rng=Random(271)
        for _ in range(300):
            S=set(rng.sample(V,rng.randrange(R)))
            j=next(z for z in range(1,R+1) if all(abs(x[0])!=z for x in S))
            for x,y in edges:
                if x in S and y in S:
                    require((abs(x[0])>j)==(abs(y[0])>j))
                    if abs(x[0])>j:require(x[0]*y[0]<0)
def budgets():
    for t in (2,3,4,5):
        for s in range(2,101):
            # f(n)=n^(1-1/t), N=s^t, exact comparison via t-th powers.
            N=s**t
            require(all((n**t)<=s**t*n**(t-1) for n in (1,2,N-1,N)))
            require(N**t==s**t*N**(t-1))
    for i in range(1,10):
        a=2**(2**i)
        before=Q(a-1,2**(2**(i-1)))
        N=2**(3*2**(i-1))
        require(before<Q(N,a) and Q(N,a)**3==N)
    print('Power endpoint checks: 396. Staircase exact one-third subsequence checks: 9.')
if __name__=='__main__':
    budgets()
    partition_test()
    lifts()
    for instance in ((1,4,3),(1,5,4),(2,4,2)):
        cone(*instance)

