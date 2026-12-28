"""Pack finished projects so they can be changed on another computer or in another session, and prove that nothing is missing.
  python3 pack.py out.tar.gz projects_folder [project ...]      each project is a folder with script.py and scenes.py, below projects_folder
It draws three pictures of every scene and notes every file that is opened or imported. Then it packs those files, unpacks them in an empty folder and draws everything again there.
Generated files (videos, stills, voice) are left out: they are made again from the scripts. It never deletes or changes your files."""
import sys,os,subprocess,json,tarfile,tempfile,glob
H=os.path.dirname(os.path.abspath(__file__))
TRACE='''
import sys,os,json
root,home,out=sys.argv[1:4]; used=set(); os.chdir(sys.argv[4]); real=os.path.realpath
def hook(e,a):
    if e=="open" and isinstance(a[0],str) and "r" in str(a[1] or "r"): used.add(real(a[0]))
sys.addaudithook(hook); sys.dont_write_bytecode=True
sys.path[:0]=[os.getcwd(),home]
import render,scenes; from script import S
for sid,L in S:
    b,d=render.times(sid,L)
    for t in (.5,d*.5,d-.5): render.draw(sid,L,b,d,t)
for m in list(sys.modules.values()):
    f=getattr(m,"__file__",None)
    if f: used.add(real(f))
json.dump(sorted(u for u in used if os.path.isfile(u)),open(out,"w"))
'''
def trace(root,d):
    o=tempfile.mktemp('.json'); r=subprocess.run([sys.executable,'-c',TRACE,root,H,o,d],capture_output=True,text=True)
    return (json.load(open(o)),None) if r.returncode==0 else ([],(r.stderr.strip().split('\n') or ['?'])[-1])
def main():
    if len(sys.argv)<3: sys.exit(__doc__)
    out,root=os.path.abspath(sys.argv[1]),os.path.realpath(sys.argv[2]); P=sys.argv[3:] or sorted(os.path.relpath(os.path.dirname(f),root) for f in glob.glob(root+'/**/scenes.py',recursive=True) if os.path.exists(os.path.dirname(f)+'/script.py'))
    keep=set(); bad=[]; outside={}
    for p in P:
        used,e=trace(root,f'{root}/{p}')
        if e: bad.append((p,e)); continue
        for n in('script.py','scenes.py','plan.md','dur.json','palette.json'):
            if os.path.exists(f'{root}/{p}/{n}'): keep.add(f'{root}/{p}/{n}')
        for u in used:
            if u.startswith(root+'/'): keep.add(u)
            elif not u.startswith((os.path.realpath(H)+'/',os.path.realpath(sys.prefix)+'/','/usr/','/lib','/etc/','/proc/','/sys/','/dev/')) and 'site-packages' not in u and 'dist-packages' not in u and 'font' not in u.lower(): outside.setdefault(u,p)
    keep={k for k in keep if not k.endswith(('.pyc','.mp4','.wav'))}
    with tarfile.open(out,'w:gz') as t:
        for k in sorted(keep): t.add(k,os.path.relpath(k,root))
    new=tempfile.mkdtemp(prefix='pack-test-'); tarfile.open(out).extractall(new,filter='data')
    for p in P:
        if p in dict(bad): continue
        used,e=trace(new,f'{new}/{p}')
        if e: bad.append((p,'after unpacking: '+e))
        else:
            old=[u for u in used if u.startswith(root+'/')]
            if old: bad.append((p,f'still reads the old folder: {old[0]}. Use a path relative to the project instead'))
    for u,p in outside.items(): bad.append((p,'uses a file outside the folder: '+u+'. Copy it into the project'))
    print(f'{len(keep)} files from {len(P)} projects in {out}'); print('tested in',new)
    for p,e in bad: print('PROBLEM',p,'-',e)
    if bad: sys.exit(1)
    print('Every project draws all its scenes from the package alone.')
main()
