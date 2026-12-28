# the list folds to a thin strip, and the tree then uses the whole width
h=open('index.html').read()
def r(a,b):
    global h; assert h.count(a)==1,(a[:80],h.count(a)); h=h.replace(a,b)
r("</style>",""".fold{display:none}
@media(min-width:901px){#sb{display:none}
.fold{display:flex;align-items:center;gap:8px;position:sticky;top:0;z-index:2;width:100%;min-height:40px;margin:0 0 8px;padding:0 10px;border:1px solid #4A5261;border-radius:8px;background:#171A21;color:var(--ink);font:inherit;font-size:14px;cursor:pointer}.fold:hover{background:#262B35}.fold:focus-visible{outline:2px solid var(--ink);outline-offset:2px}.fold svg{flex:none}
.nosb .app{grid-template-columns:52px minmax(0,1fr)}.nosb .side{display:block;overflow:hidden;padding:20px 6px}.nosb .side>div{display:none}.nosb .fold{flex-direction:column;justify-content:center;padding:10px 0;font-size:12px}.nosb .fold svg{transform:rotate(180deg)}
.nosb #tg[data-m=tree] #tree{max-width:min(1900px,100%)}.nosb #tg[data-m=tree] #loops{max-width:min(2430px,100%)}}
</style>""")
r("$('side').innerHTML=","$('side').innerHTML=`<button class=\"fold\" id=\"fold\" type=\"button\" aria-controls=\"side\"><svg width=\"16\" height=\"16\" viewBox=\"0 0 16 16\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" aria-hidden=\"true\"><path d=\"M8 3 3 8l5 5M13 3 8 8l5 5\"/></svg><span></span></button>`+")
r("$('sb').setAttribute('aria-expanded',on)};","$('sb').setAttribute('aria-expanded',on);$('fold').setAttribute('aria-expanded',on);$('fold').setAttribute('aria-label',on?'Hide the list':'Show the list');$('fold').lastChild.textContent=on?'Hide list':'List'};")
r("if(small())side(false);\n","""{let keep=null;try{keep=localStorage.getItem('list')}catch(e){}side(!small()&&keep!=='off')}
$('fold').onclick=()=>{const on=document.body.classList.contains('nosb');side(on);try{localStorage.setItem('list',on?'on':'off')}catch(e){}};
""")
import json,re,os
for n,d in (json.load(open('redo.json')) if os.path.exists('redo.json') else {}).items():   # remade videos have a new length
    h,k=re.subn('("'+re.escape(n)+'": ")[0-9:]+"',lambda m:m[1]+d+'"',h); assert k==1,(n,k)
open('index.html','w').write(h)
