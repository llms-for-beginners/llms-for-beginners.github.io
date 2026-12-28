"work out when each device does what, for the three pipeline orders in Figures 3 and 4 (4 devices, 8 pieces; a step back takes twice as long)"
def run(order,p,v,tf=1.,tb=2.):
    # order[d]: list of ('F'|'B', piece, chunk); stage = chunk*p+d
    tf/=v; tb/=v; S=p*v; done={}; idx=[0]*p; free=[0.]*p; out=[[] for _ in range(p)]
    while any(i<len(order[d]) for d,i in enumerate(idx)):
        best=None
        for d in range(p):
            if idx[d]>=len(order[d]): continue
            k,m,c=order[d][idx[d]]; s=c*p+d
            need=[] if k=='F' and s==0 else [('F',m,s-1)] if k=='F' else [('F',m,s)] if s==S-1 else [('B',m,s+1)]
            if all(n in done for n in need):
                t=max([free[d]]+[done[n] for n in need])
                if best is None or t<best[0]: best=(t,d,k,m,c,s)
        t,d,k,m,c,s=best; e=t+(tf if k=='F' else tb); done[(k,m,s)]=e; free[d]=e; idx[d]+=1; out[d].append((k,m,c,t,e))
    return out,max(free)
p,m=4,8
gpipe=[[('F',i,0) for i in range(m)]+[('B',i,0) for i in range(m)] for d in range(p)]
def alt(F,B,w):
    o=F[:w]; f=F[w:]; b=list(B)
    while f or b:
        if b: 
            if f: o.append(f.pop(0))
            o.append(b.pop(0))
        else: o+=f; f=[]
    return o
one=[alt([('F',i,0) for i in range(m)],[('B',i,0) for i in range(m)],p-d-1) for d in range(p)]
F=[('F',g*p+i,c) for g in range(m//p) for c in range(2) for i in range(p)]; B=[('B',g*p+i,c) for g in range(m//p) for c in(1,0) for i in range(p)]
inter=[alt(F,B,(p-d-1)*2+p) for d in range(p)]
G=run(gpipe,p,1); O=run(one,p,1); I=run(inter,p,2)
if __name__=='__main__':
    for n,(o,t) in (('gpipe',G),('1f1b',O),('interleaved',I)):
        busy=sum(e-s for *_,s,e in o[0]); print(n,'total',t,'busy',busy,'bubble',t-busy)
        live=max(max(sum(1 for q in L if q[0]=='F' and q[4]<=x)-sum(1 for q in L if q[0]=='B' and q[4]<=x) for x in [q[4] for q in L]) for L in o); print('  most half-finished on a card',live)
