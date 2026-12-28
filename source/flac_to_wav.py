# turns the archived voice files back into the .wav files the render scripts use. No quality is lost. Run with ~/.cache/paper-video-venv/bin/python
import glob,os,soundfile as sf
os.chdir(os.path.dirname(os.path.abspath(__file__))); n=0
for f in glob.glob('**/aud/*.flac',recursive=True):
    w=f[:-5]+'.wav'
    if not os.path.exists(w): x,sr=sf.read(f,dtype='int16'); sf.write(w,x,sr,subtype='PCM_16'); n+=1
print(n,'voice files made')
