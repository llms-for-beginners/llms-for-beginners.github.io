import json
from blocks import *
J=json.load(open('/home/stickbot/Downloads/research-videos/source/lwsp/states.json')); SM=J['small']; BG_=J['big']; ED=J['edit']
WALL='#454C59'; OPEN='#1B1F27'; VIS='#6A4226'; PATH='#E2622F'; START='#4A9BE8'; GOAL='#3FAE6B'
OURS=PATH
def lin(t0,d):
    "steady movement from 0 to 1 between second t0 and t0+d"
    x=max(0,min(1,(kit.G.T-t0)/d)); kit.G.log.append(round(x,3)); return x
def big(x,y,c,loop,wrong=None):
    "the 30 x 30 maze after `loop` loops, from the model's own state"
    if kit.G.probe: return
    R=BG_['rows']
    for i in range(30):
        for j in range(30):
            k=i*30+j; ch=R[i][j]; f=WALL if ch=='#' else PATH if 0<=BG_['path'][k]<=loop and ch!='S' else VIS if 0<=BG_['visit'][k]<=loop else OPEN
            box(x+j*c,y+i*c,c+.6,c+.6,f,None,0,0)
    for i in range(30):
        for j in range(30):
            if R[i][j] in 'SG': dot(x+(j+.5)*c,y+(i+.5)*c,c*.62,START if R[i][j]=='S' else GOAL)
ARR=[(0,1),(-1,0),(1,0),(0,-1)]   # pointer order in the weights: down, left, right, up
def small(x,y,c,t,arrows=False,mod=False,path=True,hi=None,rows=None):
    "the 7 x 7 maze after t loops"
    if kit.G.probe: return
    R=SM['rows']; t=max(0,min(int(t),len(SM['mod'])-1))
    for i in range(7):
        for j in range(7):
            k=i*7+j; ch=R[i][j]; X,Y=x+j*c,y+i*c; f=WALL if ch=='#' else PATH if path and SM['on'][t][k] and ch not in 'SG' else VIS if SM['mod'][t][k]>=0 else OPEN
            box(X+2,Y+2,c-4,c-4,f,None,0,6)
            if ch in 'SG': dot(X+c/2,Y+c/2,c*.24,START if ch=='S' else GOAL)
            elif mod and SM['mod'][t][k]>=0: text(X+c/2,Y+c*.64,str(SM['mod'][t][k]),c*.42,INK,1,an='c')
            elif arrows and SM['ptr'][t][k]>=0:
                a,b=ARR[SM['ptr'][t][k]]; q=c*.25; line([(X+c/2-a*q,Y+c/2-b*q),(X+c/2+a*q,Y+c/2+b*q)],INK,max(2,c*.05),1,True)
def legend(x,y,items,t,sz=28):
    with al(ez(t)):
        for n,c in items:
            if c in(START,GOAL): dot(x+13,y-10,13,c)
            else: box(x,y-24,26,26,c,None,0,5)
            text(x+38,y,n,sz,INK,2); x+=38+tw(n,sz,2)+44
def block(x,y,w,h,t,on=None,name='one small step',c='orange'):
    "the model: one block with a loop arrow around it"
    bx(x,y,w,h,name,c,42,None,t)
