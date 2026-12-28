from blocks import *
CH=['A','B']; META={'s00':(-1,'',''),'s01':(0,'x','one'),'s02':(1,'x','two')}; FIG={}
def s00(b): title_slide(b[0],['T'],['x'],'a','b',[('Paper','arxiv.org/abs/1')])
def s01(b):
    pages(90,220,800,130,6,.1); pile(90,560,180,240,7,.3); notebook(500,420,300,400,.5,rewrite=5); codecard(950,220,400,300,1,bad=1); codecard(1400,220,400,300,3); stream((950,700),(1800,700),1,8)
def s02(b):
    awake(896,56,90,210,1100,340,.1,2,16,rounds=3); person(1450,330,50,1,name='a teacher'); lock(300,720,2); lock(600,720,2.5,'purple',True,1.5); progress(900,720,900,1,6,left='start',right='48 hours')
