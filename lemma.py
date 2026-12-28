#!/usr/bin/env python3
"""Classes of patterns (up to reversal and complement) not covered by EHH Cor 6.4 / Prop 6.5,
and those covered by the gluing lemma: for every consecutive descent D and consecutive ascent U
there is a cut c such that sigma = alpha (+) beta or alpha (-) beta at c with D and U on different sides."""
import itertools, sys
def ehh(s):
    k=len(s)
    if s[0] in (1,k) or s[-1] in (1,k): return True
    asc=any(s[i+1]==s[i]+1 for i in range(k-1)); des=any(s[i+1]==s[i]-1 for i in range(k-1))
    return not (asc and des)
def cuts(s):
    k=len(s); out=[]
    for c in range(1,k):
        if max(s[:c])==c or min(s[:c])==k-c+1: out.append(c)   # sum cut or skew cut
    return out
def glue(s):
    k=len(s); cs=cuts(s)
    U=[i for i in range(k-1) if s[i+1]==s[i]+1]; D=[i for i in range(k-1) if s[i+1]==s[i]-1]
    for u in U:
        for d in D:
            lo,hi=min(u,d),max(u,d)
            if not any(lo+2<=c<=hi for c in cs): return False
    return True
def classes(k):
    seen=set(); out=[]
    for s in itertools.permutations(range(1,k+1)):
        if s in seen: continue
        orb={s,s[::-1],tuple(k+1-x for x in s),tuple(k+1-x for x in s[::-1])}; seen|=orb; out.append(min(orb))
    return out
if __name__=="__main__":
    for k in range(5,int(sys.argv[1])+1):
        cl=[s for s in classes(k) if not ehh(s)]
        g=[s for s in cl if glue(s)]
        print(k,"classes not covered by EHH:",len(cl),"covered by gluing lemma:",len(g),"left:",len(cl)-len(g))
        if k<=6:
            print("  glued:"," ".join("".join(map(str,s)) for s in g))
            print("  left: "," ".join("".join(map(str,s)) for s in cl if s not in g))
