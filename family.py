#!/usr/bin/env python3
"""Check of the inflation theorem on examples.
sigma(q,r) = (q+1) q ... 2 | (q+3) ... (q+r+2) | 1 | (q+2)   (q,r >= 2; sigma(2,2) = 325614).
Witness: Elizalde's pi (14 letters, j = 10) with every letter replaced by an increasing block of r-1
letters, then every letter replaced by a decreasing block of q-1 letters; new letter between blocks.
Usage: python3 family.py QMAX RMAX"""
import sys
sys.setrecursionlimit(10000)
PI = [5,2,9,7,4,1,10,3,11,6,13,14,8,12]; J = 10

def contains(w, sig):
    """backtracking: assign sigma's entries in increasing VALUE order to positions of w"""
    k = len(sig); n = len(w)
    order = sorted(range(k), key=lambda i: sig[i])      # pattern positions by increasing value
    byval = sorted(range(n), key=lambda p: w[p])        # word positions by increasing value
    rk = {p: i for i, p in enumerate(byval)}
    chosen = [None]*k                                   # word position chosen for each pattern position
    def rec(t, start):
        if t == k: return True
        i = order[t]
        lo = max([chosen[a] for a in range(i) if chosen[a] is not None], default=-1)
        hi = min([chosen[a] for a in range(i+1, k) if chosen[a] is not None], default=n)
        # need room for unassigned pattern positions between assigned neighbours: cheap pruning only
        for idx in range(start, n - (k - t) + 1):
            p = byval[idx]
            if lo < p < hi:
                chosen[i] = p
                if rec(t+1, idx+1): return True
                chosen[i] = None
        return False
    return rec(0, 0)

def inflate(pi, j, s, inc):
    """each letter v -> block of s letters (increasing if inc); j stays between blocks"""
    out = []
    for v in pi:
        blk = [(v-1)*s + i for i in range(1, s+1)]
        out += blk if inc else blk[::-1]
    return out, (j-1)*s + 1

def sigma(q, r):
    return list(range(q+1, 1, -1)) + list(range(q+3, q+r+3)) + [1, q+2]

def nonextendable(pi, j, sig):
    if contains(pi, sig): return False
    w = [x + (x >= j) for x in pi]
    return all(contains(w[:g] + [j] + w[g:], sig) for g in range(len(pi)+1))

if __name__ == "__main__":
    ok = True
    for q in range(2, int(sys.argv[1])+1):
        for r in range(2, int(sys.argv[2])+1):
            pi, j = inflate(PI, J, r-1, True); pi, j = inflate(pi, j, q-1, False)
            res = nonextendable(pi, j, sigma(q, r)); ok &= res
            print("q=%d r=%d sigma=%s  letters=%d  j=%d  non-extendable: %s" % (q, r, "".join(map(str, sigma(q, r))) if q+r+2 < 10 else sigma(q, r), len(pi), j, res), flush=True)
    print("ALL OK" if ok else "SOME FAIL")
