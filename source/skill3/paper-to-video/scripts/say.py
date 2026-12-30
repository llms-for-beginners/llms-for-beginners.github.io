"""Turns written captions into words the voice can read. In script.py: S=build([...], {'K3':'K three'})
Pauses between sentences: write | (short, .3 s) or || (longer, .5 s) between two sentences where a new thought starts.
Sentences without a mark between them are recorded together, so they flow. The marks are not shown in the caption."""
import re
from num2words import num2words
WORDS={'GPU':'G P U','LLM':'L L M','arXiv':'archive','NVIDIA':'en vidia','CUDA':'cooda','PyTorch':'pie torch','DeepSeek':'deep seek','Qwen':'kwen','GitHub':'git hub','GeLU':'jelloo','GELU':'jelloo','ReLU':'reh loo','SwiGLU':'swig loo','LLaMA':'llama'}
SAID_AS_WORDS={'OK','US','AND','NOT','ALL'}
def say(c,own={}):
    s=c.replace('“','').replace('”','').replace('’',"'")
    for a,b in sorted({**WORDS,**own}.items(),key=lambda x:-len(x[0])): s=re.sub(r'(?<![A-Za-z])'+re.escape(a)+r'(?![A-Za-z])',b,s)
    spell=lambda w: w if w=='AI' else ' '.join('eh' if x=='A' else x for x in w)   # a lone A is read as 'uh', so AI stays whole and other As are written eh
    s=re.sub(r'\b([A-Z]{2,6})s\b',lambda m:spell(m[1])+"'s",s)   # RNNs, GPUs: the voice says a real plural only with 's
    s=re.sub(r'\b((?:[A-Z] )+[A-Z])s\b',r"\1's",s)   # the same for a plural spelled by hand: 'L S T Ms' is read 'em-ess'
    s=re.sub(r'(?<=\b[A-Z] )A\b|\bA(?= [A-Z]\b)(?! G P U| L L M)','eh',s)   # letters spelled out by hand, like 'G L A'
    s=re.sub(r"(?<=[a-z,;] )A\b(?!')|\bA(?= (?:beats|wins|or B|and B)\b)",'eh',s)   # a label: 'A beats B', 'weight A', 'moon is A 22'
    # words with two sounds, where the voice picks the wrong one: "Anna lives", "they use it", "has to read"
    for a,b in ((r'(?<!their )(?<!our )(?<!many )(?<!of )\blives\b','livz'),(r'(?<!many )(?<!its )(?<!other )(?<!the )\buses\b','yoozes'),
                (r"(?<!its )(?<!in )(?<!make )(?<!every )(?<!the )(?<!no )(?<!of )(?<!'s )(?<!good )(?<!real )\buse\b",'yooz'),(r'\bUse\b','Yooz'),
                (r'(?<=authors )estimate\b|(?<=to )estimate\b','estimayt'),(r'\balready close\b','already cloce'),(r'\b(has|have|had|get|gets) to read\b',r'\1 to reed')): s=re.sub(a,b,s)
    s=re.sub(r'\b(19|20)(\d)0s\b',lambda m:num2words(int(m[1]))+' '+num2words(int(m[2])*10)[:-1]+'ies' if m[2]!='0' else 'two thousands',s)
    s=re.sub(r'\b[A-Z]{2,6}\b',lambda m:m[0] if m[0] in SAID_AS_WORDS else spell(m[0]),s)
    s=re.sub(r'\b(19|20)(\d\d)\b',lambda m:num2words(int(m[0]),to='year').replace('-',' '),s)
    s=s.replace('%',' percent').replace('×',' times').replace('–',' to ')
    f=lambda m:num2words(float(m[0].replace(',','')) if '.' in m[0] else int(m[0].replace(',',''))).replace('-',' ').replace(',','')
    return re.sub(r'\d[\d,]*\.\d+|\d[\d,]*\d|\d',f,s)
MARKS={}   # caption -> where in the caption each group after a mark starts; cue() uses it
def clean(c):
    if '|' not in c: return c
    p=[x.strip() for x in re.split(r'\|+',c)]; o=[]; n=0
    for x in p[:-1]: n+=len(x)+1; o.append(n)
    s=' '.join(p); MARKS[s]=o; return s
def build(D,own={}): return [(k,[(clean(c),say(c,own)) if isinstance(c,str) else c for c in L]) for k,L in D]
