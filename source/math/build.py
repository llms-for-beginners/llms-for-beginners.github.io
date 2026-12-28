import json,os,sys
sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/math')
from data import *; from terms_text import T
H='/home/stickbot/Downloads/research-videos/source/math/'; tj=json.loads(open(H+'terms.json').read().replace('The first at scale','First MoE')); assert set(tj)==set(T),set(tj)^set(T)
vids=json.load(open(H+'vids.json')) if os.path.exists(H+'vids.json') else {}   # file: length
css=open('/home/stickbot/Downloads/research-videos/source/guide/index.html').read(); css=css[css.index('<style>')+7:css.index('</style>')]
SH={'dot':'Dot product','grad':'The chain rule','soft':'Softmax and loss','layer':'A layer, a curve','opt':'Gradient descent','res':'Shortcuts','tok':'Embeddings','heads':'Many heads','rope':'Rotary positions','lin':'Linear attention','rec':'Gates and delta','count':'Counting','split':'Splitting','samp':'Choosing a word','ent':'Entropy and KL','sft':'Fine-tuning','dpo':'DPO and pairs','cot':'Step by step','grpo':'GRPO','credit':'Credit for steps'}
short=lambda u:{'v':u['paper'],'y':u['year'],'s':u['section'],'u':u['url']}
MAIN={'opt':['adam','warmup','cosine','wdecay','sgd'],'layer':['matmul','activation'],'soft':['softmax','crossent'],'grad':['gradient','backprop'],'res':['residual','attnres','init','vanish'],'over':['dropout','overfit','smooth'],'tok':['embedding','bpe'],'qkv':['attention','scale','causal'],'heads':['multihead','mla','gqa'],'kv':['kvcache','prefix','paging'],'lin':['linattn','recurrence'],'rec':['delta','gate','ssm'],'count':['params','flops','recomp'],'scale':['scaling','chinchilla'],'moe':['moe','router','balance'],'quant':['quant','bf16','int4'],'split':['tensorparallel','dataparallel','pipeline','zeroterm'],'samp':['temp','topp','speculative'],'ent':['kl','entropy'],'sft':['sft','distill','opd'],'pg':['polgrad','advantage','reward'],'ppo':['ratio','value','gae'],'dpo':['prefs','rewardmodel','hacking'],'cot':['voting','testtime','chinfer'],'grpo':['group','verif'],'credit':['credit'],'loop':['loops','halting','latent']}
D={}
for (k,ch,name,line,c,r,need,one,f,ex,_,cs,v) in C:
    own=[t for t in T if T[t][0]==k]; mains=MAIN.get(k,own[:1]); L=[]; seen=set()
    for grp in (mains,[t for t in own if t not in mains]):      # the box's own terms first, side terms only if there's room
        Q=[list(tj[t]['uses']) for t in grp]
        while any(Q) and len(L)<5:
            for q in Q:
                while q and q[0]['paper'] in seen: q.pop(0)
                if q and len(L)<5: u=q.pop(0); seen.add(u['paper']); L.append(short(u))
    D[k]=dict(ch=ch,n=name,a=SH.get(k,name),s=line,c=c,r=r,need=need,one=one,f=f,ex=ex,use=L,cs=[CS[x] for x in cs],v=v if v in vids else None)
