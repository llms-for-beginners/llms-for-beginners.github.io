"""One command for each stage. Run inside the project folder.
  python3 make-video.py check  [preview|full]      narrate new lines, run the automatic review, draw sheet0.jpg, sheet1.jpg ... to look at
  python3 make-video.py quick  [preview|full]      the review only, with estimated timing (no voice yet)
  python3 make-video.py score                      the viewer attention score only: does each picture stay long enough?
  python3 make-video.py final  out.mp4 "Title"     makes the finished video: draws what is missing, adds sound and chapters, checks that it plays.
                                             Stopped halfway? Run it again: finished scenes are kept."""
import sys,os,subprocess as sp,json,glob,re,fcntl
H=os.path.dirname(os.path.abspath(__file__)); a=sys.argv[1:] or ['help']; py=sys.executable
def run(*c): return sp.run([py,f'{H}/{c[0]}',*c[1:]]).returncode
def sync():
    "re-record only the lines whose spoken words changed"
    sys.path[:0]=[os.getcwd(),H]; from script import S
    os.makedirs('aud',exist_ok=True); old=json.load(open('aud/said.json')) if os.path.exists('aud/said.json') else {}; new={f'{s}_{i}':(x or c) for s,L in S for i,(c,x) in enumerate(L)}
    for f in glob.glob('aud/*.wav'):
        k=os.path.basename(f)[:-4]
        if new.get(k)!=old.get(k): os.remove(f)
    todo=[k for k in new if not os.path.exists(f'aud/{k}.wav')]
    if todo or not os.path.exists('dur.json') or not any(k[0]=='@' for k in json.load(open('dur.json'))):
        if os.path.exists('dur.json'): os.remove('dur.json')
        print('recording',len(todo),'lines',flush=True)
        if run('tts.py'): sys.exit('The narration failed. Fix that first; never switch to another voice.')
    json.dump(new,open('aud/said.json','w'))
def sheet():
    from PIL import Image
    for f in glob.glob('sheet*.jpg'): os.remove(f)
    F=sorted(glob.glob('still/*.png'),key=lambda p:(re.search(r'/(\w+)_',p)[1],float(re.search(r'_([\d.]+)\.png',p)[1])))
    for k in range(0,len(F),12):
        im=Image.new('RGB',(1920,1448))
        for i,p in enumerate(F[k:k+12]): im.paste(Image.open(p).convert('RGB').resize((636,358),Image.LANCZOS),((i%3)*642,(i//3)*362))
        im.save(f'sheet{k//12}.jpg',quality=90)
    print('pictures to look at:',', '.join(sorted(glob.glob('sheet*.jpg'))))
if a[0] in('check','quick','final'):
    lk=open(os.environ.get('P2V_LOCK','/tmp/paper-to-video.lock'),'w')
    if a[0]!='quick': fcntl.flock(lk,fcntl.LOCK_EX)
if a[0]=='quick': sys.exit(run('check.py',*(a[1:] or ['preview'])))
elif a[0]=='check':
    e=sp.run([py,f'{H}/check.py',*(a[1:] or ['preview'])],capture_output=True,text=True)   # finds wrong cue words and code errors before the voice is recorded
    if ' to look at' not in e.stdout: sys.exit((e.stdout+e.stderr)[-1500:])
    sync(); r=run('check.py',*(a[1:] or ['preview'])); run('attention_score.py')
    for f in glob.glob('still/*.png'): os.remove(f)
    if run('render.py','still','all','strip'): sys.exit('drawing failed')
    sheet(); print('The sheets show a picture every 1.4 seconds. Open every sheet and look at each one'+('.' if not r else ', repair every FIX, then run check again.')); sys.exit(r)
elif a[0]=='score': sys.exit(run('attention_score.py',*a[1:]))
elif a[0]=='final':
    sync()
    if run('render.py','all') or run('mux.py',*a[1:]): sys.exit('render failed')
    e=sp.run(['ffmpeg','-v','error','-i',a[1],'-f','null','-'],capture_output=True,text=True).stderr; print('plays from start to end' if not e else e[:500])
else: print(__doc__)
