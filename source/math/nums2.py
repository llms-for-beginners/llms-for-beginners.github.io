from math import *
sm=lambda v:[round(exp(x)/sum(map(exp,v)),3) for x in v]; kl=lambda p,q:round(sum(x*log(x/y) for x,y in zip(p,q)),4); H=lambda p:round(-sum(x*log(x) for x in p),3); s=lambda x:round(1/(1+exp(-x)),3)
print('6',.9**50,1.1**50,1.1**3); print('7',sqrt((1+49)/2)); print('10',sm([4,2]),sm([2,1]),.731*10+.269*20)
print('12',cos(radians(30)),cos(radians(150))*cos(radians(180))+sin(radians(150))*sin(radians(180)))
print('13',2*32*4096*2); print('14',2*1*3+2*4*5,2*(3+20),1000*1001//2); print('15',.9*10,.81*10)
print('16',4096**2,7e9*2/1e9,7e9*16/1e9); print('17',10**-.05,100**-.05,200/10)
print('18',sm([2,1,0,-1])); print('21',sm([2,1,0]),sm([4,2,0]),sm([1,.5,0]),.665/.91,.245/.91)
print('22',H([.5,.5]),H([.9,.1]),kl((.5,.5),(.9,.1)),kl((.9,.1),(.5,.5))); print('23',kl((.7,.2,.1),(.5,.3,.2)))
print('24',sm([.5,-.5])); print('26',s(2),s(1),-log(.5),-log(1/(1+exp(-1)))); print('27',17*24,17*20,17*4,sum(comb(5,k)*.6**k*.4**(5-k) for k in(3,4,5)))
import statistics as st
for r in([1,0,0,1],[1,0,0,0]): m=st.mean(r);d=st.pstdev(r);print('28',m,round(d,3),[round((x-m)/d,2) for x in r])
print('29',10*.9**3,10*.9**2,10*.9); print('30',.2,.8*.5,.8*.5)
