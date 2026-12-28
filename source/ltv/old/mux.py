import os,sys,json,numpy as np,soundfile as sf,subprocess
sys.path[:0]=[os.getcwd(),os.path.dirname(os.path.abspath(__file__))]
OUT=sys.argv[1]; TITLE=sys.argv[2] if len(sys.argv)>2 else 'Paper explained'
from script import S; import render,scenes
A=[];meta=';FFMETADATA1\ntitle='+TITLE+'\n';t=0;prev=None;ch=[]
for sid,L in S:
    b,d=render.times(sid,L); n=np.zeros(round(d*24000),np.float32)
    for i,x in enumerate(b): a,_=sf.read(f'aud/{sid}_{i}.wav',dtype='float32'); k=round(x*24000); n[k:k+len(a)]+=a[:len(n)-k]
    A.append(n); ch.append([t,t+d,scenes.META[sid][2] or 'Title']); t+=d
sf.write('full.wav',np.concatenate(A),24000)
for a,b,n in ch: meta+=f'[CHAPTER]\nTIMEBASE=1/1000\nSTART={int(a*1000)}\nEND={int(b*1000)}\ntitle={n}\n'
open('meta.txt','w').write(meta); open('list.txt','w').write(''.join(f"file 'seg/{s}.mp4'\n" for s,_ in S))
subprocess.run('ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -i full.wav -i meta.txt -map 0:v -map 1:a -map_metadata 2 -map_chapters 2 -c:v copy -af loudnorm=I=-16:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 160k -movflags +faststart '+OUT,shell=True,check=True)
for a,_,n in ch: print(f'{int(a//60)}:{int(a%60):02d} {n}')
