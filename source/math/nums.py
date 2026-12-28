from math import *
sm=lambda v:[exp(x)/sum(map(exp,v)) for x in v]
g=lambda x:.5*x*(1+erf(x/sqrt(2)))
print('dot',1*3+2*1,1*-2+2*1); print('layer',1*2+2*3,-1*2+1*3+1); print('gelu',g(-1),g(1),g(-2),g(3))
print('sm',[exp(i) for i in(2,1,0)],sm([2,1,0])); print('ce',[-log(p) for p in sm([2,1,0])],[1/p for p in sm([2,1,0])])
print('chain',2*(3*2-5)*2,'gd',3-.1*4,((3-.4)*2-5)**2); print('vanish',.5**20,1.5**20,1.1**3)
a=sm([1,0]);print('qkv',a,a[0]*10+a[1]*20); print('sqrt',sm([8,4]),sm([2,1])); print('rope',[(round(cos(radians(30*k)),2),round(sin(radians(30*k)),2)) for k in(0,1,2)],cos(radians(30)))
print('kv',2*32*4096*2/1e6); print('count',4096*4096,2*4096*4096); print('scale',10**-.05)
print('pg',sm([.5,-.5])); print('ppo',.6/.4*2,1.2*2); kl=lambda p,q:sum(x*log(x/y) for x,y in zip(p,q)); print('kl',kl((.5,.5),(.9,.1)),kl((.9,.1),(.5,.5)))
s=lambda x:1/(1+exp(-x)); print('dpo',-log(.5),s(1),-log(s(1)))
