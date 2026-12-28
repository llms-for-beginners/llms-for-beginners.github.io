# lens.py vN ... : captions that may need three rows
import sys,re
for v in sys.argv[1:]:
    for m in re.finditer(r'"([^"]{40,})"',open(f'/home/stickbot/Downloads/research-videos/source/math/{v}/script.py').read()):
        if len(m[1])>212: print(v,len(m[1]),m[1][:60])
