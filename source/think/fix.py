import re
s=open('script.py').read(); c=open('scenes.py').read()
def r(t,a,b):
    assert t.count(a)==1,(t.count(a),a); return t.replace(a,b)
s=r(s,"Mostly, the right answer was already gaining ground.","Far more often, the right answer already had a head start after the first loop.")
s=r(s,"The authors ask who wrote a book, and which country this person is from.","The authors ask who wrote Sin City, and which country this person is from.")
c=r(c,"('a book','the author','country A')","('Sin City','its author','country A')"); c=r(c,"('a book','another author'","('Sin City','another author'")
c=r(c,"'green',48,None,u); note('Sketches of","'green',48,None,u); label(1400,912,'moving, but not undecided',cue(1,'So a moving'),'yellow',42); note('Sketches of")
c=r(c,"t=cue(0,'If there'); u=cue(0,'the written thoughts')","t=.1; u=cue(0,'the written thoughts')")
c=r(c,"bx(x,790-r*110,250,90,s,c,40,None,t)","bx(x,730-r*98,250,82,s,c,40,None,t)")
c=r(c,"label(300,890,'normally'","label(385,875,'normally'"); c=r(c,"label(1290,890,'with an","label(1290,875,'with an")
c=r(c,"label(245,250 if 0 else 420,'word 1'","label(245,415,'word 1'"); c=r(c,"label(525,230 if 0 else 750-0,'word 2'","label(525,470,'word 2'"); c=r(c,"label(1155,420,'word 1'","label(1155,415,'word 1'")
c=r(c,"label(1435,640,'word 2'","label(1510,665,'word 2'"); c=r(c,"arrow((1285,725),(1330,665),u+.4,TX['green'],6)","path([(1285,673),(1400,673),(1400,624)],u+.4,TX['green'],6)")
i=c.index("    label(1590,300,'loop 4"); j=c.index("    note('Time runs"); c=c[:i]+"""    for y,q,co,z,tt in ((300,'loop 4 checks','yellow',36,v+.6),(345,'the guess','yellow',36,v+.6),(500,'8 to 37%','green',50,cue(1,'8 to')),(550,'less time','green',38,cue(1,'8 to')),(700,'many users:','red',36,cue(1,'With many')),(745,'can be slower','red',36,cue(1,'With many'))): label(1590,y,q,tt,co,z,'l',260)
"""+c[j:]
c=r(c,"'Time runs upward. A model with four loops.',945)","'Time runs upward. A model with four loops.')")
c=r(c,"bx(x,690-k*125,195,105","bx(x,680-k*125,195,105"); c=r(c,"label(x+97,850,f'word","label(x+97,832,f'word"); c=r(c,"label(960,915,'loop 1 is too early: worse answers',w,'red',48)","label(960,900,'loop 1 is too early: worse answers',w,'red',44)")
open('script.py','w').write(s); open('scenes.py','w').write(c)

# guide: box, card, citations, lines
p='/home/stickbot/Downloads/research-videos/source/guide/loops.py'; g=open(p).read()
g=r(g,"card('dory','Dory 2.0'","card('think','Do Loops Count as Reasoning Steps?',2026,'Asks if each loop is a silent thought. Mostly it isn’t: a loop makes the model surer of a guess it already has. Writing thoughts down helps more.',\"ax('2612.25599')\")\n +card('dory','Dory 2.0'")
g=r(g,"dory:['ut','ouro','loopie'],halt","dory:['ut','ouro','loopie'],think:['ut','ouro','sparse'],halt")
g=r(g,"ltitan:['LoopTitan'","think:['Do Loops Count?','2026 · is a loop a thought?',2,1],ltitan:['LoopTitan'")
g=r(g,"`M${LX(1)+LW} ${lm('sparse')}H${lc('loopie')}V${lb('loopie')}`","`M${LX(1)+LW} ${lm('sparse')-12}H${gx('loopie')}V${lb('loopie')+24}H${lc('loopie')}V${lb('loopie')}`,`M${LX(1)+LW} ${lm('sparse')+8}H${LX(2)}`")
open(p,'w').write(g)
