# automark.py <folder> [start of a sentence that stays joined to the one before] ...   marks a pause before each new thought
import re,sys
d,join=sys.argv[1],sys.argv[2:]; f=d+'/script.py'; s=open(f).read(); assert '|' not in s,'already marked'
i=s.index('S=build('); m0=re.search(r'\n\],',s[i:]); e=i+m0.start(); a=s[i:e]; used=set()
def q(p):   # is the sentence starting at p a question?
    m=re.match(r'(?:[^".?!]|\.(?=\d)|(?<=\d)\.)*([.?!])',a[p:]); return bool(m and m[1]=='?')
def fn(m):
    n=a[m.end():m.end()+70]
    for j in join:
        if n.startswith(j): used.add(j); return m[0]
    return m[1]+(' || ' if m[1].startswith('?') or q(m.end()) else ' | ')
b=re.sub(r'([.?!]”?) (?=[A-Z“0-9])',fn,a); open(f,'w').write(s[:i]+b+s[e:])
print(d,len(re.findall(r'\|+',b)),'marks,',b.count('||'),'long; joins not found:',set(join)-used)
