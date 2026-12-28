"""Automatic review. python3 check.py [preview|full]. Prints FIX (must be repaired) and LOOK (judge it on the pictures). Exit code 1 while there is a FIX."""
import sys,os,re,json,math
sys.path[:0]=[os.getcwd(),os.path.dirname(os.path.abspath(__file__))]
import kit
MODE=(sys.argv[1:] or ['preview'])[0]; REC=[]
def wrap(name):
    f=getattr(kit,name)
    def g(*a,**k):
        if not kit.G.probe and kit.G.alpha>.35: REC.append((name,a,k))
        return f(*a,**k)
    setattr(kit,name,g)
kit.CUE_ERR=[]
for n in('text','box','line','dot'): wrap(n)
import render,scenes; from script import S
FIX=[];LOOK=[]
if MODE=='preview':
    pl=open('plan.md').read() if os.path.exists('plan.md') else ''
    if len(re.findall(r'(?m)^\s*(?:#+\s*)?[1-6][.)]',pl))<6: FIX.append('plan.md is missing or does not answer the six numbered questions of references/preview.md, section 1. Write it first: the script follows from it')
def fix(s): s in FIX or FIX.append(s)
def look(s): s in LOOK or LOOK.append(s)
# ---------- words
BAN={r"\b(we'll|we will|let's|let us) (look|explore|dive|see|walk|take)|this video|in this (video|paper|preview)":"announces instead of telling. Say the thing itself",
 r"didn't run|did not run|haven't tested":"no notes about tests we didn't run",
 r"\b(I|we) (checked|timed|measured|ran|tested|trained|tried) (this|it) (here|myself|ourselves|on)|\b(timed|trained|measured|tested|checked) here\b|\bmy (own )?(test|run|measurement)s?\b":"only the paper's own tests. Leave out tests, timings and runs of your own",
 r"\b(since then|later (papers?|models?|work)|what came of it|years later|today's models)\b":"nothing that came after the paper. Leave it out, unless the paper itself says it",
 r"\b(revolutionary|groundbreaking|game.?chang|cutting.edge|state.of.the.art|unprecedented|remarkabl|incredibl|seamless|leverag|delve|unlock|harness|robust|paradigm|novel|supercharg)":"hype or jargon, use a plain word",
 r"\b(the key|the secret|the real trick|the main thing)\b":"don't decide for the paper what matters most",
 r"thanks for watching|subscribe|stay tuned":"no sign-off phrases",
 r"—|;":"use a full stop: this is spoken"}
full=' '.join(c for _,L in S for c,_ in L)
import script; KEEP=getattr(script,'KEEP',set())
JARGON=r"\b(layers?|tokens?|attention|parameters?|residuals?|latent|weights|context window|polic(?:y|ies)|distill\w*|gradients?|inference|fine.?tun\w*|benchmarks?|architectures?|mixture|reinforcement|pipelines?|embeddings?|transformers?|modalit\w+|multimodal|sparse|sparsity|throughput|latency|scaling|activat\w+|routed?|router)\b" 
for sid,L in S:
    for i,(c,_) in enumerate(L):
        for p,w in BAN.items():
            m=re.search(p,c,re.I)
            if m: fix(f'{sid} line {i}: "{m[0]}": {w}')
        if MODE=='preview':
            for m in re.finditer(JARGON,c,re.I):
                if m[0].lower() not in KEEP: fix(f'{sid} line {i}: "{m[0]}" is a word from the field. Say what it does instead. (Only if there is no way around it: explain it in the same line, and add KEEP={{"{m[0].lower()}"}} to script.py)')
        for q in re.split(r'(?<=[.!?:]) ',c):
            if len(q.split())>20: fix(f'{sid} line {i}: a sentence of {len(q.split())} words. Split it (20 at most): "{q[:70]}…"')
        if len(render.wrap(c,31,1560))>1 and max(kit.tw(l,31) for l in render.wrap(c,31,1560))>1640: fix(f'{sid} line {i}: caption is longer than two rows. Split it into two lines of the scene')
