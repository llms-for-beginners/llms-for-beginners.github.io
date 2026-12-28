"""Narrate every line in script.py into aud/<scene>_<line>.wav and write dur.json. Skips lines already recorded:
delete a wav to re-record it. Voice files download from GitHub on first use (about 120 MB)."""
import json,os,sys,subprocess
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
    for f in('kokoro-v1.0.int8.onnx','voices-v1.0.bin'):
        if not os.path.exists(f'{V}/{f}'): subprocess.run(['curl','-fsSL','-o',f'{V}/{f}.part',U+f],check=True); os.replace(f'{V}/{f}.part',f'{V}/{f}')
    if TEST:
        a,sr=Kokoro(f'{V}/kokoro-v1.0.int8.onnx',f'{V}/voices-v1.0.bin').create('Hello. This is the voice for your videos. If it sounds natural, everything is set up.',voice=os.environ.get('VOICE','af_heart'),speed=1.05,lang='en-us'); sf.write(sys.argv[2],a,sr); sys.exit()
    ps=[subprocess.Popen([sys.executable,__file__,str(k)]) for k in range(N)]
    if any(p.wait() for p in ps): sys.exit('narration failed')
    D={os.path.basename(f)[:-4]:sf.info(f).duration for f,_ in jobs}; json.dump(D,open('dur.json','w')); print(len(D),'lines,',round(sum(D.values())),'seconds of speech')
else:
    k=Kokoro(f'{V}/kokoro-v1.0.int8.onnx',f'{V}/voices-v1.0.bin')
    for f,x in jobs[part::N]:
        if os.path.exists(f): continue
        a,sr=k.create(x.replace('“','').replace('”',''),voice=os.environ.get('VOICE','af_heart'),speed=1.05,lang='en-us'); sf.write(f+'.tmp',a,sr,format='WAV'); os.replace(f+'.tmp',f)
