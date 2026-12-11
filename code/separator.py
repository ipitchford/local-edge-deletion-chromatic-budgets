"""Exhaust the local ball exchange and redundancy steps in Lemma B.1 and Proposition 7.1 of the manuscript.
Use radius 1 with the sharper diameter 2 appropriate to that ball.
The ambient graph can contain points outside the active subset.
"""
from itertools import combinations,product
def check(value):
    if not value: raise AssertionError
def pieces(Y,near):
    unseen=set(Y)
    while unseen:
        seen=set([unseen.pop()])
        todo=list(seen)
        while todo:
            v=todo.pop()
            new=near[v]&unseen
            todo.extend(new); seen.update(new); unseen-=new
        yield seen
def balls(X,N):
    return set().union(*(N[v] for v in X))
def run(n=5):
    pairs=list(combinations(range(n),2)); V=set(range(n))
    masks=[{i for i in V if m>>i&1} for m in range(2**n)]
    count=lift=0
    for m in range(2**len(pairs)):
        N=[{i} for i in V]
        for k,(u,v) in enumerate(pairs):
            if m>>k&1: N[u].add(v);N[v].add(u)
        N2=[balls(A,N) for A in N]
        N3=[balls(A,N) for A in N2]
        # Component diameter at most two as measured in full graph
        good=[Y for Y in masks if all(C<=N2[v] for C in pieces(Y,N) for v in C)]
        for X in masks:
            a=max(len(Y) for Y in good if Y<=X)
            for Y in good:
                if len(Y)!=a or not Y<=X:continue
                for v in V:
                    check(len((X-Y)&N[v])<=len(Y&(N2[v]-N[v])))
                    count+=1
        for cols in product(range(2),repeat=n):
            sets=[{v for v in V if cols[v]==i} for i in range(2)]
            ext=[balls(A,N) for A in sets]
            single=V-(ext[0]&ext[1])
            for C in pieces(single,N):check(len({cols[x] for x in C})==1)
            for i in range(2):
                source=list(pieces(sets[i],N3))
                for C in pieces(ext[i],N):
                    check(any(C<=balls(S,N) for S in source))
            lift+=1
    print('Labelled ambient graphs on 5 vertices:',2**len(pairs))
    print('Exchange tests (all active subsets, optima and centres):',count)
    print('Two-colour enlargement tests:',lift)
if __name__=='__main__': run()
