import re
o=open('/tmp/index.cards.html').read()
def cut(a,b): i=o.index(a); return o[i:o.index(b,i)]
words=cut("$('gl').innerHTML=","\n")
data=cut("const ax=","$('main').innerHTML=D.map(")
tree=cut("const RY=Array","let sel=null;")
E_=cut("$('tree').innerHTML=","let sel=null")  if False else ''
card=cut("const V={moe:","let sel=null;")
tree=cut("const RY=Array","const V={moe:")
nm=cut("const nm=a=>","const show=")
show=cut("const show=(a,b)","const KEY=")
show=show.replace('<div><h3>${n}','<div class="tx"><p class="cat">${grp(sel)[1]}</p><h3>${n}')
exec(open('rlp.py').read()) #RLP
tree=tree.replace("['2026',12]","['2026',13]")
html='''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>AI at scale, explained</title>
<meta name="claude:search" content="A clickable family tree of papers on how large AI models are designed, trained on many graphics cards, and run quickly. A left bar lists the narrated videos by category. Picking one opens its video, a short plain description, the paper link, and what it cites. Also a reading list or video course for beginners.">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;700&display=swap" rel="stylesheet">
<style>
:root{color-scheme:dark;--bg:#12151A;--ink:#ECEEF2;--mut:#A9B0BC;--line:#333944;--card:#1B1F27;--bl:#8CC8E8;--pu:#B79BE6;--gr:#8CC67C}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Inter,system-ui,"Segoe UI",sans-serif}
a{color:var(--bl)}:focus-visible{outline:3px solid var(--ink);outline-offset:2px;border-radius:6px}
h1,h2,h3,p{margin:0}h1,h3{line-height:1.15;text-wrap:balance}button{font:inherit;color:inherit}
.app{display:grid;grid-template-columns:304px minmax(0,1fr)}.nosb .app{grid-template-columns:minmax(0,1fr)}.nosb .side{display:none}
.side{position:sticky;top:0;height:100vh;height:100dvh;overflow:auto;background:#171A21;border-right:1px solid var(--line);padding:20px 12px 32px;scrollbar-width:thin;scrollbar-color:#4A5261 transparent}
.side h2{font-size:15px;line-height:1.3;padding:0 10px;margin:22px 0 6px;color:var(--c)}.side>div:first-child h2{margin-top:4px}
details>summary{display:flex;align-items:center;gap:8px;padding:7px 10px;border-radius:7px;cursor:pointer;font-weight:700;list-style:none}summary::-webkit-details-marker{display:none}
summary:hover,.it:hover{background:#ffffff12}summary::before{content:"";width:7px;height:7px;border:solid var(--mut);border-width:0 2px 2px 0;transform:rotate(-45deg);flex:none;transition:transform .15s}details[open]>summary::before{transform:rotate(45deg)}
summary span{margin-left:auto;font-weight:400;font-size:14px;color:var(--mut)}
.it{display:flex;justify-content:space-between;gap:10px;width:100%;text-align:left;background:none;border:0;border-left:3px solid transparent;border-radius:0 7px 7px 0;padding:6px 10px 6px 13px;margin-left:12px;width:calc(100% - 12px);cursor:pointer;font-size:15px;line-height:1.4;color:#D0D5DE}
.it span{color:var(--mut);font-size:14px;font-variant-numeric:tabular-nums;white-space:nowrap;flex:none}.it[aria-current=true]{background:#ffffff1a;border-left-color:var(--c);color:#fff}
.gl{padding:4px 10px 0 25px;font-size:15px;line-height:1.45;margin:0}.gl dt{font-weight:700}.gl dd{margin:0 0 10px;color:var(--mut)}
main{padding:24px clamp(16px,2.2vw,40px) 40px}
.top{display:flex;flex-wrap:wrap;gap:14px 20px;align-items:flex-start}.top>div:nth-child(2){flex:1 1 420px}
h1{font-size:clamp(25px,2.4vw,34px);letter-spacing:-.015em}.lead{color:var(--mut);margin-top:6px;max-width:74ch}
.btn,.modes button{font-weight:500;font-size:15px;line-height:1.2;background:none;border:1px solid #4A5261;border-radius:9px;padding:11px 14px;cursor:pointer}.btn:hover,.modes button:hover{background:#ffffff14}
.modes{display:inline-flex}.modes button{border-radius:0;margin-left:-1px}.modes button:first-child{border-radius:9px 0 0 9px}.modes button:last-child{border-radius:0 9px 9px 0}.modes button[aria-pressed=true]{background:var(--ink);color:#12151A;border-color:var(--ink)}.modes button:disabled{color:#7C8492;cursor:default;background:none}
.key{list-style:none;padding:0;margin:18px 0 0;display:flex;flex-wrap:wrap;gap:8px 22px;font-size:15px;color:#D0D5DE}.key li{display:flex;gap:9px;align-items:center}.key i{width:24px;height:16px;border-radius:4px;border:1.5px solid;flex:none}.key i.l{height:0;border-radius:0;border-width:2px 0 0;border-color:#8A93A1}.key i.d{border-top-style:dotted;border-top-width:3px}
#tg{margin-top:14px}.scroll{overflow-x:auto;padding:4px}
#tree{display:block;width:100%;min-width:1060px;max-width:min(1800px,calc((100vh - 160px)*1.178));height:auto;margin:auto}
.n{cursor:pointer;transition:opacity .2s}.e{transition:opacity .2s}.n:focus-visible{outline:2px solid var(--ink);outline-offset:3px}.n:hover rect{stroke-width:2.5}
.n text{fill:var(--ink)}.a{font-size:14px;font-weight:700}.s{font-size:12px}.n .s{fill:#D0D5DE}.yr{font-size:14px;font-weight:700;fill:var(--mut)}
#info{display:none;background:var(--card);border:1px solid var(--line);border-radius:14px;padding:clamp(16px,1.4vw,24px);scroll-margin-top:12px}
.on #info{display:block}.on[data-m=tree] #info,.on[data-m=paper]>.scroll{display:none}
@media(min-width:1180px){.on[data-m=both]{display:grid;grid-template-columns:minmax(0,1fr) clamp(380px,30vw,760px);gap:24px;align-items:start}.on[data-m=both] #info{position:sticky;top:16px;max-height:calc(100vh - 32px);overflow:auto}}
.vid{margin-bottom:18px}@media(min-width:1000px){.on[data-m=paper] #info{display:grid;grid-template-columns:minmax(0,2.3fr) minmax(280px,1fr);gap:32px;align-items:start}.on[data-m=paper] .vid{margin:0;max-width:calc((100vh - 220px)*16/9)}}
.th{position:relative;display:block;width:100%;aspect-ratio:16/9;padding:0;border:0;border-radius:10px;overflow:hidden;background:#0E1116}button.th{cursor:pointer}.th img,.th svg,.th video{display:block;width:100%;height:100%;object-fit:cover}
.play{position:absolute;right:12px;bottom:12px;background:var(--ink);color:#12151A;font-weight:700;font-size:15px;padding:8px 14px 8px 12px;border-radius:99px;display:flex;gap:8px;align-items:center;box-shadow:0 0 0 1px #0000002e,0 2px 10px #00000040}.play::before{content:"";border-left:11px solid #12151A;border-block:7px solid transparent}button.th:hover .play{background:#fff}
#info h3{font-size:clamp(22px,1.7vw,28px)}#info h3 small{font-weight:400;font-size:16px;color:var(--mut);margin-left:8px}#info p{color:#D0D5DE;margin-top:8px}#info .cat{color:var(--mut);margin:0 0 4px;font-size:15px}#info p>a{display:inline-block;padding:6px 0}
#info h4{font-size:15px;font-weight:500;color:var(--mut);margin:16px 0 8px;display:flex;align-items:center;gap:10px}#info h4 i{width:26px;border-top:3px solid #E0A04A}#info h4 i.u{border-top:3px dashed var(--ink)}#info h4 i.t{border-top:3px dotted #A9B0BC}
.in{list-style:none;margin:0;padding:0;display:grid;gap:12px;color:#D0D5DE}.in .th{margin-bottom:10px}.in a{font-weight:700}.lk{background:none;border:0;padding:4px 0;color:var(--bl);text-decoration:underline;cursor:pointer;text-align:left}.in small{font-size:14px;color:var(--mut);margin-left:4px}
.go{display:flex;flex-wrap:wrap;gap:8px}.go button{font-weight:500;font-size:15px;line-height:1.2;background:none;border:1px solid #4A5261;border-radius:8px;padding:9px 12px;cursor:pointer}.go button:hover{background:#ffffff14}
footer{margin-top:36px;padding-top:18px;border-top:1px solid var(--line);color:var(--mut);font-size:14px;max-width:110ch}
@media(max-width:900px){.app{grid-template-columns:minmax(0,1fr)}.side{position:static;height:auto;max-height:70vh;border-right:0;border-bottom:1px solid var(--line)}}
@media(prefers-reduced-motion:reduce){*{transition:none!important}}
</style></head><body>
<div class="app"><nav class="side" id="side" aria-label="Videos by category"></nav>
<main><div class="top"><button class="btn" id="sb" type="button" aria-expanded="true" aria-controls="side">Hide list</button>
<div><h1>How big AI models are built, trained and run</h1><p class="lead">Pick a box, or a name in the list. Most have a short video. Dashed frames hold similar papers.</p></div>
<div class="modes" role="group" aria-label="Layout"><button type="button" data-m="tree" aria-pressed="true">Tree</button><button type="button" data-m="both" id="mb" aria-pressed="false" disabled>Both</button><button type="button" data-m="paper" id="mp" aria-pressed="false" disabled>Video</button></div></div>
<ul class="key" id="key"></ul>
<div id="tg" data-m="tree"><div class="scroll"><svg id="tree" viewBox="0 0 1378 1170" role="group" aria-label="Paper citation tree by year"></svg></div><aside id="info" aria-live="polite" aria-label="About the chosen paper"></aside></div>
<footer>The videos were made with AI from the papers, NVIDIA’s documentation and public code, with a synthetic voice. Results are the authors’ own. Citations come from each paper’s reference list, matched by title. Only the main links are drawn: click a box to see all of them. The closest parent is a judgment.</footer></main></div>
<script>
{
const $=i=>document.getElementById(i),O='#E0A04A',M='#77808E';
WORDS
DATA
TREE
CARD
const PH=[['Design it','--bl',['attention','experts','looped','recent']],['Train it','--pu',['basics','practice','together','better']],['Run it','--gr',['serve','small','robot']]];
const keyOf=c=>c[3].k||Object.keys(V).find(k=>c[3].v&&c[3].v.startsWith(V[k]+'-')),grp=k=>D.find(g=>g[3].some(c=>keyOf(c)===k));
$('side').innerHTML=PH.map(([h,c,ids])=>`<div style="--c:var(${c})"><h2>${h}</h2>${ids.map(id=>{const g=D.find(x=>x[0]===id);return `<details open data-g="${id}"><summary>${g[1]}<span>${g[3].length}</span></summary>${g[3].map(x=>`<button type="button" class="it" data-go="${keyOf(x)}">${x[0]}<span>${x[3].m&&x[3].m.some(z=>z[4])?'2 videos':x[3].v?DUR[x[3].v]:x[3].m?x[3].m.length+' papers':'paper'}</span></button>`).join('')}</details>`}).join('')}</div>`).join('')+`<div style="--c:var(--mut)"><h2>New to this?</h2><details><summary>Eight words to know</summary><dl class="gl" id="gl"></dl></details></div>`;
$('gl').innerHTML=GL.map(([a,b])=>`<dt>${a}</dt><dd>${b}</dd>`).join('');
$('key').innerHTML=[['d','Designing the model'],['t','Training it'],['f','Learning from feedback'],['r','Running it'],['q','Making it smaller']].map(([k,x])=>`<li><i style="background:${K[k][0]};border-color:${K[k][1]}"></i>${x}</li>`).join('')+'<li><i class="l"></i>Builds on</li><li><i class="l" style="border-color:#D9BE4C"></i>Builds on another topic</li><li><i class="l d"></i>Same topic</li>';
let sel=null;NM
SHOW
const view=m=>{$('tg').dataset.m=m;document.querySelectorAll('.modes button').forEach(x=>x.setAttribute('aria-pressed',x.dataset.m===m))};
const pick=k=>{sel=k;const a=k?C[k]||[]:[],b=k?Object.keys(C).filter(j=>C[j].includes(k)):[],z0=S[k]||[];
 document.querySelectorAll('.e').forEach(e=>e.style.opacity=k?.18:1);
 for(const j in Q){const o=$('n-'+j),q=o.firstChild.style,i=a.includes(j),u=b.includes(j),z=z0.includes(j);o.style.opacity=!k||j===k||i||u||z?1:.28;q.stroke=j===k?'#fff':i?O:u?'#ECEEF2':z?'#A9B0BC':'';q.strokeWidth=j===k?3.5:i||u?2.5:'';q.strokeDasharray=u?'6 4':z?'2 4':''}
 document.querySelectorAll('.it').forEach(x=>{const on=x.dataset.go===k;x.setAttribute('aria-current',on);if(on)x.closest('details').open=true});
 $('tg').classList.toggle('on',!!k);$('mb').disabled=$('mp').disabled=!k;$('info').innerHTML=k?show(a,b):''};
const near=(p,e)=>{const r=e.getBoundingClientRect(),q=p.getBoundingClientRect();if(r.top<q.top||r.bottom>q.bottom)p.scrollTop+=r.top-q.top-q.height/2;if(r.left<q.left+20||r.right>q.right-20)p.scrollLeft+=r.left-q.left-q.width/2};
const small=()=>innerWidth<900;
const choose=(k,src)=>{if(src==='tree'&&k===sel&&$('tg').dataset.m!=='tree'){pick(null);view('tree');return}
 pick(k);if($('tg').dataset.m==='tree')view('both');near(document.querySelector('.scroll'),$('n-'+k));if(!small())near($('side'),document.querySelector(`.it[data-go="${k}"]`));
 if(innerWidth<1180)$('info').scrollIntoView({block:'start'});else if(src==='side'&&$('info').getBoundingClientRect().bottom<80)scrollTo(0,0)};
const side=on=>{document.body.classList.toggle('nosb',!on);$('sb').textContent=on?'Hide list':'Show list';$('sb').setAttribute('aria-expanded',on)};
$('sb').onclick=()=>side(document.body.classList.contains('nosb'));if(small())side(false);
document.querySelector('.modes').onclick=e=>{const x=e.target.closest('button');if(x&&!x.disabled)view(x.dataset.m)};
$('tree').addEventListener('click',e=>{const n=e.target.closest('.n');if(n)choose(n.dataset.k,'tree')});
$('tree').addEventListener('keydown',e=>{const n=e.target.closest('.n');if(n&&(e.key==='Enter'||e.key===' ')){e.preventDefault();choose(n.dataset.k,'tree')}});
$('side').addEventListener('click',e=>{const g=e.target.closest('[data-go]');if(g){if(small())side(false);choose(g.dataset.go,'side')}});
document.addEventListener('play',e=>document.querySelectorAll('video').forEach(v=>v!==e.target&&v.pause()),true);
$('info').addEventListener('click',e=>{const g=e.target.closest('[data-go]');if(g){choose(g.dataset.go,'info');return}
 const b=e.target.closest('button.th');if(!b)return;const d=document.createElement('div');d.className='th';const v=document.createElement('video');v.controls=true;v.playsInline=true;v.poster=b.querySelector('img').src;v.src=encodeURI(b.dataset.v)+'.mp4';v.setAttribute('aria-label',b.getAttribute('aria-label').replace('Play the video: ',''));d.append(v);b.replaceWith(d);v.focus();v.play().catch(()=>{})});
}
</script></body></html>
'''
words=re.sub(r"^\$\('gl'\)\.innerHTML=",'const GL=',words); words=re.sub(r"\.map\(.*$",';',words)
tree=tree.replace('NVIDIA tools, no paper','NVIDIA tools')
assert 'NVIDIA tools' in tree or 'NVIDIA tools' in card
for a,b in (('WORDS',words),('DATA',data),('TREE',tree),('CARD',card),('NM',nm),('SHOW',show)): html=html.replace('\n'+a+'\n','\n'+b+'\n') if a!='NM' else html.replace('let sel=null;NM','let sel=null;'+nm)
open('index.html','w').write(html)
h=open('index.html').read()
def r1(a,b):
    global h; assert h.count(a)==1,(a,h.count(a)); h=h.replace(a,b)
