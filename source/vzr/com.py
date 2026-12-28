from extra import *
import kit
P={k:v[:2] for k,v in PAIR.items()}; TX={k:v[2] for k,v in PAIR.items()}
BL,GN,PK,GY,OR,RD,YL,PU=(PAIR[k][1] for k in('blue','green','pink','gray','orange','red','yellow','purple'))
OFF=(NEU,LINE)
def hbars(rows,x=90,y=270,lab=420,w=1050,h=74,gap=112,mx=None,f='{}',sz=31):
    "rows: name, sub, value, color, time [, text]"
    mx=mx or max(r[2] for r in rows)
    for i,r in enumerate(rows):
        n,s,v,c,t=r[:5]; yy=y+i*gap
        with al(ez(t)):
            text(x,yy+(h/2+11 if not s else h/2-2),n,sz,INK,1)
            if s: text(x,yy+h/2+32,s,24,MUT)
            q=ez(t+.2,1); L=w*min(v,mx)/mx; box(x+lab,yy,max(6,L*q),h,c,None,0,5); text(x+lab+max(6,L*q)+20,yy+h/2+13,r[5] if len(r)>5 else f.format(v),38,INK,1)
def summary(b,items,big,sub,c,st=1.7):
    n=len(items); w=(1740-(n-1)*30)/n
    for i,(a,s,k) in enumerate(items):
        with al(ez(b[0]+.4+i*st)): bx(90+i*(w+30),250,w,200,a,P[k],38,s)
    with al(ez(b[1]+.2)): box(90,540,1740,290,NEU,c,3); text(960,690,big,100,c,1,an='c'); text(960,765,sub,34,INK,2,an='c')
def panel(x,y,w,h,c,t,tc=None,a=None): box(x,y,w,h,NEU,c,3,16); text(x+36,y+58,t,34,tc or c,1)