IDX=sorted(([tj[t]['name'],T[t][1],T[t][0],[short(u) for u in tj[t]['uses']]] for t in T),key=lambda x:x[0].lower())
css+='''
:root{--b:#8CC8E8;--g:#8CC67C;--p:#B79BE6;--k:#E88FAB;--y:#D9BE4C;--t:#5FD3C4}
#tree{min-width:980px;max-width:min(1700px,calc((100vh - 170px)*1.93))}.nosb #tg[data-m=tree] #tree{max-width:min(1800px,100%)}
@media(min-width:1180px){.on[data-m=both]{grid-template-columns:minmax(0,1fr) clamp(360px,28vw,760px)}.on[data-m=both] #tree{min-width:640px}}
.f{font-size:12.5px;font-weight:700}
#info .fx{font-family:ui-monospace,"DejaVu Sans Mono",Menlo,monospace;font-size:16px;line-height:1.6;background:#12151A;border:1px solid var(--line);border-left:4px solid var(--c);border-radius:8px;padding:12px 14px;margin-top:14px;color:#fff;overflow-wrap:anywhere}
.ex{list-style:none;margin:0;padding:0;display:grid;gap:6px;color:#D0D5DE}.ex li{padding-left:14px;border-left:2px solid #4A5261}
.use{list-style:none;margin:0;padding:0;display:grid;gap:8px}.use a{font-weight:700}.use small{display:block;font-size:14px;color:var(--mut)}
.step{display:flex;justify-content:space-between;gap:10px;margin-top:22px;padding-top:16px;border-top:1px solid var(--line)}.step .btn{padding:10px 12px;text-align:left}.step .btn:last-child{margin-left:auto;text-align:right}
.on[data-m=paper] #info.nov{display:block;max-width:860px}
section.x{margin-top:40px;padding-top:24px;border-top:1px solid var(--line);scroll-margin-top:12px}section.x>h2{font-size:22px;line-height:1.2;margin:0}section.x>p{color:var(--mut);margin-top:4px;max-width:74ch}
.tie{list-style:none;margin:16px 0 0;padding:0;display:grid;gap:14px;max-width:1100px}.tie li{display:grid;grid-template-columns:240px 1fr;gap:6px 24px}.tie b{color:var(--c)}.tie span{color:#D0D5DE}
.cs{list-style:none;margin:16px 0 0;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,330px),1fr));gap:14px 32px;max-width:1500px}.cs a{font-weight:700}.cs span{display:block;color:#D0D5DE}
#q{margin-top:14px;width:min(100%,360px);background:#171A21;border:1px solid #4A5261;border-radius:9px;color:var(--ink);font:inherit;padding:10px 12px}#q::placeholder{color:#A9B0BC}
.ix{margin:14px 0 0;display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,440px),1fr));gap:0 40px;max-width:1700px}.ix>div{padding:14px 0;border-bottom:1px solid var(--line)}.ix p{color:#D0D5DE}.ix .lk{font-weight:700;color:var(--ink);padding:2px 0}.ix .pp{font-size:14px;color:var(--mut);margin-top:4px;line-height:1.7}
@media(max-width:700px){.tie li{grid-template-columns:1fr}}
'''
E_=lambda o:json.dumps(o,ensure_ascii=False)
page='''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>The math behind AI, explained</title>
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;700&display=swap" rel="stylesheet">
<style>CSS</style></head><body>
<div class="app"><nav class="side" id="side" aria-label="Ideas by chapter"></nav>
<main><div class="top"><button class="btn" id="sb" type="button" aria-expanded="true" aria-controls="side">Hide list</button>
<div><h1>The math behind AI</h1><p class="lead">30 ideas that the papers build on, each with small numbers. A line means “you need this first”. New here? Start at 1 and go in order. The papers are in <a href="GUIDE">the guide</a>.</p></div>
<div class="modes" role="group" aria-label="Layout"><button type="button" data-m="tree" aria-pressed="true">Tree</button><button type="button" data-m="both" id="mb" aria-pressed="false" disabled>Both</button><button type="button" data-m="paper" id="mp" aria-pressed="false" disabled>Video</button></div></div>
<ul class="key" id="key"></ul>
<div id="tg" data-m="tree"><div class="scroll"><svg id="tree" viewBox="0 0 1332 690" role="group" aria-label="Map of ideas"></svg></div><aside id="info" aria-live="polite" aria-label="About the chosen idea"></aside></div>
<section class="x"><h2>How it ties together</h2><ul class="tie" id="tie"></ul></section>
<section class="x"><h2>Free Stanford courses</h2><p>Each idea also links to the lecture or notes that teach it.</p><ul class="cs" id="cs"></ul></section>
<section class="x" id="terms"><h2>Terms in the papers</h2><p>92 terms from A to Z. The paper links open the section that explains the term or uses it.</p><input id="q" type="search" placeholder="Find a term or a paper" aria-label="Find a term or a paper"><div class="ix" id="ix"></div></section>
<footer>The videos were made with AI, with a synthetic voice. The numbers in the examples are made up to be easy to follow. Not made by Stanford: the links lead to its own public pages.</footer></main></div>
<script>
{
const $=i=>document.getElementById(i),D=DATA,CH=CHAP,CSL=COURSES,IX=INDEX,DUR=DURS;
const col={b:['#17303F','#8CC8E8'],g:['#1F3A26','#8CC67C'],p:['#2F2549','#B79BE6'],k:['#43222E','#E88FAB'],y:['#3A3318','#D9BE4C'],t:['#133A38','#5FD3C4']},cc=k=>CH.find(c=>c[0]===D[k].ch)[2],ks=Object.keys(D),no=k=>ks.indexOf(k)+1;
const sec=s=>/^[0-9A-Z][0-9.]* /.test(s)?'Section '+s:s;
$('side').innerHTML=`<button class="fold" id="fold" type="button" aria-controls="side"><svg width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M8 3 3 8l5 5M13 3 8 8l5 5"/></svg><span></span></button>`+CH.map(([id,t,c])=>{const L=ks.filter(k=>D[k].ch===id);return `<div style="--c:var(--${c})"><details open><summary>${t}<span>${L.length}</span></summary>${L.map(k=>`<button type="button" class="it" data-go="${k}">${no(k)}. ${D[k].n}<span>${D[k].v?DUR[D[k].v]:''}</span></button>`).join('')}</details></div>`}).join('');
$('key').innerHTML=CH.map(([,t,c])=>`<li><i style="background:${col[c][0]};border-color:${col[c][1]}"></i>${t}</li>`).join('')+'<li><i class="l"></i>Needed first</li><li><i class="l" style="border-color:#E0A04A"></i>From another chapter</li>';
$('tie').innerHTML=CH.map(([,t,c,s])=>`<li style="--c:var(--${c})"><b>${t}</b><span>${s}</span></li>`).join('');
$('cs').innerHTML=CSL.map(([a,b,u])=>`<li><a href="${u}">${a}</a><span>${b}</span></li>`).join('');
const ix=()=>{const q=$('q').value.trim().toLowerCase(),L=IX.filter(x=>!q||(x[0]+' '+x[1]+' '+x[3].map(p=>p.v).join(' ')).toLowerCase().includes(q));$('ix').innerHTML=L.map(([n,l,b,P])=>`<div><button type="button" class="lk" data-go="${b}">${n}</button><p>${l}</p><p class="pp">${P.map(p=>`<a href="${p.u}" title="${sec(p.s)}">${p.v}</a>`).join(' · ')}</p></div>`).join('')||'<p>Nothing found. Try a shorter word.</p>'};ix();$('q').oninput=ix;
// ---- the map
const W=172,B=52,X=[24,246,468,690,912,1134],Y=r=>86+r*82,x=k=>X[D[k].c],yt=k=>Y(D[k].r),ym=k=>yt(k)+B/2,yb=k=>yt(k)+B,cx=k=>x(k)+W/2;
const dn=(a,b)=>`M${cx(a)} ${yb(a)}V${yt(b)}`,ll=(a,b)=>`M${x(a)} ${ym(a)}H${x(a)-8}V${ym(b)}H${x(b)}`,rr=(a,b)=>`M${x(a)+W} ${ym(a)}H${x(a)+W+8}V${ym(b)}H${x(b)+W}`,mid=(a,b,d)=>`M${x(a)+W} ${ym(a)}H${x(b)-d}V${ym(b)}H${x(b)}`,up=(a,b,d,l,o)=>`M${x(a)+W} ${ym(a)}H${x(a)+W+d}V${l}H${cx(b)+o}V${yt(b)}`;
const E=[dn('dot','layer'),dn('layer','soft'),dn('soft','grad'),dn('grad','opt'),dn('res','norm'),dn('tok','qkv'),dn('qkv','heads'),ll('qkv','rope'),ll('qkv','kv'),ll('qkv','lin'),dn('lin','rec'),dn('count','scale'),ll('count','moe'),ll('count','quant'),ll('count','split'),dn('samp','ent'),dn('ent','sft'),ll('samp','pg'),dn('pg','ppo'),rr('ent','dpo'),rr('pg','dpo'),dn('grpo','credit'),dn('cot','grpo'),rr('cot','loop')];
const F=[mid('dot','tok',25),mid('soft','qkv',25),mid('grad','res',25),mid('opt','over',18),up('layer','count',18,28,60),up('soft','samp',25,12,70),mid('samp','cot',25),mid('ppo','grpo',25),`M${x('res')+W} ${ym('res')}H${x('res')+W+25}V680H${cx('loop')}V${yb('loop')}`];
const fr=(a,b,r0,r1,i)=>`<rect x="${X[a]-16}" y="${Y(r0)-38}" width="${X[b]-X[a]+W+32}" height="${Y(r1)-Y(r0)+B+52}" rx="10" fill="none" stroke="#454D5B" stroke-width="1.5" stroke-dasharray="5 5"/><text class="f" x="${X[a]-6}" y="${Y(r0)-15}" fill="${col[CH[i][2]][1]}">${CH[i][1]}</text>`;
$('tree').innerHTML=fr(0,0,0,4,0)+fr(1,1,3,5,1)+fr(2,2,0,6,2)+fr(3,3,0,4,3)+fr(4,4,0,5,4)+fr(5,5,3,6,5)+E.map(d=>`<path class="e" d="${d}" fill="none" stroke="#77808E" stroke-width="1.5"/>`).join('')+F.map(d=>`<path class="e" d="${d}" fill="none" stroke="#E0A04A" stroke-width="2"/>`).join('')+ks.map(k=>`<g class="n" id="n-${k}" data-k="${k}" role="button" tabindex="0" aria-label="${no(k)}. ${D[k].n}"><rect x="${x(k)}" y="${yt(k)}" width="${W}" height="${B}" rx="6" fill="${col[cc(k)][0]}" stroke="${col[cc(k)][1]}"/><text class="a" x="${cx(k)}" y="${yt(k)+22}" text-anchor="middle">${no(k)}. ${D[k].a}</text><text class="s" x="${cx(k)}" y="${yt(k)+40}" text-anchor="middle">${D[k].s}</text></g>`).join('');
// ---- one idea
let sel=null;const nm=a=>a.length?`<div class="go">${a.map(k=>`<button type="button" data-go="${k}">${D[k].a}</button>`).join('')}</div>`:'';
const show=k=>{const o=D[k],i=no(k),b=ks.filter(j=>D[j].need.includes(k)),pv=ks[i-2],nx=ks[i];return (o.v?`<div class="vid"><button class="th" data-v="${o.v}" aria-label="Play the video: ${o.n}"><img src="${'math-thumbs/'+o.v}.jpg" alt="" loading="lazy"><span class="play">${DUR[o.v]}</span></button></div>`:'')+`<div class="tx" style="--c:var(--${cc(k)})"><p class="cat">${CH.find(c=>c[0]===o.ch)[1]}</p><h3>${i}. ${o.n}</h3><p>${o.one}</p><div class="fx">${o.f}</div><h4>With small numbers</h4><ul class="ex">${o.ex.map(e=>`<li>${e}</li>`).join('')}</ul>${o.use.length?`<h4>In our papers</h4><ul class="use">${o.use.map(u=>`<li><a href="${u.u}">${u.v} (${u.y})</a> <small>${sec(u.s)}</small></li>`).join('')}</ul>`:''}<h4>Learn more at Stanford</h4><ul class="use">${o.cs.map(([t,u,w])=>`<li><a href="${u}">${t}</a> <small>${{video:'Lecture video',slides:'Slides',notes:'Notes',pages:'Lecture pages'}[w]}</small></li>`).join('')}</ul>${o.need.length?`<h4>You need first</h4>${nm(o.need)}`:''}${b.length?`<h4>Leads to</h4>${nm(b)}`:''}<div class="step">${pv?`<button type="button" class="btn" data-go="${pv}">← ${D[pv].a}</button>`:''}${nx?`<button type="button" class="btn" data-go="${nx}">Next: ${D[nx].a} →</button>`:''}</div></div>`};
const view=m=>{$('tg').dataset.m=m;document.querySelectorAll('.modes button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.m===m))};
const pick=k=>{sel=k;const a=k?D[k].need:[];document.querySelectorAll('.e').forEach(e=>e.style.opacity=k?.18:1);
 for(const j of ks){const o=$('n-'+j),q=o.firstChild.style,i=a.includes(j),u=k&&D[j].need.includes(k);o.style.opacity=!k||j===k||i||u?1:.28;q.stroke=j===k?'#fff':i?'#E0A04A':u?'#ECEEF2':'';q.strokeWidth=j===k?3.5:i||u?2.5:'';q.strokeDasharray=u?'6 4':''}
 document.querySelectorAll('.it').forEach(b=>{const on=b.dataset.go===k;b.setAttribute('aria-current',on);if(on)b.closest('details').open=true});
 $('tg').classList.toggle('on',!!k);$('mb').disabled=$('mp').disabled=!k;$('mp').textContent=k&&!D[k].v?'Text':'Video';$('info').classList.toggle('nov',!!k&&!D[k].v);$('info').innerHTML=k?show(k):'';$('info').scrollTop=0};
const near=(p,e)=>{const r=e.getBoundingClientRect(),q=p.getBoundingClientRect();if(r.top<q.top||r.bottom>q.bottom)p.scrollTop+=r.top-q.top-q.height/2;if(r.left<q.left+20||r.right>q.right-20)p.scrollLeft+=r.left-q.left-q.width/2};
const small=()=>innerWidth<900;
const choose=(k,src)=>{if(src==='tree'&&k===sel&&$('tg').dataset.m!=='tree'){pick(null);view('tree');return}
 pick(k);if($('tg').dataset.m==='tree')view('both');near(document.querySelector('.scroll'),$('n-'+k));if(!small())near($('side'),document.querySelector(`.it[data-go="${k}"]`));
 if(innerWidth<1180)$('info').scrollIntoView({block:'start'});else if(src!=='tree'){const r=$('info').getBoundingClientRect();if(r.bottom<80||r.top<0)scrollTo(0,0)}};
const side=on=>{document.body.classList.toggle('nosb',!on);$('sb').textContent=on?'Hide list':'Show list';$('sb').setAttribute('aria-expanded',on);$('fold').setAttribute('aria-expanded',on);$('fold').setAttribute('aria-label',on?'Hide the list':'Show the list');$('fold').lastChild.textContent=on?'Hide list':'List'};
$('sb').onclick=()=>side(document.body.classList.contains('nosb'));{let keep=null;try{keep=localStorage.getItem('mlist')}catch(e){}side(!small()&&keep!=='off')}
$('fold').onclick=()=>{const on=document.body.classList.contains('nosb');side(on);try{localStorage.setItem('mlist',on?'on':'off')}catch(e){}};
document.querySelector('.modes').onclick=e=>{const b=e.target.closest('button');if(b&&!b.disabled)view(b.dataset.m)};
$('tree').addEventListener('click',e=>{const n=e.target.closest('.n');if(n)choose(n.dataset.k,'tree')});
$('tree').addEventListener('keydown',e=>{const n=e.target.closest('.n');if(n&&(e.key==='Enter'||e.key===' ')){e.preventDefault();choose(n.dataset.k,'tree')}});
$('side').addEventListener('click',e=>{const g=e.target.closest('[data-go]');if(g){if(small())side(false);choose(g.dataset.go,'side')}});
$('ix').addEventListener('click',e=>{const g=e.target.closest('[data-go]');if(g)choose(g.dataset.go,'ix')});
document.addEventListener('play',e=>document.querySelectorAll('video').forEach(v=>v!==e.target&&v.pause()),true);
$('info').addEventListener('click',e=>{const g=e.target.closest('[data-go]');if(g){choose(g.dataset.go,'info');return}
 const b=e.target.closest('button.th');if(!b)return;const d=document.createElement('div');d.className='th';const v=document.createElement('video');v.controls=true;v.playsInline=true;v.poster=b.querySelector('img').src;v.src=VSRC;v.setAttribute('aria-label',b.getAttribute('aria-label').replace('Play the video: ',''));d.append(v);b.replaceWith(d);v.focus();v.play().catch(()=>{})});
}
</script></body></html>'''
page=page.replace('CSS</style>',css+'</style>').replace('D=DATA','D='+E_(D)).replace('CH=CHAP','CH='+E_(CH)).replace('CSL=COURSES','CSL='+E_(COURSES)).replace('IX=INDEX','IX='+E_(IDX)).replace('DUR=DURS','DUR='+E_(vids))
open(H+'index.html','w').write(page.replace('GUIDE"','../ai-at-scale-guide.html"').replace('VSRC',"b.dataset.v+'.mp4'"))
B=json.load(open(H+'blobs.json')) if os.path.exists(H+'blobs.json') else {}
os.makedirs(H+'online',exist_ok=True)
open(H+'online/index.html','w').write(page.replace('GUIDE"','https://claude.ai/artifact/PEyxu7sDzRNPTXLwaye3N7"').replace('VSRC',E_(B)+"[b.dataset.v]"))
print('built',len(D),'ideas',len(IDX),'terms',len(vids),'videos')