# how slides follow each other: a clipped answer at the start, a jump back in the paper's sections, many numbers
pre=''; asked=0; sec=(); META=getattr(scenes,'META',{})
for sid,L in S:
    c=L[0][0]; ends=pre.rstrip('”" ').endswith('?'); asked+=ends
    if ends and re.match(r"(No|Not|Yes)\b|(It|They|You|That|There) (can|can't|does|doesn't|do|don't|did|didn't|is|isn't|are|aren't|was|wasn't|could|might|will|won't)([.,]| not\b)|(Because|Mostly|Hardly|Almost|Partly|Quite|Surprisingly)[,. ]",c): fix(f'{sid}: answers right away: "{c[:45]}…". Talk about the slide first, and let the answer come out of it')
    for i,(q,_) in enumerate(L):
        m=re.search(r"\b(?:only|just)(?: takes?)? (?:a few|one|two|three|four|five) (?:small |short )?(?:lines|steps)\b(?! of practice)|\bfew lines\b|hard to program|(?:code|program)[^.?!]* (?:is|it's) (?:very |quite )?(?:short|simple|easy)",q)
        if m: fix(f'{sid} line {i}: "{m[0]}" makes it sound easy. Keep the content, and show how the authors achieved it')
    ti=str((getattr(scenes,'META',{}).get(sid) or ('','',''))[2]); m=re.search(r"(?i)\b(?:few lines|in one line|in a few|easy to (?:use|build|program)|small step$)",ti)
    if m: fix(f'{sid}: the title "{ti}" makes it sound easy. Say what the slide shows')
    pre=L[-1][0]
    q=re.match(r'(?:Sections?|Sec\.?) ?([\d.]+)',str(META[sid][1])) if MODE=='full' and sid in META and len(META[sid])>1 else None
    if q:
        k=tuple(int(a) for a in q[1].split('.') if a)
        if k<sec and sec[:len(k)]!=k: fix(f"{sid}: jumps back from section {'.'.join(map(str,sec))} to {'.'.join(map(str,k))}. Follow the paper's order")
        sec=max(sec,k)
    z=re.findall(r'(?<![A-Za-z\d.-])\d[\d,.]*',' '.join(a for a,_ in L))
    if MODE=='full' and len(z)>4: look(f"{sid}: {len(z)} numbers are spoken ({', '.join(z)}). Can words say it?")
if MODE=='full' and asked>len(S)*.2: fix(f'{asked} of {len(S)} slides end with a question. End each slide on its own point, and bring up the new topic in the first sentence of the next slide')
for sid,L in S:
    e=re.split(r'(?<=[.!?])\s+',L[-1][0].replace('|',' ').strip())[-1].strip()
    if MODE=='full' and re.match(r"(?i)(?:(?:then|now|next|so|but|and),? )*(?:it's time (?:for|to)|(?:here |then |next )?comes?\b|the (?:next|harder) (?:test|step|model|idea)\b|the code shows|the model gets (?:larger|bigger)|the authors (?:test|measure|check|tested|compare)\b)",e) and len(e.split())<=12: fix(f'{sid}: ends by announcing the next slide ("{e}"). Say it at the start of the next slide')
ac=sorted(set(re.findall(r'\b(?=\w*[A-Z]\w*[A-Z])\w{2,}\b',full)))
if ac: look('names and short forms spoken: '+', '.join(ac)+'. Would someone outside the field follow? Drop them or say what they do')
nums=[n for n in re.findall(r'(?<![A-Za-z\d.])\d[\d,.]*\d|(?<![A-Za-z\d.])\d',full) if not re.fullmatch(r'(19|20)\d\d',n)]
D=render.D; dur=sum(render.times(s,L)[1] for s,L in S); est='' if D else ' (estimate, not recorded yet)'
if MODE=='preview':
    if not 48<=dur<=72: fix(f'length {dur:.0f} s{est}. A preview is 50 to 70 s: about 125 to 170 words, now {len(full.split())}')
    if not 5<=len(S)<=8: fix(f'{len(S)} scenes. A preview has 5 to 8, title and closing included')
    m=re.search(r'\d[\d.,]*\s?(%|percent|megahertz|MHz|milliseconds?|ms|gigabytes?|GB|points?|times (more|less|faster))|\d\.\d(?! ?(Sol|Fable))',full)
    if m and not re.search(r'GPT-?$',full[:m.start()]): look(f'"{m[0]}" is spoken. Does it help someone picture the idea? If not, leave it out')
    if len(nums)>5: fix(f'{len(nums)} numbers are spoken ({", ".join(nums)}). Keep the 3 or 4 a listener can picture')
