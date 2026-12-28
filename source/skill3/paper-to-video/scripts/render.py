import sys,json,os,subprocess
sys.path[:0]=[os.getcwd(),os.path.dirname(os.path.abspath(__file__))]
import kit,scenes; from kit import *; from script import S
import script; PAUSE=getattr(script,'PAUSE',{})   # extra seconds after a line, for a full picture
GAP=.45; LEAD=.7; TAIL=.7; D=json.load(open('dur.json')) if os.path.exists('dur.json') else {}
MAXGAP=getattr(script,'MAXGAP',3.0)   # never more seconds of silence than this between two spoken lines, also at a slide change
NEXT={s:S[k+1][0] for k,(s,_) in enumerate(S[:-1])}
def pause(sid,i,n):
    "the extra time after a line, shortened when the silence would get longer than MAXGAP. '@' in dur.json holds the silence recorded before and after the words"
    p=PAUSE.get(f'{sid}_{i}',0); a=D.get(f'@{sid}_{i}'); last=i==n-1; z=D.get(f'@{NEXT.get(sid)}_0' if last else f'@{sid}_{i+1}')
    return p if not a or not z else min(p,max(0,MAXGAP-a[1]-z[0]-(TAIL+LEAD if last else GAP)))
def times(sid,L):
    t=LEAD; b=[]
    for i,(c,s) in enumerate(L): b.append(t); t+=D.get(f'{sid}_{i}',len(c)/16.5)+GAP+pause(sid,i,len(L))
    kit.ENDS[sid]=round((t-GAP+TAIL)*30)/30; return b,kit.ENDS[sid]
def wrap(s,sz,mx):
    if tw(s,sz)<=mx: return [s]
    w=s.split(); best=min(range(1,len(w)),key=lambda k:abs(tw(' '.join(w[:k]),sz)-tw(' '.join(w[k:]),sz))); return [' '.join(w[:best]),' '.join(w[best:])]
def draw(sid,L,b,dur,t):
    G.T=t; G.alpha=1; kit.CUR=(sid,L,b,D)
    if not G.probe: ctx.set_source_rgb(*rgb(BG)); ctx.paint()
    kit.frame(sid,scenes.CH,scenes.META,scenes.FIG)
    first=sid==S[0][0]   # frame 1 is what apps use as the thumbnail, so the title is fully drawn from the start: no fade-in
    with al((1 if first else ez(0,.35))*(1-ez(dur-.3,.3))): getattr(scenes,sid)(b)
    k=max([i for i in range(len(L)) if t>=b[i]-.1],default=None); G.log.append(k)
    if k is not None:
        ls=wrap(L[k][0],31,1560); y=1022 if len(ls)==1 else 1000
        for i,l in enumerate(ls): text(960,y+i*42,l,31,INK,an='c')
if __name__=='__main__':
    os.makedirs('seg',exist_ok=True); os.makedirs('still',exist_ok=True)
    if sys.argv[1] in('all','go'):   # slide timing comes from the recorded voice; without it the sound drifts away from the picture
        miss=[f'{s}_{i}' for s,L in S for i in range(len(L)) if f'{s}_{i}' not in D]
        if miss: sys.exit(f'No recorded length for {len(miss)} lines ({miss[0]} first). Wait for tts.py to finish and write dur.json, then render.')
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
            elif len(sys.argv)>3 and sys.argv[3]=='strip': n=max(2,round((dur-.8)/1.4)); ts=[.55+(dur-1)*k/(n-1) for k in range(n)]
            else: ts=[float(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else [dur-.5]
            for t in ts: draw(sid,L,b,dur,t); surf.write_to_png(f'still/{sid}_{t:.1f}.png')
            continue
        n=round(dur*30); tmp=f'seg/{sid}.tmp.mp4'
        p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr0','-s','1920x1080','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','22','-preset','medium','-tune','animation','-g','300','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-video_track_timescale','15360',tmp],stdin=subprocess.PIPE)
        last=None; buf=None; drawn=0
        for f in range(n):
            G.log=[]; G.probe=True; draw(sid,L,b,dur,f/30); key=tuple(G.log); G.probe=False
            if key!=last: draw(sid,L,b,dur,f/30); surf.flush(); buf=bytes(surf.get_data()); last=key; drawn+=1
            p.stdin.write(buf)
        p.stdin.close(); assert p.wait()==0; os.replace(tmp,f'seg/{sid}.mp4'); print(sid,n,drawn,flush=True)
