# which videos no longer match their script: planned length vs the finished video, or a script newer than the video
import re,os,sys,json,subprocess,glob
R=os.getcwd(); A=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'papers.json')))
D=[m[1] for m in re.finditer(r'(?m)^(\S+) [ab][fm]_',open('voices.txt').read())]
C="import sys;sys.path[:0]=['.','%s/math','%s/skill3/paper-to-video/scripts'];import render;print(sum(render.times(s,L)[1] for s,L in render.S))"%(R,R)
for d in D:
    f=glob.glob(f'rendered/math{d[6:]}-*explained.mp4') if d.startswith('math/v') else [f"rendered/{A[d]['file']}.mp4"] if d in A else []
    if not f: print('?',d,file=sys.stderr); continue
    f=f[0]; p=subprocess.run([os.path.expanduser('~/.cache/paper-video-venv/bin/python'),'-B','-c',C],cwd=d,capture_output=True,text=True).stdout; r=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
    new=any(os.path.getmtime(f'{d}/{x}')>os.path.getmtime(f) for x in('script.py','scenes.py'))
    if not p or abs(float(p)-r)>.3 or new: print(f"{d}\t{f[9:-4]}\t{p.strip()[:7]}\t{r:.1f}\t{'edited' if new else 'gaps'}")
