/* Scrolls Gaurav's post in time with our narration and outlines what is being explained.
   Use it only after he has agreed to a video of his post.

   1. Open https://x.com/gauravisnotme/status/2135783379501240609 in Chrome. Zoom in (Ctrl and +) until the text is easy to read.
   2. Press F12, open "Console", paste this whole file and press Enter. If Chrome refuses, type: allow pasting
   3. Close the F12 panel. Choose rl-post-training-narration.mp3 in the small box, start your screen recorder, press Start.
   Press Esc to stop early. Nothing is saved or sent anywhere. */
(() => {
  // [second in the narration, first words of the passage or figure caption]
  const STEPS = [
    [0, null], [14.6, 'At a 10,000'], [29, '1. RL on a'], [38.7, 'So what do Reward'], [46.5, 'Figure 2.'],
    [71.5, '2. RLHF'], [79.7, 'Figure 3.'], [90.4, 'Now that we have the generation'], [135.9, 'ratio is how much'], [155.9, 'clamp and min'],
    [164.9, 'Figure 4.'], [170.2, 'Scaling Limitations'], [177.9, '3. DPO'], [187.8, 'Given a prompt and two'], [200.9, 'Figure 5.'],
    [244.4, 'One limitation of offline'], [252.3, '4.1 '], [265.3, '4.2 '], [286, 'The group mean is'], [302.7, 'Figure 6.'],
    [311, 'adv computes'], [321.5, '5.1 '], [343.4, '5.2 '], [363, 'The authors observed'], [378.6, '5.3 '], [387.1, 'Figure 7.'],
    [443.5, 'Figure 8.'], [461.4, '6.2 '], [481.4, 'Recall that CISPO'], [486.6, '6.3 '], [491.7, '1. Trajectory'], [498, '2. Bringing back'],
    [505, 'Figure 9.'], [511.7, '7. How Kimi'], [519.8, 'Figure 10.'], [529.3, '7.2 '], [538, 'Policy optimization'], [551, 'Regularization.'],
    [562, '7.3 '], [571.3, 'Figure 11.'], [592.2, '8. So what'], [639.5, null]
  ];
  const root = document.querySelector('[data-testid="twitterArticleReadView"]') || document.querySelector('article');
  if (!root) { alert('Open the post first, then run this again.'); return; }
  document.getElementById('nsBox')?.remove(); document.getElementById('nsRing')?.remove();

  const block = n => { let e = n.parentElement; while (e !== root && getComputedStyle(e).display.startsWith('inline')) e = e.parentElement; return e; };
  function find(key) {
    const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT); let n, prevImg = null;
    while ((n = w.nextNode())) {
      // a phrase can be split over several pieces (bold, code), so compare with the whole paragraph too
      const own = n.textContent.trimStart(), b = own ? block(n) : null;
      if (b && (own.startsWith(key) || (b.textContent.length < 3000 && b.textContent.trimStart().startsWith(key)))) {
        if (!key.startsWith('Figure')) return b;
        const top = b.getBoundingClientRect().top;
        for (const i of root.querySelectorAll('img')) if (i.clientWidth > 300 && i.getBoundingClientRect().top < top) prevImg = i;
        return prevImg || b;
      }
    }
    return null;
  }
  const T = STEPS.map(([t, k]) => ({ t, k, el: k ? find(k) : null }));
  const missing = T.filter(s => s.k && !s.el).map(s => s.k);

  const ring = document.createElement('div'); ring.id = 'nsRing';
  Object.assign(ring.style, { position: 'fixed', border: '4px solid #EBC23A', borderRadius: '12px', boxShadow: '0 0 0 9999px rgba(0,0,0,.12)', pointerEvents: 'none', zIndex: 99998, opacity: 0, transition: 'opacity .4s' });
  document.body.append(ring);

  const maxY = () => document.documentElement.scrollHeight - innerHeight;
  function target(s, first) {
    if (!s.el) return first ? 0 : null;
    const r = s.el.getBoundingClientRect(), y = r.top + scrollY;
    return Math.max(0, Math.min(maxY(), r.height > 200 ? y - Math.max(70, (innerHeight - r.height) / 2) : y - innerHeight * .28));
  }
  const ease = u => (u = Math.max(0, Math.min(1, u)), u * u * (3 - 2 * u));
  function show(t) {
    let k = 0; while (k < T.length - 2 && t >= T[k + 1].t) k++;
    const a = T[k], b = T[k + 1], ya = target(a, true), yb = target(b, false) ?? ya, move = Math.min((b.t - a.t) * .6, 9);
    scrollTo({ top: ya + (yb - ya) * ease((t - (b.t - move)) / move), behavior: 'instant' });
    if (a.el && t < b.t - move * .55) {
      const r = a.el.getBoundingClientRect();
      Object.assign(ring.style, { left: r.left - 12 + 'px', top: r.top - 10 + 'px', width: r.width + 16 + 'px', height: r.height + 12 + 'px', opacity: 1 });
    } else ring.style.opacity = 0;
  }

  const box = document.createElement('div'); box.id = 'nsBox';
  Object.assign(box.style, { position: 'fixed', right: '20px', bottom: '20px', zIndex: 99999, background: '#15202B', color: '#fff', padding: '16px', borderRadius: '12px', font: '16px sans-serif', width: '300px' });
  const label = document.createElement('div'); label.textContent = 'Choose the narration file:'; label.style.marginBottom = '8px';
  const file = document.createElement('input'); file.type = 'file'; file.accept = 'audio/*'; file.style.width = '100%';
  const go = document.createElement('button'); go.textContent = 'Start'; go.disabled = true; Object.assign(go.style, { marginTop: '12px', padding: '8px 20px', font: 'bold 16px sans-serif' });
  box.append(label, file, go);
  if (missing.length) { const m = document.createElement('div'); m.style.marginTop = '8px'; m.textContent = 'Not found in the post: ' + missing.join(', '); box.append(m); }
  document.body.append(box);

  const ctx = new AudioContext(); let sound = null;
  file.onchange = async () => {
    if (!file.files[0]) return;
    label.textContent = 'Loading…';
    try { sound = await ctx.decodeAudioData(await file.files[0].arrayBuffer()); label.textContent = 'Ready. Start your recorder, then press Start.'; go.disabled = false; }
    catch { label.textContent = 'This file could not be played. Choose the .mp3 file.'; }
  };
  go.onclick = async () => {
    await ctx.resume(); box.remove(); scrollTo({ top: 0, behavior: 'instant' });
    const s = ctx.createBufferSource(); s.buffer = sound; s.connect(ctx.destination);
    const t0 = ctx.currentTime + 3; s.start(t0); let on = true;
    const stop = () => { if (!on) return; on = false; try { s.stop(); } catch {} ring.remove(); removeEventListener('keydown', esc); };
    const esc = e => { if (e.key === 'Escape') stop(); };
    addEventListener('keydown', esc); s.onended = stop;
    (function tick() { if (!on) return; show(Math.max(0, ctx.currentTime - t0)); requestAnimationFrame(tick); })();
  };
  window.nsShow = show; window.nsSteps = T;   // for a quick look at one moment: nsShow(302)
  return missing.length ? 'Not found: ' + missing.join(', ') : 'Ready';
})();
