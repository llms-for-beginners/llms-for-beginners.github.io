import sys,json,os,subprocess
sys.path[:0]=[os.getcwd(),os.path.dirname(os.path.abspath(__file__))]
import kit,scenes; from kit import *; from script import S
GAP=.45; LEAD=.7; TAIL=.7; D=json.load(open('dur.json')) if os.path.exists('dur.json') else {}
def times(sid,L):
    t=LEAD; b=[]
    for i,(c,s) in enumerate(L): b.append(t); t+=D.get(f'{sid}_{i}',len(c)/15)+GAP
    return b,round((t-GAP+TAIL)*30)/30
def wrap(s,sz,mx):
    if tw(s,sz)<=mx: return [s]
    w=s.split(); best=min(range(1,len(w)),key=lambda k:abs(tw(' '.join(w[:k]),sz)-tw(' '.join(w[k:]),sz))); return [' '.join(w[:best]),' '.join(w[best:])]
def draw(sid,L,b,dur,t):
    G.T=t; G.alpha=1
    if not G.probe: ctx.set_source_rgb(*rgb(BG)); ctx.paint()
    kit.frame(sid,scenes.CH,scenes.META,scenes.FIG)
    with al(ez(0,.35)*(1-ez(dur-.3,.3))): getattr(scenes,sid)(b)
    k=max([i for i in range(len(L)) if t>=b[i]-.1],default=None); G.log.append(k)
    if k is not None:
        ls=wrap(L[k][0],31,1560); y=1022 if len(ls)==1 else 1000
        for i,l in enumerate(ls): text(960,y+i*42,l,31,INK,an='c')
if __name__=='__main__':
    os.makedirs('seg',exist_ok=True); os.makedirs('still',exist_ok=True)
    mode=sys.argv[1]; ids=sys.argv[2].split(',') if len(sys.argv)>2 else ['all']
    if mode=='all':   # every scene, split evenly over the cores
        n=os.cpu_count() or 2; load=[0]*n; g=[[] for _ in range(n)]
        for d,s in sorted([(times(s,L)[1],s) for s,L in S],reverse=True): i=load.index(min(load)); load[i]+=d; g[i].append(s)
        ps=[subprocess.Popen([sys.executable,__file__,'go',','.join(x)]) for x in g if x]; sys.exit(max(p.wait() for p in ps))
    for sid,L in S:
        if ids!=['all'] and sid not in ids: continue
        b,dur=times(sid,L)
        if mode=='still':
            if len(sys.argv)>3 and sys.argv[3]=='beats': ts=[t-.35 for t in b[1:]]+[dur-.4]
            else: ts=[float(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else [dur-.5]
            for t in ts: draw(sid,L,b,dur,t); surf.write_to_png(f'still/{sid}_{t:.1f}.png')
            continue
        n=round(dur*30); tmp=f'seg/{sid}.tmp.mp4'
        p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr0','-s','1920x1080','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','18','-preset','veryfast','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-video_track_timescale','15360',tmp],stdin=subprocess.PIPE)
        last=None; buf=None; drawn=0
        for f in range(n):
            G.log=[]; G.probe=True; draw(sid,L,b,dur,f/30); key=tuple(G.log); G.probe=False
            if key!=last: draw(sid,L,b,dur,f/30); surf.flush(); buf=bytes(surf.get_data()); last=key; drawn+=1
            p.stdin.write(buf)
        p.stdin.close(); assert p.wait()==0; os.replace(tmp,f'seg/{sid}.mp4'); print(sid,n,drawn,flush=True)