i=h.index("D.find(g=>g[0]=='better')[3].push(['Three experts"); j=h.index('\n',i)
h=h[:i]+"""D.find(g=>g[0]=='better')[3].push(['MOPD',2026,'Several teachers, each good at one subject, train a single student. Each of the student’s answers is graded by the teacher for its subject.',{k:'mp',s:NV('MOPD'),u:ax('2606.30406'),m:[['MiMo-V2-Flash',2026,'Xiaomi’s open model, which introduced the idea.',ax('2601.02780')]]}],['Three experts, one student',2026,'Together AI starts from Qwen3.8-27B and trains three copies on one skill each. Then it uses MOPD to teach all three skills to a single fresh copy.',{v:'mopd-explained',u:'https://x.com/togethercompute/status/2136182121563623635'}]);"""+h[j:]
open('index.html','w').write(h)
exec(open('loops.py').read())
exec(open('recipe.py').read())
exec(open('llama.py').read())
# boxes that got a video later: vids.json {key:[file name without .mp4, length]}
import json as _j,re as _r
h=open('index.html').read()
for _k,(_v,_d) in _j.load(open('vids.json')).items():
    h,_n=_r.subn(r"\{k:'"+_k+r"',s:NV\('[^']*'\),","{k:'"+_k+"',v:'"+_v+"',",h); assert _n==1,_k
    assert h.count('/*DUR*/{')==1; h=h.replace('/*DUR*/{','/*DUR*/{"'+_v+'": "'+_d+'", ')
open('index.html','w').write(h)
exec(open('collapse.py').read())
