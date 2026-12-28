# one sentence that shows what query, key and value are. Used by the attention videos, so they all match.
from more import *
import more, blocks, kit
WORDS=['The','cat','saw','the','milk,','so','it','…']; NEV=1e9
def sentence(y,t,lit=(),last=NEV,every=.12,h=100,x0=122,w=200,g=11):
    "the sentence in boxes. lit: {place:(color,time)}. last: when the missing word appears. Gives the middle of each word"
    C=[]
    for i,s in enumerate(WORDS):
        c,q=dict(lit).get(i,('gray',NEV)); x=x0+i*(w+g)
        if i==7 and kit.G.T>last: s,c,q='drank','yellow',last
        blocks.bx(x,y,w,h,s,c if kit.G.T>q else 'gray',50,None,t+i*every); C.append(x+w/2)
    return C
def card(x,y,w,h,big,small,c,t,sz=42):
    with al(ez(t)): box(x,y,w,h,P[c][0],P[c][1],3,12); text(x+w/2,y+h*.40,small,32,TX[c],1,an='c'); text(x+w/2,y+h*.78,big,blocks.fit(big,w-30,sz,1),INK,1,an='c')
def qkv(t,qc,kc,vc,oc,cx=1580):
    """t: times. sent, it (the word lights up), q, k (three times), cmp, p (three times), v, mix, next"""
    g=lambda k:t.get(k,NEV); C=sentence(215,g('sent'),{6:(qc,g('it')),1:(oc,g('mix'))},g('next'))
    X=(110,505,900); N=('cat','saw','milk'); K=('a living thing','an action','a drink'); V=('small, furry','looked at','white, tasty'); R=('84%','4%','11%')
    q=g('q')
    if q<NEV: arrow((C[6],322),(C[6],418),q,TX[qc],6); card(1330,425,500,130,'which living thing am I?','query of “it”',qc,q+.2,40)
    for i in range(3):
        if g('k')!=NEV: card(X[i],425,365,130,K[i],f'key of “{N[i]}”',kc,t['k'][i])
        if g('p')!=NEV:
            s=(64,34,42)[i]; label(X[i]+182,640,R[i],t['p'][i],kc if i==0 else 'gray',s)
        if g('v')!=NEV: card(X[i],690,365,130,V[i],f'value of “{N[i]}”',vc,g('v')+i*.35)
    c=g('cmp')
    if c<NEV:
        path([(1330,490),(1298,490),(1298,382),(292,382)],c,TX[qc],5,head=False)
        for i in range(3): arrow((X[i]+182,382),(X[i]+182,421),c+.5+(2-i)*.15,TX[qc],5)
    m=g('mix')
    if m<NEV: arrow((1272,755),(1322,755),m,TX[vc],6); card(1330,690,500,130,'mostly the cat','“it” now means',oc,m+.2,46)
