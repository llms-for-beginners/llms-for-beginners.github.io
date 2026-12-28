import cairocffi as C, math
W,H=1920,1080
INK='#1C1A20';MUT='#5B5762';LINE='#D3CFD8';NEU='#EFEDF1'
# model colours: light, mid, dark
N=('#E3F1C6','#8DB83A','#4B6B12'); Q=('#E6DCF5','#9A7BCB','#5A3B91'); M=('#D7E7FB','#5B95DB','#1F5599')
OK='#2E7D4F'; BAD='#B5423D'
def rgb(h): return tuple(int(h[i:i+2],16)/255 for i in (1,3,5))
class K:
    def __init__(s,buf=None):
        s.sf=C.ImageSurface(C.FORMAT_RGB24,W,H); s.c=C.Context(s.sf); s.moving=False; s.t=0; s.L=[0]
    def begin(s,t,L):
        s.t=t; s.L=L; s.moving=False; s.c.set_source_rgb(1,1,1); s.c.paint()
    def a(s,i,off=0,d=.5):
        x=(s.t-s.L[i]-off)/d if i<len(s.L) else 0
        if x<=0: return 0
        if x>=1: return 1
        s.moving=True; return 1-(1-x)**3
    def src(s,h,al=1): s.c.set_source_rgba(*rgb(h),al)
    def font(s,sz,b=0,mono=0):
        s.c.select_font_face('DejaVu Sans Mono' if mono else ('Inter SemiBold' if b==1 else 'Inter'),C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD if b==2 else C.FONT_WEIGHT_NORMAL); s.c.set_font_size(sz)
    def w(s,tx,sz,b=0): s.font(sz,b); return s.c.text_extents(tx)[4]
    def text(s,x,y,tx,sz=32,col=INK,al=1,b=0,an='l',mw=None):
        if al<=0: return
        s.font(sz,b); w=s.c.text_extents(tx)[4]
        if mw and w>mw: sz*=mw/w; s.font(sz,b); w=mw
        if an=='c': x-=w/2
        if an=='r': x-=w
        s.src(col,al); s.c.move_to(x,y); s.c.show_text(tx)
    def wrap(s,x,y,tx,sz,mw,col=INK,al=1,b=0,an='l',lh=1.32):
        s.font(sz,b); out=[];cur=''
        for wd in tx.split():
            n=(cur+' '+wd).strip()
            if s.c.text_extents(n)[4]>mw and cur: out.append(cur);cur=wd
            else: cur=n
        out.append(cur)
        for i,l in enumerate(out): s.text(x,y+i*sz*lh,l,sz,col,al,b,an)
        return y+len(out)*sz*lh
    def box(s,x,y,w,h,fill=None,st=None,al=1,r=12,lw=2.5):
        if al<=0: return
        c=s.c;c.new_path();r=min(r,w/2,h/2)
        for cx,cy,a0 in ((x+w-r,y+r,-90),(x+w-r,y+h-r,0),(x+r,y+h-r,90),(x+r,y+r,180)): c.arc(cx,cy,r,math.radians(a0),math.radians(a0+90))
        c.close_path()
        if fill: s.src(fill,al); c.fill_preserve() if st else c.fill()
        if st: s.src(st,al); c.set_line_width(lw); c.stroke()
    def line(s,x0,y0,x1,y1,col=MUT,al=1,lw=3,arrow=False,p=1):
        if al<=0 or p<=0: return
        x1=x0+(x1-x0)*p;y1=y0+(y1-y0)*p
        s.src(col,al);s.c.set_line_width(lw);s.c.move_to(x0,y0);s.c.line_to(x1,y1);s.c.stroke()
        if arrow:
            an=math.atan2(y1-y0,x1-x0);z=15
            s.c.move_to(x1,y1);s.c.line_to(x1-z*math.cos(an-.45),y1-z*math.sin(an-.45));s.c.line_to(x1-z*math.cos(an+.45),y1-z*math.sin(an+.45));s.c.close_path();s.c.fill()
    def head(s,title,tag=None,col=INK):
        s.text(100,118,title,54,col,1,2)
        if tag:
            w=s.w(tag,22)+36; s.box(W-100-w,80,w,44,NEU,None,1,22); s.text(W-100-w/2,109,tag,22,MUT,1,0,'c')
    def cap(s,tx):
        s.font(33); words=tx.split(); mw=1560; out=[];cur=''
        for wd in words:
            n=(cur+' '+wd).strip()
            if s.c.text_extents(n)[4]>mw and cur: out.append(cur);cur=wd
            else: cur=n
        out.append(cur)
        s.line(100,942,W-100,942,LINE,1,2)
        for i,l in enumerate(out): s.text(W/2,1000+(i-(len(out)-1)/2)*42+(8 if len(out)==1 else 10),l,33,INK,1,0,'c')
