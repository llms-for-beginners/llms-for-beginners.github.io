"""Viewer attention score: does each picture stay long enough for how much is new on it?
python3 attention_score.py [limit]   in the project folder. It also runs at the end of `check`, when the voice is recorded and the times are real.

A picture lasts from an empty or changed screen until it is cleared.
  needs   = seconds to hear the words (3.1 a second) + 0.4 for each new element + 0.4 for each new word on screen that the voice doesn't say (0.2 for a number)
  score   = seconds it stays / seconds it needs. People hear and read at the same time, so 100% is not necessary
  rest    = seconds from the last new element until the picture goes away
  at once = the most new elements within one second
Aim for 75% or more. Under 68% is too fast. In a video that a viewer called very easy to understand, most pictures had 63 to 88%.
The weights are estimates, not from a study: look at the picture yourself before you decide.
"""
import sys,os,re,json
sys.path[:0]=[os.getcwd(),os.path.dirname(os.path.abspath(__file__))]
import kit
REC=[]
def wrap(n):
    f=getattr(kit,n)
    def g(*a,**k):
        if kit.G.alpha>.5: REC.append((n,a,k))
    setattr(kit,n,g)
for n in('text','box','line','dot'): wrap(n)
import render,scenes; from script import S
STEP=.2; w=lambda s:re.findall(r"[a-z0-9.%]+",s.lower().replace('×',' times '))
stem=lambda x:x[:5]
def items(sid,L,b,t):
    REC.clear(); kit.G.T=t; kit.G.alpha=1; kit.G.probe=False; kit.G.log=[]; kit.CUR=(sid,L,b,render.D); getattr(scenes,sid)(b)
    out=set()
    for n,a,k in REC:
        if n=='text':
            y,s=a[1],str(a[2]); sz=a[3] if len(a)>3 else k.get('sz',30); mono=(a[6] if len(a)>6 else k.get('m',False))
            if sz>=24 or mono: out.add((s,round(a[0]/40),round(y/40),mono))
    return out
def main():
    rows=[]; known=set()
    for sid,L in S:
        if scenes.META[sid][0]<0: continue
        b,d=render.times(sid,L); T=[i*STEP for i in range(int((d-.35)/STEP)+1)]; I=[items(sid,L,b,t) for t in T]
        cuts=[0]+[i for i in range(1,len(T)) if len(I[i-1])>=3 and len(I[i-1]&I[i])<.4*len(I[i-1])]
        c=[cuts[0]]
        for i in cuts[1:]:
            if T[i]-T[c[-1]]>1.5: c.append(i)
        c.append(len(T))
        for a,z in zip(c,c[1:]):
            t0,t1=T[a],T[z-1]; seen={}
            for i in range(a,z):
                cnt={}
                for s,x,y,m in sorted(I[i]): cnt[s]=cnt.get(s,0)+1; seen.setdefault((s,cnt[s]),(T[i],m))
            said=[]
            for i,(cap,_) in enumerate(L):
                dd=render.D.get(f'{sid}_{i}',len(cap)/16.5); W=cap.split(); said+=[x for k,x in enumerate(W) if t0-.1<=b[i]+dd*k/len(W)<t1+.35]
            sp={stem(x) for x in w(' '.join(said))}; new=[s for s in seen if s not in known]; extra=[x for s in new if not seen[s][1] for x in w(s[0]) if stem(x) not in sp and not re.fullmatch(r'[\d.%]+',x)]; nums=len({x for s in new if not seen[s][1] for x in w(s[0]) if re.fullmatch(r'[\d.%]+',x)})
            last=max([v[0] for s,v in seen.items() if s in new] or [t0]); D=t1-t0+.35; need=len(said)/3.1+.4*len(new)+.4*len(extra)+.2*nums; known|=set(seen)
            on=sorted(v[0] for q,v in seen.items() if q in new); burst=max([sum(1 for y in on if x<=y<x+1) for x in on] or [0]); rows.append((sid,t0,D,len(said),len(new),len(extra),need,D/max(need,.1),t1+.35-last,burst))
    return rows
if __name__=='__main__':
    lim=float(sys.argv[1]) if len(sys.argv)>1 else 68
    print('scene   from  stays  spoken  new elements  unsaid words  needs  score  rest  at once')
    n=0
    for r in main(): n+=r[7]*100<lim or r[9]>7; print(f'{r[0]:6}{r[1]:6.1f}{r[2]:7.1f}{r[3]:8}{r[4]:14}{r[5]:14}{r[6]:7.1f}{r[7]*100:6.0f}%{r[8]:6.1f}{r[9]:9}  '+('TOO FAST ' if r[7]*100<lim else '')+('NO REST' if r[8]<1.5 and r[4]>2 else '')+(' MANY AT ONCE' if r[9]>7 else ''))
    print(f'viewer attention score: {n} picture(s) to slow down' if n else 'viewer attention score: every picture has enough time')
