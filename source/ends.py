# one sheet with the last picture of every scene (and an earlier one for scenes named on the command line)
import glob,re,sys
from PIL import Image
F={}
for f in glob.glob('still/*.png'):
    m=re.search(r'/(\w+)_([\d.]+)\.png',f); F.setdefault(m[1],[]).append((float(m[2]),f))
P=[]
for s in sorted(F):
    L=sorted(F[s])
    if s in sys.argv: P.append(L[int(len(L)*.45)][1])
    P.append(L[-1][1])
for k in range(0,len(P),12):
    im=Image.new('RGB',(1950,1476))
    for i,p in enumerate(P[k:k+12]): im.paste(Image.open(p).convert('RGB').resize((648,365),Image.LANCZOS),((i%3)*651,(i//3)*369))
    im.save(f'e{k//12}.jpg',quality=90)
print(len(P))
