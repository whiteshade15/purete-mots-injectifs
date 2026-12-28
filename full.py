#!/usr/bin/env python3
"""Full search (all gaps), value-indexed encoding: is there a sigma-avoiding pi in S_m and a new letter of
value between t and t+1 such that every insertion contains sigma?  Second, independent encoding of pur.py.
Usage: python3 full.py SIGMA m [t0 t1]"""
import sys, itertools, time
from pysat.solvers import Cadical153
from pur import nonextendable

def search(sig, m, t):
    k = len(sig); var = {}; cnt = 0
    for a in range(1, m+1):
        for b in range(a+1, m+1):
            cnt += 1; var[a, b] = cnt
    def bf(a, b): return var[a, b] if a < b else -var[b, a]
    s = Cadical153()
    for a, b, c in itertools.permutations(range(1, m+1), 3):
        if a < c: s.add_clause([-bf(a, b), -bf(b, c), bf(a, c)])
    for V in itertools.combinations(range(1, m+1), k):
        s.add_clause([-bf(V[sig[i]-1], V[sig[i+1]-1]) for i in range(k-1)])
    subs = list(itertools.combinations(range(1, m+1), k-1))
    for x in range(0, m+1):            # N immediately after letter x (x = 0: at the very beginning)
        ys = []
        for S in subs:
            r = sum(1 for v in S if v <= t)
            V = list(S[:r]) + [0] + list(S[r:])      # 0 stands for N
            lits = []; ok = True
            for i in range(k-1):
                a, b = V[sig[i]-1], V[sig[i+1]-1]
                if a == 0:                       # N before b ?
                    if x == 0: continue          # true
                    if b == x: ok = False; break
                    lits.append(bf(x, b))
                elif b == 0:                     # a before N ?
                    if x == 0: ok = False; break
                    if a == x: continue
                    lits.append(bf(a, x))
                else: lits.append(bf(a, b))
            if not ok: continue
            cnt += 1; ys.append(cnt)
            for l in lits: s.add_clause([-cnt, l])
        s.add_clause(ys)
    if not s.solve(): return None
    mod = set(l for l in s.get_model() if l > 0)
    pos = {a: sum(1 for b in range(1, m+1) if b != a and ((bf(b, a) in mod) if bf(b, a) > 0 else (-bf(b, a) not in mod))) for a in range(1, m+1)}
    pi = sorted(range(1, m+1), key=lambda a: pos[a])
    assert nonextendable(pi, t+1, sig)
    return pi

if __name__ == "__main__":
    sig = [int(c) for c in sys.argv[1]]; m = int(sys.argv[2])
    t0, t1 = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (0, m)
    for t in range(t0, t1+1):
        T = time.time(); r = search(sig, m, t)
        print(sys.argv[1], m, "j=%d" % (t+1), "UNSAT" if r is None else "SAT pi=" + " ".join(map(str, r)), "%.0fs" % (time.time()-T), flush=True)