print(f'{len(S)} scenes, {len(full.split())} words, {dur:.0f} s{est}')
# ---------- pictures
def tb(a,k):
    x,y,s=a[:3]; g=lambda i,n,d:a[i] if len(a)>i else k.get(n,d)
    sz=g(3,'sz',30); w=kit.tw(str(s),sz,g(5,'b',False),g(6,'m',False)); an=g(7,'an','l'); x-=w/2 if an=='c' else w if an=='r' else 0
    return (x,y-sz*.74,x+w,y+sz*.2,str(s),sz,g(6,'m',False))
def cut(a,b): return max(0,min(a[2],b[2])-max(a[0],b[0]))*max(0,min(a[3],b[3])-max(a[1],b[1]))
def seg(p,q,r):
    n=24; return any(r[0]<p[0]+(q[0]-p[0])*i/n<r[2] and r[1]<p[1]+(q[1]-p[1])*i/n<r[3] for i in range(n+1))
def shot(sid,L,b,d,t):
    REC.clear(); render.G.T=t; render.G.alpha=1; render.G.log=[]; render.G.probe=False; kit.CUR=(sid,L,b,D); getattr(scenes,sid)(b)
    T=[tb(a,k) for n,a,k in REC if n=='text']; B=[(a[0],a[1],a[0]+a[2],a[1]+a[3]) for n,a,k in REC if n=='box' and a[2]>0 and a[3]>0]; LN=[a[0] for n,a,k in REC if n=='line' and (a[3] if len(a)>3 else k.get('p',1))>.5]; DT=[(a[0]-a[2],a[1]-a[2],a[0]+a[2],a[1]+a[2]) for n,a,k in REC if n=='dot']
    return T,B,LN,DT
for n,(sid,L) in enumerate(S):
    if not hasattr(scenes,sid) or sid not in scenes.META: fix(f'{sid}: missing its function or META entry in scenes.py'); continue
    b,d=render.times(sid,L); title=scenes.META[sid][0]<0
    for i in range(len(L)):
        e=(b[i+1] if i+1<len(L) else d)-.4; T,B,LN,DT=shot(sid,L,b,d,e); at=f'{sid} line {i}'
        body=[t for t in T if not(t[1]>895 and t[5]<=22)]
        for t in body:
            q=t[4][:40]
            if t[0]<70 or t[2]>1850: fix(f'{at}: "{q}" runs off the side (x {t[0]:.0f} to {t[2]:.0f}, allowed 70 to 1850)')
            if not title and (t[1]<178 or t[3]>922): fix(f'{at}: "{q}" is outside the drawing area (y {t[1]:.0f} to {t[3]:.0f}, allowed 180 to 920)')
            if t[5]<24 and not t[6]: fix(f'{at}: "{q}" has size {t[5]}. 24 is the smallest readable size')
            if MODE=='preview' and not title and not re.search(r'arxiv|http|\w/\w',t[4]):
                if re.search(r'\d\.\d|\d\s?(ms|GB|MB|tokens?|FLOPs)\b',t[4]) and not re.search(r'GPT|[A-Z]\w*[- ]?\d',t[4]): fix(f'{at}: "{q}" on screen is a measurement. A preview shows ideas, not measurements: leave it out')
                if re.search(JARGON,t[4],re.I) and not {m.lower() for m in re.findall(JARGON,t[4],re.I)}&KEEP: fix(f'{at}: "{q}" on screen uses a word from the field. Use an everyday label')
            cx,cy=(t[0]+t[2])/2,(t[1]+t[3])/2; H=[r for r in B if r[0]<cx<r[2] and r[1]<cy<r[3]]
            if H and not t[6]:
                r=min(H,key=lambda r:(r[2]-r[0])*(r[3]-r[1]))
                if t[0]<r[0]+6 or t[2]>r[2]-6 or t[1]<r[1]+2 or t[3]>r[3]-2: fix(f'{at}: "{q}" spills out of its box. Use bx(), or a shorter text')
            for l in LN:
                if any(seg(p,z,(t[0]+4,t[1]+4,t[2]-4,t[3]-4)) for p,z in zip(l,l[1:])): look(f'{at}: a line or arrow crosses "{q}" (fine only if it is meant to be crossed out)')
        for x in range(len(body)):
            for z in range(x):
                if cut(body[x],body[z])>.12*min((r[2]-r[0])*(r[3]-r[1]) for r in(body[x],body[z])) and body[x][4]!=body[z][4]: fix(f'{at}: "{body[x][4][:30]}" and "{body[z][4][:30]}" overlap')
        for x in range(len(B)):
            for z in range(x):
                o=cut(B[x],B[z]); m=min((r[2]-r[0])*(r[3]-r[1]) for r in(B[x],B[z]))
                if .04*m<o<.96*m and m>14000: look(f'{sid}: some boxes partly overlap. Fine for a pile, otherwise move them apart')
        if not title:
            A=[r[:4] for r in body]+B+DT+[(min(p[0] for p in l),min(p[1] for p in l),max(p[0] for p in l),max(p[1] for p in l)) for l in LN]
            if not A: fix(f'{at}: nothing is on screen when this line ends')
            else:
                w=max(r[2] for r in A)-min(r[0] for r in A); h=max(r[3] for r in A)-min(r[1] for r in A)
                if i==len(L)-1 and n<len(S)-1 and (w<1150 or h<400): fix(f'{sid}: at its end the drawing fills only {w:.0f} x {h:.0f} of 1740 x 700. Make the parts larger or add what is missing (at least 1150 x 400)')
                elif w<900 or h<260: look(f'{at}: the drawing uses only {w:.0f} x {h:.0f} of 1740 x 700. Make it larger or add the missing part')
                nb=len([r for r in B if (r[2]-r[0])*(r[3]-r[1])>20000])
                if nb>16 or len([t for t in body if not t[6]])>14: look(f'{at}: {nb} large boxes and {len(body)} texts at once. Is it still easy to take in?')
                if len([1 for t in body if not t[6]])>=6 and len(B)<=len(body)+2 and not DT: look(f'{sid}: looks like a slide of labelled boxes. Can a picture from blocks.py show it instead?')
