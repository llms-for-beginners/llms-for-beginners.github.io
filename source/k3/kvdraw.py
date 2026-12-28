"""Pictures shared by the KV cache videos. The same file is in every kv folder.
Colors: yellow = queries, blue = keys, green = values, purple = what the paper adds, gray = the usual way or background, red = a problem."""
from more import *
SENT=['The','robot','dropped','the','cup','because','it','was']
def sentence(y,t,w=170,every=.12,q=None,c='gray'):
    "the example sentence; q = second at which the empty place for the next word appears"
    X=words(90,y,SENT,t,c,w,84,{},every,38)
    if q is not None:
        with al(ez(q)): box(90+8*(w+14),y,w,84,None,P['yellow'][1],4,10,[12,9]); text(90+8*(w+14)+w/2,y+56,'?',46,TX['yellow'],1,an='c')
    return X
def heads(x,y,W,g,tq=-1,tk=-1,tv=-1,h=8,k=1.0,every=.05,names=True,shared=None,ls=34):
    "h queries at the bottom, g sets of keys and values above them, as in Figure 3 of DeepSeek-V2 and Figure 2 of GQA. k scales the height"
    cw=W/h; bw=cw*.6; bh=100*k; yv,yk,yq=y,y+135*k,y+330*k; n=h//g; o=shared
    for j in range(g):
        cx=x+(j*n+n/2)*cw
        for i in range(j*n,j*n+n): line([(x+(i+.5)*cw,yq-6),(cx,yk+bh+6)],MUT,3,ez(max(tq,tk)+.1+i*every,.4))
        line([(cx,yk-4),(cx,yv+bh+4)],MUT,3,ez(max(tk,tv)+.1,.3),False,[6,7])
        with al(ez(tk+j*every,.3)): box(cx-bw/2,yk,bw,bh,P['blue'][0],P['blue'][1],4,8)
        with al(ez(tv+j*every,.3)): box(cx-bw/2,yv,bw,bh,P['green'][0],P['green'][1],4,8)
    for i in range(h):
        with al(ez(tq+i*every,.3)): box(x+(i+.5)*cw-bw/2,yq,bw,bh,P['yellow'][0],P['yellow'][1],4,8)
    if names:
        for s,yy,c,t in (('values',yv,'green',tv),('keys',yk,'blue',tk),('queries',yq,'yellow',tq)): label(x-22,yy+bh/2+12,s,t,c,ls,'r',220)
def meeting(x,y,W,g,t,tn,n=8,c='gray',r=30,every=.08,nh=130,link=True):
    "n people and g notebooks; every notebook belongs to n/g people"
    cw=W/n; m=n//g; nw=nh*.78
    for i in range(n): person(x+(i+.5)*cw,y,r,t+i*every,'yellow')
    for j in range(g):
        cx=x+(j*m+m/2)*cw; yy=y+r*2+90
        if link:
            for i in range(j*m,j*m+m): line([(x+(i+.5)*cw,y+r*2+14),(cx,yy-10)],MUT,3,ez(tn+j*every,.4))
        notebook(cx-nw/2,yy,nw,nh,tn+j*every,c,seed=j+3)
def ratio(y,parts,t,every=.6,sz=44):
    "loaded per calculation = sum of parts; parts: (text above the line, text below, color, second)"
    label(90,y+84,'loaded for each calculation  ≈',t,sz=sz,an='l',w=760); n=len(parts); w=min(360,(1740-740-40*(n-1))/n); X=840
    for i,(a,b,c,tt) in enumerate(parts):
        if i: label(X-22,y+88,'+',tt,sz=54)
        with al(ez(tt)): text(X+w/2,y+48,a,fit(a,w,sz,1),TX[c],1,an='c'); box(X+10,y+66,w-20,6,TX[c],None,0,3); text(X+w/2,y+122,b,fit(b,w,sz,1),TX[c],1,an='c')
        X+=w+44
