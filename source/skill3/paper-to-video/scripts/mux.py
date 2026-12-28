import os,sys,json,numpy as np,soundfile as sf,subprocess
sys.path[:0]=[os.getcwd(),os.path.dirname(os.path.abspath(__file__))]
OUT=sys.argv[1]; TITLE=sys.argv[2] if len(sys.argv)>2 else 'Paper explained'
from script import S; import render,scenes
A=[];meta=';FFMETADATA1\ntitle='+TITLE+'\n';t=0;prev=None;ch=[]
for sid,L in S:
    b,d=render.times(sid,L); n=np.zeros(round(d*24000),np.float32)
    for i,x in enumerate(b): a,_=sf.read(f'aud/{sid}_{i}.wav',dtype='float32'); k=round(x*24000); n[k:k+len(a)]+=a[:len(n)-k]
    A.append(n); ch.append([t,t+d,scenes.META[sid][2] or 'Title']); t+=d
def secs(f,s): return float(subprocess.check_output(['ffprobe','-v','error','-select_streams',s,'-show_entries','stream=duration','-of','csv=p=0',f]).split()[0].strip(b','))
bad=[s for s,(x,y,_) in zip([s for s,_ in S],ch) if abs(secs(f'seg/{s}.mp4','v:0')-(y-x))>.05]
if bad: sys.exit('These scenes were drawn with other narration timing, so sound and picture would drift apart. Render them again: render.py go '+','.join(bad))
W=np.concatenate(A); sf.write('full.wav',W,24000)
# the finished sound: no long silence between spoken lines
e=np.sqrt((W[:len(W)//240*240].reshape(-1,240)**2).mean(1)); e=np.where(e>np.percentile(e,95)*.04)[0]; g=np.diff(e)/100; long=[(round(float(e[k])/100),round(float(g[k]),1)) for k in np.where(g>render.MAXGAP+.4)[0]]
print('longest silence %.1f s'%g.max()); [print(f'FIX  silence of {z} s at {t//60}:{t%60:02d}. Lower the PAUSE of that line in script.py') for t,z in long]
for a,b,n in ch: meta+=f'[CHAPTER]\nTIMEBASE=1/1000\nSTART={int(a*1000)}\nEND={int(b*1000)}\ntitle={n}\n'
open('meta.txt','w').write(meta); open('list.txt','w').write(''.join(f"file 'seg/{s}.mp4'\n" for s,_ in S))
subprocess.run('ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -i full.wav -i meta.txt -map 0:v -map 1:a -map_metadata 2 -map_chapters 2 -c:v copy -af loudnorm=I=-16:TP=-1.5:LRA=11 -ar 48000 -ac 1 -c:a aac -b:a 160k -movflags +faststart '+__import__('shlex').quote(OUT),shell=True,check=True)
for a,_,n in ch: print(f'{int(a//60)}:{int(a%60):02d} {n}')
v,au=secs(OUT,'v:0'),secs(OUT,'a:0'); print(f'picture {v:.2f} s, sound {au:.2f} s')
if abs(v-au)>.2: sys.exit('Sound and picture have different lengths.')
# Thumbnail check: apps show the first frame, so it must hold the title. Also saved as a cover image to upload by hand.
cover=os.path.splitext(OUT)[0]+'-cover.png'
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',OUT,'-frames:v','1','-update','1',cover],check=True)
raw=subprocess.run(['ffmpeg','-loglevel','error','-i',cover,'-vf','scale=320:180','-pix_fmt','gray','-f','rawvideo','-'],stdout=subprocess.PIPE,check=True).stdout
if np.frombuffer(raw,np.uint8).std()<12: sys.exit('The first frame is almost blank, so the thumbnail will be too. Draw the title slide without ez() reveals, then render that scene again.')
print('first frame shows the title; cover image:',cover)