# ---------- time: empty starts, frozen pictures, things that never finish
def key(sid,L,b,d,t):
    render.G.T=t; render.G.alpha=1; render.G.log=[]; render.G.probe=True; kit.CUR=(sid,L,b,D); getattr(scenes,sid)(b); render.G.probe=False; return tuple(render.G.log)
for n,(sid,L) in enumerate(S):
    if not hasattr(scenes,sid) or sid not in scenes.META or scenes.META[sid][0]<0: continue
    b,d=render.times(sid,L); t=.4
    while t<d and not any(shot(sid,L,b,d,t)): t+=.1
    if t>1.05: fix(f'{sid}: the screen stays empty until second {t:.1f}. The voice starts at {b[0]:.1f}. Draw the first part at t=0.1')
    last=n==len(S)-1; k0=key(sid,L,b,d,.4); t0=t=.4; worst=(0,0)
    while t<d-.3:
        k=key(sid,L,b,d,t)
        if k!=k0: k0,t0=k,t
        elif t-t0>worst[0]: worst=(t-t0,t0)
        t+=.1
    w,t0=worst; i=max([j for j in range(len(L)) if b[j]<=t0+.3] or [0])
    if w>(5 if last else 4): fix(f'{sid}: the picture is frozen for {w:.1f} s, from second {t0:.1f} (line {i}). Let something move or appear there')
    elif w>2.9: look(f'{sid}: the picture stands still for {w:.1f} s, from second {t0:.1f} (line {i})')
    if key(sid,L,b,d,d-.35)!=key(sid,L,b,d,d+60): 
        z=d; kk=key(sid,L,b,d,d+60)
        while key(sid,L,b,d,z)!=kk and z<d+20: z+=.1
        fix(f'{sid}: the last movement ends at second {z:.1f}, but the scene ends at {d:.1f}. Start it {z-d+.4:.1f} s earlier, make it shorter, or give the line more words')
[fix(m) for m in kit.CUE_ERR]
T,B,LN,DT=shot(S[0][0],S[0][1],*render.times(*S[0]),0)
tx=' '.join(t[4] for t in T)
low=max([t[3] for t in T]+[r[3] for r in B] or [0])
if low>935: fix(f'{S[0][0]}: the title slide reaches down to y {low:.0f} and touches the caption. Use two title lines, one subtitle line, or one link')
if not T: fix(f'{S[0][0]}: frame 1 is empty, so the thumbnail will be blank. Draw the title without cue() or ez()')
if not re.search(r'arxiv\.org|doi\.org|https?:|\.\w{2,3}/',tx): fix(f'{S[0][0]}: the paper link is not on the first slide')
print(); [print('FIX ',x) for x in FIX]; [print('LOOK',x) for x in LOOK[:14]]; len(LOOK)>14 and print('LOOK ... and',len(LOOK)-14,'more of the same kind'); print(f'\n{len(FIX)} to fix, {len(LOOK)} to look at'); sys.exit(bool(FIX))
