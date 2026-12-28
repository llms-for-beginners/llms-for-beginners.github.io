import os,json,sys,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
from script import S,spoken
os.makedirs('au',exist_ok=True); k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin'); D={}
for n,ls in S:
    D[n]=[]
    for i,l in enumerate(ls):
        a,sr=k.create(spoken(l),voice='af_heart',speed=1.03); sf.write(f'au/{n}{i}.wav',a,sr); D[n].append(len(a)/sr)
json.dump(D,open('dur.json','w')); print(sum(map(sum,D.values())))
