from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch()
    for w,h in((2560,1360),(1440,900),(390,844)):
        g=b.new_page(viewport={'width':w,'height':h}); er=[]; g.on('pageerror',lambda e:er.append(str(e))); g.route('**/fonts.g*',lambda r:r.abort()); g.goto('file:///home/stickbot/Downloads/research-videos/source/math/index.html'); g.wait_for_timeout(300)
        g.screenshot(path=f'/tmp/m{w}a.png')
        print(w,er,'width',g.evaluate('document.documentElement.scrollWidth'),g.evaluate('''()=>{const s=new Set([...document.querySelectorAll('.n')].map(n=>n.dataset.k)),bad=[];let v=new Set;for(const n of document.querySelectorAll('.n text')){const r=n.parentNode.querySelector('rect').getBBox(),t=n.getBBox();if(t.width>r.width-8)bad.push(n.textContent)}
        document.querySelectorAll('#ix [data-go]').forEach(x=>s.has(x.dataset.go)||bad.push(x.dataset.go));
        document.querySelectorAll('.it').forEach(n=>{n.click();const i=document.querySelector('#info');if(i.querySelectorAll('.use a').length<3)bad.push('few links '+n.dataset.go);i.querySelectorAll('[data-go]').forEach(x=>s.has(x.dataset.go)||bad.push(x.dataset.go));i.querySelectorAll('a').forEach(a=>/^https/.test(a.href)||bad.push(a.href));i.querySelectorAll('[data-v]').forEach(x=>v.add(x.dataset.v))});return {boxes:s.size,items:document.querySelectorAll('.it').length,terms:document.querySelectorAll('#ix>div').length,bad,videos:[...v]}}'''))
        g.reload(); g.wait_for_timeout(200)
        g.evaluate("document.querySelector('#n-grad').dispatchEvent(new MouseEvent('click',{bubbles:true}))"); g.wait_for_timeout(300); g.screenshot(path=f'/tmp/m{w}b.png')
        if g.locator('#info button.th').count(): g.locator('#info button.th').click(); g.wait_for_timeout(700); print(g.evaluate("(v=>[v.src.split('/').pop(),v.readyState,v.error&&v.error.message])(document.querySelector('#info video'))"))
        if w==1440: g.click('#mp'); g.wait_for_timeout(200); g.screenshot(path='/tmp/m1440c.png'); g.reload(); g.wait_for_timeout(200); g.screenshot(path='/tmp/m1440f.png',full_page=True)
    b.close()
