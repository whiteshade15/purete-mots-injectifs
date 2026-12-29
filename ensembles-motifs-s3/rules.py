#!/usr/bin/env python3
"""Check the explicit insertion rules used in the proofs, on all Sigma-avoiding permutations of length <= M.
Usage: python3 rules.py M      (expected last line: ALL OK)"""
import sys, itertools
from s3 import avoids
def relabel(pi, j): return [x + (x >= j) for x in pi]
def R1(q, j):   # {123,132}
    for i, a in enumerate(q):
        if a < j and any(b > a for b in q[i+1:]): return i
    return len(q)
def R2(q, j):   # {132,231} and {123,132,231}
    for i, a in enumerate(q):
        if a < j: return i
    return q.index(min(q)) + 1 if q else 0
def R3(q, j):   # {132,312}
    if not q: return 0
    side = q[0] < j
    for i, a in enumerate(q):
        if (a < j) != side: return i
    return len(q)
def R5(q, j):   # {132,213,231}
    if not q: return 0
    m = q.index(min(q))
    if all(a > j for a in q[:m]):          # j below all letters before the minimum: into the increasing tail
        for i in range(m, len(q)):
            if q[i] > j: return i
        return len(q)
    return R2(q, j)
def R6(q, j):   # {132,213,231,312}: pi is increasing or decreasing; keep it so
    inc = all(q[i] < q[i+1] for i in range(len(q)-1))
    for i, a in enumerate(q):
        if (a > j) == inc: return i
    return len(q)
CASES = [(((1,2,3),(1,3,2)), R1), (((1,3,2),(2,3,1)), R2), (((1,2,3),(1,3,2),(2,3,1)), R2),
         (((1,3,2),(3,1,2)), R3), (((1,3,2),(2,1,3),(2,3,1)), R5), (((1,3,2),(2,1,3),(2,3,1),(3,1,2)), R6)]
M = int(sys.argv[1]); ok = True
for Sig, rule in CASES:
    level = [()]; tested = 0; bad = None
    for m in range(0, M+1):
        nxt = set()
        for pi in level:
            for j in range(1, m+2):
                q = relabel(list(pi), j); g = rule(q, j); w = tuple(q[:g] + [j] + q[g:]); tested += 1
                if not avoids(w, Sig) and bad is None: bad = (pi, j)
                for g2 in range(m+1):
                    w2 = tuple(q[:g2] + [j] + q[g2:])
                    if avoids(w2, Sig): nxt.add(w2)
        level = sorted(nxt)
    ok &= bad is None
    print("{" + ",".join("".join(map(str, p)) for p in Sig) + "}", rule.__name__, "pairs tested:", tested, "first failure:", bad, flush=True)
print("ALL OK" if ok else "SOME FAIL")
