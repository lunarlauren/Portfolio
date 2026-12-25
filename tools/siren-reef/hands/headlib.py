import numpy as np
V=[];G={};g=None
for l in open('base.obj'):
    p=l.split()
    if not p: continue
    if p[0]=='v': V.append([float(x) for x in p[1:4]])
    elif p[0]=='g': g=p[1]
    elif p[0]=='f': G.setdefault(g,[]).append([int(q.split('/')[0])-1 for q in p[1:]])
V=np.array(V)
def tgt(n):
    d=np.zeros_like(V)
    for l in open(n+'.target'):
        if l[0]=='#' or not l.strip(): continue
        a=l.split(); d[int(a[0])]=[float(x) for x in a[1:4]]
    return d
def vid(f): return sorted({i for q in f for i in q})
