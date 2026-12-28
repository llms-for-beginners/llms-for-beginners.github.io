"""Build the public website from the two pages in source/rendered.

    python3 source/tools/site.py OUT_FOLDER

OUT_FOLDER/site          index.html (the papers), core-concepts.html, covers/ and part of the videos
OUT_FOLDER/paper-videos  the other videos
One GitHub Pages site can hold 1 GB, so the videos are split over two repositories.
They must come from GitHub Pages, which labels them as video: from a GitHub release they didn't play on an iPad.
The pages in source/rendered are only read, never changed.
"""
import re, shutil, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT/'source/rendered'
PAGES = {'new-ai-at-scale.html': ('index.html', 'How big AI models are built, trained and run'),
         'new-math-behind-it.html': ('core-concepts.html', 'The math behind AI')}
HERE = r'^(math|looped|feedback)'   # these videos are in the website's own repository, the others in paper-videos
slug = lambda n: re.sub(r'[^A-Za-z0-9._-]+', '-', n)   # no spaces: GitHub changes them


def once(s, a, b):
    assert s.count(a) >= 1, f'not found, the page has changed: {a[:80]}'
    return s.replace(a, b)


def build(top):
    out, other = top/'site', top/'paper-videos'
    for d in (out/'videos', other):
        d.mkdir(parents=True, exist_ok=True)
    (out/'covers').mkdir(parents=True, exist_ok=True)
    videos = {}
    for page, (name, title) in PAGES.items():
        s = (SRC/page).read_text()
        kept = re.findall(r'"([^"]+)"', re.search(r'KEEP=\[(.*?)\]', s).group(1))
        for p in [*SRC.glob('*.mp4'), *(ROOT/f'{k}.mp4' for k in kept)]:
            if p.stem in s and 'voice-test' not in p.stem and not p.stem.startswith('test-'):
                videos[p.stem] = p
        s = re.sub(r'<title>.*?</title>', f'<title>{title}</title>', s, count=1)
        s = re.sub(r'<meta name="claude:[^>]*>\n?', '', s)
        for p, (n, _) in PAGES.items():
            s = s.replace(f'href="{p}"', f'href="{n}"')
        # covers and videos: one small helper gives the public name
        s = once(s, 'KEEP=[', "PUB=n=>n.replace(/[^A-Za-z0-9._-]+/g,'-'),KEEP=[")
        if "encodeURI('../../guide-thumbs/'" in s:
            s = once(s, "${KEEP.includes(o.v)?encodeURI('../../guide-thumbs/'+o.v)+'.jpg':encodeURI(o.v)+'-cover.png'}", "covers/${PUB(o.v)}.jpg")
        else:
            s = once(s, '${o.v}-cover.png', 'covers/${PUB(o.v)}.jpg')
        s = once(s, "vid=n=>(KEEP.includes(n)?'../../':'')+encodeURI(n)+'.mp4'", f"vid=n=>(/{HERE}/.test(n)?'videos/':'/paper-videos/')+PUB(n)+'.mp4'")
        assert '../../' not in s and 'v.src=vid(' in s, page
        (out/name).write_text(s)

    def cover(n):
        c = SRC/f'{n}-cover.png'
        c = c if c.exists() else ROOT/f'guide-thumbs/{n}.jpg'
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', c, '-vf', 'scale=1280:-2', '-q:v', '4', out/f'covers/{slug(n)}.jpg'], check=True)
    with ThreadPoolExecutor(8) as ex:
        list(ex.map(cover, videos))
    for n, p in videos.items():
        shutil.copyfile(p, (out/'videos' if re.match(HERE, n) else other)/f'{slug(n)}.mp4')
    for d in (out, other):
        (d/'.nojekyll').write_text('')
        size = sum(p.stat().st_size for p in d.rglob('*') if p.is_file() and '.git' not in p.parts)/1e6
        print(f'{d.name}: {len(list(d.rglob("*.mp4")))} videos, {size:.0f} MB in all')
        assert size < 950, 'close to the 1 GB limit of GitHub Pages: move some videos to the other repository'


build(Path(sys.argv[1]))
