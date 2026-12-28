"""Narrate every line in script.py into aud/<scene>_<line>.wav and write dur.json. Skips lines already recorded:
delete a wav to re-record it. Voice files download from GitHub on first use (about 355 MB)."""
import json,os,re,sys,subprocess
import numpy as np
SPEED={'bm_fable':.84,'am_puck':1.0}   # bm_fable speaks much faster than the others; everyone else 1.05
PACE=SPEED.get(os.environ.get('VOICE','af_heart'),1.05)
MARK={'|':.3,'||':.5}   # seconds of silence for the marks in script.py, see say.py
try: import soundfile as sf; from kokoro_onnx import Kokoro
except ImportError as e: sys.exit(f"Kokoro isn't installed in this Python ({e}). Run setup.sh in this folder. Don't switch to eSpeak, pyttsx3, say or festival: they sound robotic.")
sys.path.insert(0,os.getcwd()); TEST=sys.argv[1:2]==['test']
if TEST: S=[]
else: from script import S
V=os.environ.get('VOICE_DIR',os.path.expanduser('~/.cache/paper-video-voice')); os.makedirs(V,exist_ok=True)
if not TEST: os.makedirs('aud',exist_ok=True)
U='https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/'
part=int(sys.argv[1]) if len(sys.argv)>1 and not TEST else None; N=2
jobs=[(f'aud/{sid}_{i}.wav',(s or c)) for sid,L in S for i,(c,s) in enumerate(L)]
if part is None:
    for f in('kokoro-v1.0.onnx','voices-v1.0.bin'):
        if not os.path.exists(f'{V}/{f}'): subprocess.run(['curl','-fsSL','-o',f'{V}/{f}.part',U+f],check=True); os.replace(f'{V}/{f}.part',f'{V}/{f}')
    if TEST:
        a,sr=Kokoro(f'{V}/kokoro-v1.0.onnx',f'{V}/voices-v1.0.bin').create('Hello. This is the voice for your videos. If it sounds natural, everything is set up.',voice=os.environ.get('VOICE','af_heart'),speed=1.05,lang='en-gb' if os.environ.get('VOICE','af_heart')[0]=='b' else 'en-us'); sf.write(sys.argv[2],a,sr); sys.exit()
    ps=[subprocess.Popen([sys.executable,__file__,str(k)]) for k in range(N)]
    if any(p.wait() for p in ps): sys.exit('narration failed')
    D={os.path.basename(f)[:-4]:sf.info(f).duration for f,_ in jobs}; n,t=len(D),sum(D.values())
    for f,x in jobs:
        if '|' in x: D[os.path.basename(f)[:-4]+'#']=json.load(open(f[:-4]+'.json'))   # start and end of each group
    for f,_ in jobs:   # silence before the first and after the last word; render.py uses it to keep gaps short
        a,sr=sf.read(f); m=sr//100; e=np.sqrt((a[:len(a)//m*m].reshape(-1,m)**2).mean(1)); i=np.where(e>e.max()*.05)[0]; D['@'+os.path.basename(f)[:-4]]=[round(i[0]/100,2),round(len(a)/sr-(i[-1]+1)/100,2)]
    json.dump(D,open('dur.json','w')); print(n,'lines,',round(t),'seconds of speech')
else:
    if os.environ.get('TTS_THREADS'):   # stay within this many cores
        import onnxruntime as rt; o=rt.SessionOptions(); o.intra_op_num_threads=int(os.environ['TTS_THREADS']); k=Kokoro.from_session(rt.InferenceSession(f'{V}/kokoro-v1.0.onnx',o,providers=['CPUExecutionProvider']),f'{V}/voices-v1.0.bin')
    else: k=Kokoro(f'{V}/kokoro-v1.0.onnx',f'{V}/voices-v1.0.bin')
    def rec(x,v=PACE): return k.create(x,voice=os.environ.get('VOICE','af_heart'),speed=v,lang='en-gb' if os.environ.get('VOICE','af_heart')[0]=='b' else 'en-us')
    def ends(a,sr):
        "where the voice starts and stops"
        n=sr//100; e=np.sqrt((a[:len(a)//n*n].reshape(-1,n)**2).mean(1)); i=np.where(e>e.max()*.05)[0]; return max(0,i[0]-5)*n,min(len(a),(i[-1]+11)*n)   # a faint breath after the last word is cut off
    def voiced(a,sr):
        "seconds in which the voice is heard"
        n=sr//100; e=np.sqrt((a[:len(a)//n*n].reshape(-1,n)**2).mean(1)); return (e>e.max()*.05).sum()/100
    def grouped(x):
        p=re.split(r'(\|+)',x); out=[]; g=[]; n=0; v=PACE
        # the voice speaks short pieces faster, so slow them down to the pace of the line recorded in one go
        a,sr=rec(re.sub(r'\s*\|+\s*',' ',x)); want=voiced(a,sr)
        for _ in range(2):
            v*=sum(voiced(*rec(q.strip(),v)) for q in p[::2])/want; v=min(1.1,max(.62,v))
        for j in range(0,len(p),2):
            a,sr=rec(p[j].strip(),v); s,e=ends(a,sr); a=a[0 if j==0 else s:len(a) if j==len(p)-1 else e]
            g.append([n/sr,(n+len(a))/sr]); out.append(a); n+=len(a)
            if j<len(p)-1: z=np.zeros(int(sr*MARK[p[j+1]]),np.float32); out.append(z); n+=len(z)
        return np.concatenate(out),sr,g
    for f,x in jobs[part::N]:
        if os.path.exists(f): continue
        x=x.replace('“','').replace('”','')
        if '|' in x: a,sr,g=grouped(x); json.dump(g,open(f[:-4]+'.json','w'))
        else: a,sr=rec(x)
        sf.write(f+'.tmp',a,sr,format='WAV'); os.replace(f+'.tmp',f)
