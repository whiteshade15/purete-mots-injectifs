#!/usr/bin/env python3
"""Search for a sigma-avoiding permutation pi of length m and a value j such that
every insertion of j into pi contains sigma (non-extendable avoider).
Usage: python3 pur.py SIGMA m      e.g.  python3 pur.py 325614 14
Prints 'SAT pi j' (after an independent brute-force check) or 'UNSAT'."""
import sys, itertools
from pysat.solvers import Cadical153

def contains(w, sig):
    k = len(sig)
    inv = sorted(range(k), key=lambda i: sig[i])
    for S in itertools.combinations(range(len(w)), k):
        if all(w[S[inv[t]]] < w[S[inv[t+1]]] for t in range(k-1)):
            return True
    return False

def insertions(pi, j):
    q = [x + (x >= j) for x in pi]
    return [q[:g] + [j] + q[g:] for g in range(len(pi)+1)]

def nonextendable(pi, j, sig):
    return (not contains(pi, sig)) and all(contains(w, sig) for w in insertions(pi, j))

def search(sig, m):
    k = len(sig); N = m          # elements 0..m-1 = positions of pi, N = new letter
    inv = sorted(range(k), key=lambda i: sig[i])
    var = {}; cnt = 0
    for a in range(m+1):
        for b in range(a+1, m+1):
            cnt += 1; var[a, b] = cnt
    def lt(a, b): return var[a, b] if a < b else -var[b, a]
    s = Cadical153()
    for a, b, c in itertools.permutations(range(m+1), 3):
        if a < c: s.add_clause([-lt(a, b), -lt(b, c), lt(a, c)])
    for S in itertools.combinations(range(m), k):
        s.add_clause([-lt(S[inv[t]], S[inv[t+1]]) for t in range(k-1)])
    for g in range(m+1):
        ys = []
        for S in itertools.combinations(range(m), k-1):
            r = sum(1 for x in S if x < g)
            T = list(S[:r]) + [N] + list(S[r:])
            cnt += 1; ys.append(cnt)
            for t in range(k-1):
                s.add_clause([-cnt, lt(T[inv[t]], T[inv[t+1]])])
        s.add_clause(ys)
    if not s.solve(): return None
    mod = set(x for x in s.get_model() if x > 0)
    rank = [sum(1 for b in range(m+1) if b != a and (lt(b, a) in mod if lt(b, a) > 0 else -lt(b, a) not in mod)) for a in range(m+1)]
    j = rank[N] + 1
    pi = [rank[a] + 1 - (rank[a] > rank[N]) for a in range(m)]
    assert sorted(pi) == list(range(1, m+1)) and nonextendable(pi, j, sig)
    return pi, j

if __name__ == "__main__":
    sig = [int(c) for c in sys.argv[1]]; m = int(sys.argv[2])
    r = search(sig, m)
    print("UNSAT" if r is None else "SAT pi=%s j=%d" % (" ".join(map(str, r[0])), r[1]), flush=True)
