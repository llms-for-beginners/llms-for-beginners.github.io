# the first LLaMA paper: one box in the main tree, first card in "Model families"
CITES=['awq','dpo','t5','ds','t7','t3','t4','mega','vllm','interplay']
h=open('index.html').read()
def r(a,b,n=1):
    global h; assert h.count(a)==n,(a[:80],h.count(a)); h=h.replace(a,b)
r(" ['Kimi K3',2026,"," ['LLaMA',2023,'Meta’s open models with 7 to 65 billion parameters. Trained longer, and only on public text, the 13 billion one beats GPT-3 on most tests at under a tenth of the size.',{k:'llama',s:NV('LLaMA'),u:ax('2302.13971')}],\n ['Kimi K3',2026,")
r("vllm:['vLLM','paged memory',7,6,'r'],","llama:['LLaMA','small, more text',6,6,'d'],vllm:['vLLM','paged memory',7,6,'r'],")
# citations, read from each paper's reference list
import re
r("m19:['tf'],","llama:['tf','m19'],m19:['tf'],")
for k in CITES:
    m=re.search(r"(?<=[{,\s])"+k+r":\[(?='[a-z0-9]+'[\],])",h[h.index('const C={'):h.index('const S={')]); assert m,k
    i=h.index('const C={')+m.end(); h=h[:i]+"'llama',"+h[i:]
# lines: from the Transformer over the top; to vLLM. The line from vLLM to Tulu 3 goes around the new box
r("dn('gptq','awq'),dn('vllm','sgl')","`M${cx('tf')} ${yt('tf')}V${yt('tf')-14}H${cx('llama')}V${yt('llama')}`,dn('gptq','awq'),dn('vllm','sgl')")
r("`M${X[7]} ${ym('vllm')}H${cx('tulu')}V${yt('tulu')}`","`M${X[7]} ${yt('vllm')+38}H${X[7]-12}V${ym('sgl')}H${cx('tulu')}V${yt('tulu')}`,`M${X[6]+W} ${ym('llama')-6}H${X[7]}`")
open('index.html','w').write(h)
