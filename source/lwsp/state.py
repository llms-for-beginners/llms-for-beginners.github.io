import sys,json;sys.path.insert(0,'repo/weights');import run,numpy as np
net=run.load('maze')
def go(rows):
    n=len(rows); io=net['cfg']['io']; toks=run.prompt('maze',io,'\n'.join(rows)); T=np.array(toks)
    h=sum(net['emb'][f][T[:,f]] for f in range(3)); H=[h.copy()]; L=net['layers'][0]
    for t in range(2*n*n):
        h2=run.layer(L,h,None); H.append(h2.copy())
        if np.array_equal(np.round(h2),np.round(h)): break
        h=h2
    out=(H[-1]@net['W_out']+net['b_out']).argmax(-1); cs=io['charset']
    return H,[''.join(cs[i] for i in out[r*n:(r+1)*n]) for r in range(n)]
small=["#  #  G","  # #  "," #     ","   # # ","# #  # ","     # ","S# #   "]
H,o=go(small); print('\n'.join(o)); print(len(H)-1)
G=small.index("#  #  G")*7+6
for t in (0,1,2,5): print(t,np.round(H[t][[6,5,13,12]],2).tolist())
import random
def pack(H,n): return dict(n=n,mod=[[int(np.argmax(r[7:10])) if r[7:10].max()>.5 else -1 for r in h] for h in H],ptr=[[int(np.argmax(r[10:14])) if r[10:14].max()>.5 else -1 for r in h] for h in H],on=[[int(r[14]>.5) for r in h] for h in H])
def times(H):
    v=np.full(len(H[0]),-1);p=v.copy()
    for t,h in enumerate(H):
        a=h[:,7:10].max(1)>.5; v[(v<0)&a]=t; b=h[:,14]>.5; p[(p<0)&b]=t
    return v.tolist(),p.tolist()
small=["  #   G"," ##  # ","    # #"," #     "," ## #  ","    #  ","S#    #"]
H,o=go(small); print('\n'.join(o),len(H)-1); J={'small':dict(rows=small,out=o,**pack(H,7))}
R=random.Random; best=None
for s in range(40):
    r=R(s); random.Random=lambda *a:r
    g=run.random_input('maze',30); rows=[l.ljust(30) for l in g.split('\n')]
    # length by quick search
    S=[(i,j) for i in range(30) for j in range(30) if rows[i][j]=='S'][0]; d={S:0};q=[S]
    for c in q:
        for a,b in((1,0),(-1,0),(0,1),(0,-1)):
            m=(c[0]+a,c[1]+b)
            if 0<=m[0]<30 and 0<=m[1]<30 and rows[m[0]][m[1]]!='#' and m not in d: d[m]=d[c]+1;q.append(m)
    G=[c for c in d if rows[c[0]][c[1]]=='G']
    if G and (best is None or d[G[0]]>best[0]): best=(d[G[0]],s,rows)
print(best[0],best[1]); H,o=go(best[2]); v,p=times(H); J['big']=dict(rows=best[2],out=o,visit=v,path=p,loops=len(H)-1); print('\n'.join(o),len(H)-1)
# the paper's 6-weight edit: the wave ignores walls
W=net['layers'][0]['W1']; m=(W.rows==4); print('wall inputs in the block:',m.sum(),W.vals[m]); keep=W.vals.copy(); W.vals=np.where(m,0,W.vals); H,o=go(small); print('\n'.join(o)); J['edit']=dict(out=o,path=times(H)[1],visit=times(H)[0]); W.vals=keep
json.dump(J,open('states.json','w'))
