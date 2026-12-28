#!/usr/bin/env python3
"""Neighbour-insertion strategy check.
A 'bad configuration' for sigma is a sigma-avoiding permutation pi of [m] and a gap value t (new letter j
has value strictly between t and t+1, i.e. j = t+1 after relabelling) such that inserting j immediately to
the left or right of each of its value-neighbours (letters t and t+1 of pi, when they exist) creates sigma.
Elements are VALUES 1..m; SAT variables are position comparisons before(u,v).
Usage: python3 strat.py SIGMA m [t]   (all t in 0..m if omitted)"""
import sys, itertools
from pysat.solvers import Cadical153

def contains(w, sig):
    k = len(sig); inv = sorted(range(k), key=lambda i: sig[i])
    return any(all(w[S[inv[i]]] < w[S[inv[i+1]]] for i in range(k-1)) for S in itertools.combinations(range(len(w)), k))

def bad(pi, t, sig):
    """independent check of a bad configuration (pi list of values 1..m, new letter between t and t+1)"""
    if contains(pi, sig): return False
    j = t + 1; q = [x + (x >= j) for x in pi]
    for x in (t, t + 2):                 # neighbours after relabelling: t and t+2
        if x < 1 or x > len(pi) + 1: continue
        p = q.index(x)
        for g in (p, p + 1):
            if not contains(q[:g] + [j] + q[g:], sig): return False
    return True

def search(sig, m, t):
    k = len(sig)
    var = {}; cnt = 0
    for a in range(1, m+1):
        for b in range(a+1, m+1):
            cnt += 1; var[a, b] = cnt
    def bf(a, b): return var[a, b] if a < b else -var[b, a]      # a is before b
    s = Cadical153()
    for a, b, c in itertools.permutations(range(1, m+1), 3):
        if a < c: s.add_clause([-bf(a, b), -bf(b, c), bf(a, c)])
    # avoidance: values v1<...<vk must not be placed so that the one playing sigma_1 comes first, etc.
    for V in itertools.combinations(range(1, m+1), k):
        s.add_clause([-bf(V[sig[i]-1], V[sig[i+1]-1]) for i in range(k-1)])
    # candidate insertions: new letter N (value between t and t+1) immediately left/right of anchor x
    for x in (t, t+1):
        if x < 1 or x > m: continue
        for side in (0, 1):                # 0: N immediately left of x, 1: immediately right
            def bfN(a, b):                 # before() among old letters and 'N'
                if a == 'N':
                    return None if b == x else bf(x, b)     # N vs x handled as constants
                if b == 'N':
                    return None if a == x else bf(a, x)
                return bf(a, b)
            ys = []
            for S in itertools.combinations(range(1, m+1), k-1):
                r = sum(1 for v in S if v <= t)
                V = list(S[:r]) + ['N'] + list(S[r:])
                lits = []; ok = True
                for i in range(k-1):
                    a, b = V[sig[i]-1], V[sig[i+1]-1]
                    if a == 'N' and b == x: ok &= (side == 0)
                    elif a == x and b == 'N': ok &= (side == 1)
                    else: lits.append(bfN(a, b))
                if not ok: continue
                cnt += 1; ys.append(cnt)
                for l in lits: s.add_clause([-cnt, l])
            s.add_clause(ys)
    if not s.solve(): return None
    mod = set(l for l in s.get_model() if l > 0)
    pos = {a: sum(1 for b in range(1, m+1) if b != a and ((bf(b, a) in mod) if bf(b, a) > 0 else (-bf(b, a) not in mod))) for a in range(1, m+1)}
    pi = sorted(range(1, m+1), key=lambda a: pos[a])
    assert bad(pi, t, sig)
    return pi

if __name__ == "__main__":
    sig = [int(c) for c in sys.argv[1]]; m = int(sys.argv[2])
    ts = [int(sys.argv[3])] if len(sys.argv) > 3 else range(m+1)
    for t in ts:
        r = search(sig, m, t)
        print(sys.argv[1], m, t, "UNSAT" if r is None else "SAT pi=" + " ".join(map(str, r)), flush=True)
