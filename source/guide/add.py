import re,json,subprocess,glob,os
s=open('index.html').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
D=json.loads(re.search(r'/\*DUR\*/(\{.*?\})',s)[1])
for f in glob.glob('*.mp4'):
    k=f[:-4]
    if k in D: continue
    t=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f])); D[k]=f'{int(t//60)}:{int(t%60):02d}'
    cv={'kimi-k3-preview':'../k3prev/kimi-k3-preview-cover.png','looped-wsp-explained':'../lwsp/full/looped-wsp-explained-cover.png','mopd-explained':'../mopd/full/mopd-explained-cover.png'}.get(k)
    subprocess.run(['ffmpeg','-v','error','-y']+([] if cv else ['-ss','3'])+['-i',cv or f,'-frames:v','1','-vf','scale=960:-2','-q:v','3',f'guide-thumbs/{k}.jpg'],check=True)
s=re.sub(r'/\*DUR\*/\{.*?\}',lambda m:'/*DUR*/'+json.dumps(D),s)
# ---- page groups
i=s.index("const DUR=/*DUR*/"); s=s[:i]+"""const NV=x=>`<rect width="320" height="180" fill="#1B1F27"/><text x="160" y="84" fill="#ECEEF2" font-size="20" font-weight="700" text-anchor="middle">${x}</text><text x="160" y="112" fill="#A9B0BC" font-size="14" text-anchor="middle">Paper only, no video yet</text>`;
D.splice(0,0,['attention','Attention and memory','How does a model remember what it has read? The Transformer looks back at every word. The papers after it look for a cheaper way that forgets less.',[
 ['The Transformer',2017,'The paper behind today’s language models. It drops older designs and relies only on attention, where each word looks at the others.',{k:'tf',s:NV('Attention Is All You Need'),u:ax('1706.03762')}],
 ['Transformers are RNNs',2020,'Rewrites attention so the model keeps a running memory, instead of looking back at every word.',{v:'1-transformers-are-rnns-explained',u:ax('2006.16236')}],
 ['Fast weight programmers',2021,'Shows that this running memory fills up, and adds a rule for correcting what is already stored.',{v:'2-fast-weight-programmers-explained',u:ax('2102.11174')}],
 ['Mamba',2023,'Learns what to keep and what to forget as it reads, one word at a time.',{v:'3-mamba-explained',u:ax('2312.00752')}],
 ['Mamba-2',2024,'Shows that Transformers and Mamba-style models are close relatives, and uses that to make Mamba faster.',{v:'4-mamba-2-explained',u:ax('2405.21060')}],
 ['DeltaNet in parallel',2024,'Makes the “correct what is stored” rule fast enough to train on modern graphics cards.',{v:'5-deltanet-parallel-explained',u:ax('2406.06484')}],
 ['Gated Delta Networks',2024,'Combines two skills: clearing the memory quickly, and correcting one fact at a time.',{v:'6-gated-delta-networks-explained',u:ax('2412.06464')}],
 ['Kimi Linear',2025,'Mixes a cheap running memory with a few layers of full attention. The authors report it beats full attention in fair tests.',{v:'7-kimi-linear-explained',u:ax('2510.26692')}],
 ['Conditional memory',2026,'Gives the model a lookup table for common knowledge, so it doesn’t have to work it out each time.',{v:'10-Conditional Memory via Scalable Lookup',u:ax('2601.07372')}],
 ['What attention recalls',2026,'In mixed models, attention finds the exact facts. The running memory shapes the language and the style.',{v:'9-attention-recalls-recurrence-controls-explained',u:ax('2609.04434')}]]]);
D.splice(2,0,['looped','Looped models','Instead of adding more layers, these models run the same layers several times.',[
 ['Looped Transformers',2026,'A survey of language models that reuse their layers: how they’re built, trained and run, and when it pays off.',{v:'looped-transformers-paper-explained',u:ax('2611.35712')}],
 ['Looped ConvNeXt',2026,'Do looped vision models need attention? In these tests, simple local filters did better at the same size.',{v:'looped-convnext-paper-explained',u:ax('2612.37755')}],
 ['Looped weight-space programming',2026,'A language model writes the weights of a tiny Transformer by hand. Run in a loop, it solves mazes without any training.',{v:'looped-wsp-explained',u:ax('2612.41432')}]]],
['recent','Recent open models','What whole models look like once these ideas are put together.',[
 ['Qwen3.8-Next design',2026,'Why the Qwen team picked each part of a new model, judged by quality, cost and stable training.',{v:'8-qwen3.8-next-design-explained',u:ax('2608.30320')}],
 ['Kimi K3',2026,'A one-minute preview of an open model made for jobs that take hours.',{v:'kimi-k3-preview',u:ax('2607.24653')}],
 ['Three models compared','Comparison','Nemotron, Qwen4 and Muse Glimmer are about the same size. Each remembers a long conversation differently.',{v:'nemotron-qwen4-glimmer-compared',u:ax('2512.20848'),l:'Nemotron’s report'}]]]);
D.find(g=>g[0]=='better')[3].push(['Three experts, one student',2026,'Together AI trains three copies of a model on one skill each, then teaches all three skills to a single student.',{v:'mopd-explained',u:'https://x.com/togethercompute/status/2136182121563623635'}]);
const lk=(o,y)=>o.l||(o.u.includes('x.com')?'Read the article':typeof y=='number'?'Read the paper':'NVIDIA’s page');
const th=(n,o)=>o.v?`<button class="th" data-v="${o.v}" aria-label="Play the video: ${n}"><img src="${encodeURI('guide-thumbs/'+o.v)}.jpg" alt="" loading="lazy"><span class="play">${DUR[o.v]||'Play'}</span></button>`:`<div class="th"><svg viewBox="0 0 320 180" aria-hidden="true">${o.s}</svg></div>`;
"""+s[i:]
i=s.index("${o.v?`<button class=\"th\""); j=s.index("<h3>${n}<small>${y}</small></h3><p>${d}</p><p class=\"ln\">",i); s=s[:i]+"${th(n,o)}"+s[j:]
r("${o.u.includes('x.com')?'Read the article':typeof y=='number'?'Read the paper':'NVIDIA’s page'}</a>${o.v?'':'<span class=\"soon\">Video coming</span>'}</p>","${lk(o,y)}</a></p>")
r("v.src=b.dataset.v+'.mp4'","v.src=encodeURI(b.dataset.v)+'.mp4'")
# map
r('<a href="#experts">Mixture of experts<span>3 videos</span></a>','<a href="#attention">Attention and memory<span>9 videos</span></a><a href="#experts">Mixture of experts<span>3 videos</span></a><a href="#looped">Looped models<span>3 videos</span></a><a href="#recent">Recent open models<span>3 videos</span></a>')
m=re.search(r'Learning from feedback<span[^>]*>1 video</span>',s); s=s.replace(m[0],m[0].replace('1 video','2 videos'))
r("most in two to five minutes","most in two to eight minutes"); r("into seven topics","into eleven topics")
# ---- tree
i=s.index("const RY=["); j=s.index("$('tree').innerHTML=")
s=s[:i]+"""const RY=Array.from({length:15},(_,i)=>28+i*64),X=Array.from({length:7},(_,i)=>58+i*142),W=126,K={d:['#17303F','#8CC8E8'],t:['#2F2549','#A283D6'],r:['#1F3A26','#7DB56E'],q:['#43222E','#E88FAB']};
const Q={tf:['Transformer','attention only',1,0,'d'],moe:['Mixture of experts','first at scale',3,0,'d'],m19:['Megatron 2019','splits each layer',1,1,'t'],zero:['ZeRO','no spare copies',1,2,'t'],t1:['Linear attention','running memory',5,3,'d'],sw:['Switch','one expert each',3,4,'d'],m21:['Megatron 2021','3 ways to split',2,4,'t'],t2:['Fast weights','corrects itself',5,4,'d'],gptq:['GPTQ','fixes its rounding',4,5,'q'],awq:['AWQ','protects 1%',4,6,'q'],t3:['Mamba','picks what to keep',6,6,'d'],vllm:['vLLM','paged memory',0,6,'r'],sgl:['SGLang','reuses text',0,7,'r'],ds:['DeepSeekMoE','smaller experts',3,8,'d'],mega:['MegaScale','12,288 cards',2,8,'t'],tt:['TorchTitan','plain PyTorch',1,8,'t'],t4:['Mamba-2','faster Mamba',6,8,'d'],t5:['DeltaNet','trains in parallel',5,8,'d'],t6:['Gated DeltaNet','clears and corrects',5,9,'d'],muon:['Muon','better optimizer',1,10,'t'],v3:['DeepSeek-V3','fits the hardware',3,10,'t'],t7:['Kimi Linear','mixed memory',5,10,'d'],clu:['Cluster-optimal','how sparse to go',3,11,'t'],tri:['Trial-and-error','predicts speed',2,11,'t'],t10:['Lookup memory','a knowledge table',4,11,'d'],k3:['Kimi K3','hours-long jobs',5,11,'d'],cmp:['3 models','compared',6,11,'d'],t8:['Qwen3.8-Next','design choices',6,12,'d'],t9:['Who recalls what','in mixed models',6,13,'d'],lt:['Looped survey','reused layers',1,13,'d'],lc:['Looped ConvNeXt','vision, no attention',2,13,'d'],wsp:['Written weights','no training',3,13,'d'],rl:['RL post-training','learns from scores',5,14,'t'],mopd:['Three experts','one student',4,14,'t'],trt:['TensorRT','for one exact chip',0,10,'r'],trl:['TensorRT LLM','serves models',0,11,'r'],edge:['Edge-LLM','on a robot',0,12,'r']};
const C={m19:['tf'],zero:['m19'],sw:['tf','moe','zero','m19'],m21:['tf','sw','zero','m19'],gptq:['tf'],awq:['tf','gptq'],vllm:['tf','m19'],sgl:['tf','m19','awq','vllm'],ds:['tf','moe','sw','zero','m19','m21'],mega:['t1','zero','m19','m21','gptq'],tt:['zero','m21'],muon:['zero','m19'],v3:['t4','ds','mega','gptq','awq'],clu:['moe','sw','ds','m19','mega','tt'],tri:['sw','m19','m21'],
 t1:['tf'],t2:['tf','t1'],t3:['tf','t1','t2'],t4:['tf','m19','t1','t2','t3'],t5:['tf','t1','t2','t3','t4'],t6:['t1','t2','t3','t4','t5'],t7:['tf','t1','t2','t3','t4','t5','t6','muon'],t10:['tf','moe','sw','ds','vllm','muon'],k3:['tf','sw','m21','zero','t1','t2','t4','t5','t6','t7','ds','muon'],t8:['tf','m19','t2','t6','muon','t10'],t9:['t1','t2','t3','t4','t6'],lt:['tf','vllm'],rl:['k3']};
const S={lt:['lc','wsp'],lc:['lt','wsp'],wsp:['lt','lc'],mopd:['rl'],rl:['mopd'],cmp:['t4','t6','t8'],trt:['trl','edge'],trl:['vllm','sgl','trt','edge'],edge:['trt','trl']};
const cx=k=>X[Q[k][2]]+W/2,yt=k=>RY[Q[k][3]],yb=k=>yt(k)+48,ym=k=>yt(k)+24,dn=(a,b)=>`M${cx(a)} ${yb(a)}V${yt(b)}`,gl=(a,b)=>`M${X[Q[a][2]]} ${yt(a)+34}H${X[Q[a][2]]-8}V${ym(b)}H${X[Q[b][2]]}`,ov=(a,b)=>`M${X[Q[a][2]]+(cx(b)>cx(a)?W:0)} ${yt(a)+14}H${cx(b)}V${yt(b)}`;
const E=[dn('tf','m19'),`M${cx('tf')} ${yt('tf')}V10H${cx('t1')}V${yt('t1')}`,`M${cx('gptq')} 10V${yt('gptq')}`,dn('m19','zero'),dn('moe','sw'),ov('m19','vllm'),ov('m19','m21'),dn('gptq','awq'),dn('zero','tt'),dn('vllm','sgl'),gl('zero','muon'),dn('m21','mega'),gl('m21','tri'),dn('sw','ds'),dn('ds','v3'),`M${X[3]+W} ${yt('ds')+36}H${X[3]+W+8}V${ym('clu')}H${X[3]+W}`,ov('ds','t10'),dn('t1','t2'),ov('t1','t3'),dn('t3','t4'),dn('t2','t5'),dn('t5','t6'),dn('t6','t7'),dn('t7','k3'),`M${X[5]+W} ${ym('t6')}H${X[6]-8}V${ym('t9')}H${X[6]}M${X[6]-8} ${ym('t8')}H${X[6]}`,dn('k3','rl')];
const E2=[dn('t4','cmp'),`M${X[1]+W} ${ym('lt')}H${X[2]}M${X[2]+W} ${ym('lc')}H${X[3]}`,`M${X[4]+W} ${ym('rl')}H${X[5]}`,dn('trt','trl'),dn('trl','edge')];
"""+s[j:]
r("[['2017',0],['2019',1],['2021',3],['2022',4],['2023',5],['2024',7],['2025',8],['2026',9]].map(([y,i])=>`<text class=\"yr\" x=\"8\"","[['2017',0],['2019',1],['2020',3],['2021',4],['2022',5],['2023',6],['2024',8],['2025',10],['2026',11]].map(([y,i])=>`<text class=\"yr\" x=\"4\"")
r("stroke-width=\"1.5\"/>`).join('')+Object","stroke-width=\"1.5\"/>`).join('')+E2.map(d=>`<path class=\"e\" d=\"${d}\" fill=\"none\" stroke=\"${M}\" stroke-width=\"2\" stroke-dasharray=\"2 5\"/>`).join('')+`<rect x=\"${X[0]-7}\" y=\"${RY[10]-30}\" width=\"${W+14}\" height=\"214\" rx=\"9\" fill=\"none\" stroke=\"#4A5261\" stroke-dasharray=\"5 5\"/><text class=\"s\" x=\"${X[0]+W/2}\" y=\"${RY[10]-11}\" text-anchor=\"middle\" fill=\"#A9B0BC\">NVIDIA tools, no paper</text>`+Object")
r('width="128" height="48" rx="6"','width="${W}" height="48" rx="6"'); s=s.replace("${X[c]+64}","${X[c]+W/2}")
r("tri:'together2'};","tri:'together2',t1:'1',t2:'2',t3:'3',t4:'4',t5:'5',t6:'6',t7:'7',t8:'8',t9:'9',t10:'10',lt:'looped-transformers',lc:'looped-convnext',wsp:'looped-wsp',k3:'kimi-k3',cmp:'nemotron',rl:'better1',mopd:'mopd',trt:'robot1',trl:'run3',edge:'robot2'};")
r("find(c=>c[3].v&&c[3].v.startsWith(V[k]+'-'))","find(c=>c[3].k===k||c[3].v&&c[3].v.startsWith(V[k]+'-'))")
i=s.index("return `<button class=\"th\" data-v=\"${o.v}\" aria-label=\"Play the video: ${n}\"><img src=\"guide-thumbs/${o.v}.jpg\" alt=\"\"><span"); j=s.index("};",s.index("Used by</h4>",i)); s=s[:i]+"const e=S[sel]||[],q=C[sel]||b.length;return `<div class=\"vid\">${th(n,o)}</div><div><h3>${n}<small>${y}</small></h3><p>${d}</p><p><a href=\"${o.u}\">${lk(o,y)}</a></p>${q?`<h4><i></i>Builds on</h4>${nm(a)}<h4><i class=\"u\"></i>Used by</h4>${nm(b)}`:''}${e.length?`<h4><i class=\"t\"></i>Same topic</h4>${nm(e)}`:''}</div>`"+s[j:]
r("i=a.includes(j),u=b.includes(j);","i=a.includes(j),u=b.includes(j),z=sel&&(S[sel]||[]).includes(j);"); r("j===sel||i||u?1:.2","j===sel||i||u||z?1:.2")
r("q.stroke=i?O:u?'#ECEEF2':'';","q.stroke=i?O:u?'#ECEEF2':z?'#A9B0BC':'';"); r("q.strokeDasharray=u?'6 4':''","q.strokeDasharray=u?'6 4':z?'2 4':''")
# view modes
r("const choose=k=>{pick(k);","""const view=m=>{$('tg').dataset.m=m;document.querySelectorAll('[data-m][type=button]').forEach(x=>x.setAttribute('aria-pressed',x.dataset.m===m))};
document.querySelector('.modes').addEventListener('click',e=>{const x=e.target.closest('button');if(x&&!x.disabled)view(x.dataset.m)});
const choose=k=>{pick(k);$('mp').disabled=!sel;if($('tg').dataset.m!=='both'&&($('tg').dataset.m==='tree'&&sel||!sel))view('both');""")
r("$('n-'+g.dataset.go).focus({preventScroll:true})","if($('tg').dataset.m!=='paper')$('n-'+g.dataset.go).focus({preventScroll:true})")
r('<div class="tg"><div class="scroll">','<div class="modes" role="group" aria-label="Layout"><button type="button" data-m="tree" aria-pressed="false">Tree only</button><button type="button" data-m="both" aria-pressed="true">Side by side</button><button type="button" data-m="paper" id="mp" aria-pressed="false" disabled>Paper only</button></div><div class="tg" id="tg" data-m="both"><div class="scroll">')
r('viewBox="0 0 800 692"','viewBox="0 0 1044 982"')
r("@media(min-width:1180px){.tg{grid-template-columns:minmax(688px,1.45fr) minmax(0,1fr);gap:40px}#info{position:sticky;top:20px;align-self:start}}","""@media(min-width:1380px){.tg[data-m=both]{grid-template-columns:minmax(0,1.85fr) minmax(0,1fr);gap:32px}.tg[data-m=both] #info{position:sticky;top:20px;align-self:start}}
.tg[data-m=tree] #info,.tg[data-m=paper]>.scroll{display:none}
@media(min-width:900px){.tg[data-m=paper] #info{display:grid;grid-template-columns:minmax(0,1.9fr) minmax(0,1fr);gap:32px;align-items:start}.tg[data-m=paper] #info h3{margin-top:0}}
.modes{display:inline-flex;flex-wrap:wrap;margin-top:22px;border:1px solid #4A5261;border-radius:9px;overflow:hidden}.modes button{font:500 15px/1.2 Inter,system-ui,sans-serif;color:var(--ink);background:none;border:0;padding:12px 16px;cursor:pointer}.modes button+button{border-left:1px solid #4A5261}.modes button:hover{background:#ffffff14}.modes button[aria-pressed=true]{background:var(--ink);color:#12151A}.modes button:disabled{color:#7C8492;cursor:default;background:none}.modes button:focus-visible{outline-offset:-4px}""")
r("min-width:680px;height:auto","min-width:880px;height:auto"); r("innerWidth<1180","innerWidth<1380")
r("#info h4 i.u{border-top:3px dashed var(--ink)}","#info h4 i.u{border-top:3px dashed var(--ink)}#info h4 i.t{border-top:3px dotted #A9B0BC}"); r("#info .th+h3{margin-top:18px}","")
r("The closest parent is a judgment.","The closest parent is a judgment. Dotted lines join videos on the same topic that don’t cite each other. The RL article isn’t a paper: its line to Kimi K3 means that it covers that model.")
r("Pick a paper to see its video, a short description, and the papers it’s linked to.</p>","Pick one to see its video and a short description. Dotted lines mean the same topic, not a citation.</p>")
open('index.html','w').write(s)
