import sys,json,subprocess,os
from script import S; import scenes; from kit import K,W,H
D=json.load(open('dur.json')); GAP=.45; LEAD=.35; TAIL=.7; FPS=30
def times(n):
    t=LEAD;L=[]
    for d in D[n]: L.append(t); t+=d+GAP
    return L,round((t-GAP+TAIL)*FPS)/FPS
def draw(k,n,ls,t,L):
    k.begin(t,L); getattr(scenes,n)(k); i=max([j for j,x in enumerate(L) if x-.15<=t] or [0]); k.cap(ls[i]); return i
if __name__=='__main__':
    k=K(); SD=dict(S)
    if sys.argv[1]=='still':
        for n,ls in S:
            L,T=times(n); draw(k,n,ls,T-.05,L); k.sf.write_to_png(f'still/{n}.png')
    else:
        for n in sys.argv[2].split(','):
            L,T=times(n); p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr0','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','18','-threads','1','-pix_fmt','yuv420p','-video_track_timescale','15360',f'seg/{n}.tmp.mp4'],stdin=subprocess.PIPE)
            last=None;pi=-1;pm=True
            for f in range(round(T*FPS)):
                t=f/FPS
                i=draw(k,n,SD[n],t,L)
                p.stdin.write(k.sf.get_data())
            p.stdin.close(); assert p.wait()==0; os.rename(f'seg/{n}.tmp.mp4',f'seg/{n}.mp4'); print(n,T,flush=True)
