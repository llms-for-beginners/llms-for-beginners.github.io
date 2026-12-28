import re,os,shutil,sys,json
S='/tmp/claude-1000/s/792215965322/scratchpad/'; DRY='go' not in sys.argv
E=[[x.strip() for x in l.split(' ~ ')] for l in open(S+'slow_new.txt') if l.strip()]
C={}
if os.path.exists(S+'slow_cues.txt'):
    for l in open(S+'slow_cues.txt'):
        if l.strip(): a,b,c=[x.strip() for x in l.rstrip('\n').split(' ~ ')]; C[(a,b)]=c
flat=lambda t:' '.join(x.strip() for x in re.split(r'\|+',t))
bad=0; ds=[]; byd={}
for e in E: byd.setdefault(e[0].split()[0],[]).append(e)
ONLY=[a[2:] for a in sys.argv if a.startswith("d=")]; SKIP=[a[2:] for a in sys.argv if a.startswith("x=")]
for d,es in byd.items():
    if ONLY and d not in ONLY or d in SKIP: continue
    s=open(d+'/script.py').read(); c=open(d+'/scenes.py').read()
    for e in es:
        k=e[0].split()[1]; m=re.search(r'\("'+k+r'",\s*\[\s*"((?:[^"\\]|\\.)*)"',s); old=m[1]; new=old
        for i in range(1,len(e),2):
            a,b=e[i],e[i+1]
            if (i==1 and not new.startswith(a)) or new.count(a)!=1 and i>1: print('TEXT',d,k,a,'|',old[:60]);bad+=1
            new=b+new[len(a):] if i==1 else new.replace(a,b)
        s=s[:m.start(1)]+new+s[m.end(1):]; po=len(flat(e[1])); pn=len(flat(e[2])); fo,fn_=flat(old),flat(new); shift=pn-po
        fn=re.search(r'(?ms)^def '+k+r'\(.*?(?=^def |\Z)',c); g=fn[0] if fn else ''
        for a,b in set(re.findall(r'''cue\(0,\s*(?:'((?:[^'\\]|\\.)*)'|"([^"]*)")''',g)):
            raw=a or b; q=raw.replace("\\'","'"); io=fo.find(q); 
            if (e[0],q) in C: n=C[(e[0],q)]; ok=n in fn_
            else:
                i=fn_.find(q); n=q; ok=i>=0 and (io<po and i<=pn or abs(i-io-shift)<=60 and io>=po)
                if not ok:
                    w=q[0].swapcase()+q[1:]; j=fn_.find(w); 
                    if j>=0 and j<=pn+2 or j>=0 and i<0: n=w; ok=True
            if not ok: print('CUE',e[0],'~',q,'~','  <<',fn_[:110]); bad+=1; continue
            if n!=q: g=re.sub(r'(cue\(0,\s*)(?:\''+re.escape(raw)+r'\'|"'+re.escape(raw)+r'")',lambda z:z[1]+json.dumps(n,ensure_ascii=False),g)
        if fn: c=c.replace(fn[0],g)
    compile(s,d,'exec'); compile(c,d,'exec')
    if not DRY:
        b=S+'bk/slow/'+d.replace('/','-'); os.makedirs(b,exist_ok=True)
        for x in('script.py','scenes.py','dur.json'):
            if not os.path.exists(b+'/'+x): shutil.copy2(d+'/'+x,b+'/'+x)
        open(d+'/script.py','w').write(s); open(d+'/scenes.py','w').write(c)
    ds.append(d)
print(len(E),'openings',len(ds),'videos',bad,'problems','(dry)' if DRY else 'WRITTEN'); open(S+'slow_dirs.txt','w').write('\n'.join(ds)+'\n')
