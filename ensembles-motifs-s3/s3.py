#!/usr/bin/env python3
"""Question 12.4 (EHH) for sets of patterns of length 3: for each nonempty Sigma in S_3, enumerate all
Sigma-avoiding permutations of length m <= M and all j, and look for a non-extendable pair (pi, j).
Usage: python3 s3.py M"""
import sys, itertools
S3 = [(1,2,3),(1,3,2),(2,1,3),(2,3,1),(3,1,2),(3,2,1)]
def has(w, p):
    n = len(w)
    for a in range(n):
        for b in range(a+1, n):
            for c in range(b+1, n):
                x, y, z = w[a], w[b], w[c]
                if (x < y) == (p[0] < p[1]) and (y < z) == (p[1] < p[2]) and (x < z) == (p[0] < p[2]): return True
    return False
def avoids(w, Sig): return not any(has(w, p) for p in Sig)
def ins(pi, j):
    q = [x + (x >= j) for x in pi]
    return [tuple(q[:g] + [j] + q[g:]) for g in range(len(pi)+1)]
def sym(Sig):
    R = lambda p: p[::-1]; C = lambda p: tuple(4-x for x in p)
    return min(tuple(sorted(f(p) for p in Sig)) for f in (lambda p: p, R, C, lambda p: R(C(p))))
if __name__ == "__main__":
    M = int(sys.argv[1]); name = lambda Sig: "{" + ",".join("".join(map(str, p)) for p in Sig) + "}"
    done = set()
    for r in range(1, 7):
        for Sig in itertools.combinations(S3, r):
            if sym(Sig) != tuple(sorted(Sig)): continue
            level = [()]; counts = []; wit = None
            for m in range(0, M+1):
                counts.append(len(level)); nxt = set()
                for pi in level:
                    for j in range(1, m+2):
                        ext = [w for w in ins(list(pi), j) if avoids(w, Sig)]
                        if not ext and wit is None: wit = (pi, j)
                        nxt.update(ext)
                # all avoiders of length m+1 arise by insertion from avoiders of length m (delete any letter)
                level = sorted(nxt)
            print(name(Sig), "avoiders by length:", counts, "| first non-extendable:", wit, flush=True)
