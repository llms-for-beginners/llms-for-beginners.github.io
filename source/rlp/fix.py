s=open('script.py').read(); c=open('scenes.py').read()
def r(t,a,b):
    assert t.count(a)==1,(t.count(a),a); return t.replace(a,b)
s=r(s,'RLP has a clever trick: the text itself is the key.','RLP has a clever trick: the text itself holds the answer.')
c=r(c,"h=130*r*q","h=92*r*q"); assert c.count("Z-49")==2; c=c.replace("Z-49","Z-35"); c=r(c,"Z-62 if 0 else Z-66","Z-52")
open('script.py','w').write(s); open('scenes.py','w').write(c)
