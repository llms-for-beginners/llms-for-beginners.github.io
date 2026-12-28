import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/math')
from mcom import *
def robot(x,y,s,t,k='green'):
    "a robot head with a camera eye, x,y = center, s = width"
    with al(ez(t,.3)):
        k=P[k]; line([(x,y-s*.36),(x,y-s*.56)],k[1],6); dot(x,y-s*.6,s*.06,k[1]); box(x-s/2,y-s*.36,s,s*.72,k[0],k[1],5,s*.16)
        dot(x,y-s*.04,s*.23,k[1]); dot(x,y-s*.04,s*.17,BG); dot(x,y-s*.04,s*.09,TX['blue']); box(x-s*.17,y+s*.24,s*.34,s*.045,k[1],None,0,4)
def cup(cx,y,q,a=1,found=False):
    with al(a):
        box(cx-q/2,y-q,q,q,OR,None,0,q*.1); line([(cx+q/2,y-q*.75),(cx+q*.85,y-q*.75),(cx+q*.85,y-q*.3),(cx+q/2,y-q*.3)],OR,max(3,q*.11))
        if found: box(cx-q*.85,y-q*1.35,q*2,q*1.65,None,GN,5,8)
def bubble(x,y,w,h,s,c,t,sz=44):
    "speech bubble; the tail points down on the left"
    with al(ez(t,.3)): box(x,y,w,h,P[c][0],P[c][1],4,28); text(x+w/2,y+h/2+sz*.36,s,fit(s,w-40,sz,1),INK,1,an='c'); [dot(x+50-i*16,y+h+16+i*18,9-i*2,P[c][1]) for i in range(2)]
def cross(x,y,t,k=34): line([(x-k,y-k),(x+k,y+k)],RD,9,ez(t,.3)); line([(x+k,y-k),(x-k,y+k)],RD,9,ez(t+.2,.3))
