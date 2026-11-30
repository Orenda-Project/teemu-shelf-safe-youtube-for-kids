#!/usr/bin/env python3
"""Design check for the Teemu Shelf mockups.

Usage (from the repo root):
  python3 docs/design/check.py            # check every mockup at every size
  python3 docs/design/check.py --render   # also write PNGs to docs/design/screens/
  python3 docs/design/check.py child-shelf-big   # only some screens

Needs: pip install playwright && playwright install chromium

Reports, per screen and size:
  overflow    the page is wider than the screen (all screens), or taller (child screens, which never scroll)
  small-text  visible text under 14 px (child text under 18 px)
  small-target tappable things under 48 px (child screens: under 64 px)
  contrast    text below 4.5:1 (3:1 for large text) on a plain background colour
  orphan      a heading whose last line is a single word
  clipped     text cut off inside its own box
Exit code is 1 when anything is reported.
"""
import sys, pathlib
from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).parent
SIZES = [(412, 915), (360, 640), (600, 960), (800, 1280), (1280, 800)]

JS = r"""
() => {
  const out = [];
  const child = document.body.classList.contains('child');
  const vw = innerWidth, vh = innerHeight;
  const de = document.documentElement;
  if (de.scrollWidth > vw + 1 || document.body.scrollWidth > vw + 1) out.push(['overflow', 'horizontal: ' + Math.max(de.scrollWidth, document.body.scrollWidth) + ' > ' + vw]);
  if (child && (de.scrollHeight > vh + 1 || document.body.scrollHeight > vh + 1)) out.push(['overflow', 'vertical on a child screen: ' + de.scrollHeight + ' > ' + vh]);
  // anything poking outside the viewport on the sides
  const label = e => (e.className && e.className.baseVal === undefined ? '.' + String(e.className).split(' ')[0] : e.tagName.toLowerCase()) + ' "' + (e.textContent || e.getAttribute('aria-label') || '').trim().slice(0, 24) + '"';
  const vis = e => { const r = e.getBoundingClientRect(); const cs = getComputedStyle(e); return r.width > 0 && r.height > 0 && cs.visibility !== 'hidden' && cs.display !== 'none'; };
  // inside a scrolling parent area, clip to it
  const inScroll = e => { let p = e.parentElement; while (p) { const o = getComputedStyle(p).overflowY; if ((o === 'auto' || o === 'scroll') && p !== document.body) return true; p = p.parentElement; } return false; };
  for (const e of document.querySelectorAll('body *')) {
    if (!vis(e) || e.closest('svg') && e.tagName !== 'svg') continue;
    const r = e.getBoundingClientRect();
    if ((r.right > vw + 1 || r.left < -1) && !inScroll(e)) { out.push(['overflow', 'sticks out sideways: ' + label(e)]); break; }
  }
  // text size
  const seen = new Set();
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  const lum = c => { const f = v => { v /= 255; return v <= .03928 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4); }; return .2126 * f(c[0]) + .7152 * f(c[1]) + .0722 * f(c[2]); };
  const parse = s => { const m = s.match(/rgba?\(([^)]+)\)/); if (!m) return null; const p = m[1].split(',').map(x => parseFloat(x)); return [p[0], p[1], p[2], p.length > 3 ? p[3] : 1]; };
  const bgOf = e => { // blend backgrounds up the tree; null if an image or gradient is in the way
    const layers = [];
    for (let p = e; p; p = p.parentElement) {
      const cs = getComputedStyle(p);
      if (cs.backgroundImage !== 'none' && !cs.backgroundImage.includes('teemu')) return null;
      const c = parse(cs.backgroundColor);
      if (c && c[3] > 0) { layers.push(c); if (c[3] >= 1) break; }
    }
    let base = [255, 255, 255];
    for (let i = layers.length - 1; i >= 0; i--) { const c = layers[i]; base = [0, 1, 2].map(k => c[k] * c[3] + base[k] * (1 - c[3])); }
    return base;
  };
  while (walker.nextNode()) {
    const t = walker.currentNode; const txt = t.textContent.trim(); if (!txt) continue;
    const e = t.parentElement; if (!vis(e) || e.closest('svg')) continue;
    const cs = getComputedStyle(e); const fs = parseFloat(cs.fontSize);
    const key = label(e); if (seen.has(key)) continue; seen.add(key);
    const min = child ? 18 : 14;
    if (fs < min - 0.01) out.push(['small-text', fs + 'px (min ' + min + '): ' + key]);
    const fg = parse(cs.color), bg = bgOf(e);
    if (fg && bg) {
      const a = fg[3]; const f = [0, 1, 2].map(k => fg[k] * a + bg[k] * (1 - a));
      const L1 = lum(f), L2 = lum(bg); const ratio = (Math.max(L1, L2) + .05) / (Math.min(L1, L2) + .05);
      const large = fs >= 24 || (fs >= 18.66 && parseInt(cs.fontWeight) >= 700);
      if (ratio < (large ? 3 : 4.5)) out.push(['contrast', ratio.toFixed(2) + ':1 ' + (large ? '(large) ' : '') + key]);
    }
    // clipped text
    if (e.scrollWidth > e.clientWidth + 1 && cs.overflow !== 'visible' && cs.textOverflow !== 'ellipsis' && e.clientWidth > 0) out.push(['clipped', key]);
  }
  // targets
  const min = child ? 64 : 48;
  for (const e of document.querySelectorAll('a[href],button,input,select,textarea,[role=button],[role=radio],[role=switch],[tabindex]')) {
    if (!vis(e)) continue;
    const r = e.getBoundingClientRect();
    if (r.width < min - 0.5 || r.height < min - 0.5) {
      // inline text links inside a sentence are exempt only if they are a block of 48 high; we do not exempt anything
      out.push(['small-target', Math.round(r.width) + 'x' + Math.round(r.height) + ' (min ' + min + '): ' + label(e)]);
    }
  }
  // single word on the last line of a heading
  for (const h of document.querySelectorAll('h1,h2,.h1,.h2,.ttl,.t,.nm')) {
    if (!vis(h)) continue;
    const cs0 = getComputedStyle(h); const lh = parseFloat(cs0.lineHeight) || parseFloat(cs0.fontSize) * 1.3;
    const cen = []; const w = document.createTreeWalker(h, NodeFilter.SHOW_TEXT);
    while (w.nextNode()) { const n = w.currentNode; const re = /\S+/g; let m; while ((m = re.exec(n.textContent))) { const rg = document.createRange(); rg.setStart(n, m.index); rg.setEnd(n, m.index + m[0].length); const rr = rg.getClientRects()[0]; if (rr) cen.push((rr.top + rr.bottom) / 2); } }
    if (cen.length < 3) continue;
    const base = cen[0]; const lineOf = c => Math.round((c - base) / lh);
    const lines = cen.map(lineOf); const last = Math.max(...lines);
    if (last >= 1 && lines.filter(l => l === last).length === 1) out.push(['orphan', 'last line is one word: ' + label(h)]);
  }
  return out;
}
"""

def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    render = '--render' in sys.argv
    files = sorted((HERE / 'mockups').glob('*.html'))
    if args:
        files = [f for f in files if f.stem in args]
    (HERE / 'screens').mkdir(exist_ok=True)
    total = 0; checked = 0
    with sync_playwright() as p:
        try:
            b = p.chromium.launch()
        except Exception:
            b = p.chromium.launch(channel='chrome')  # fall back to installed Google Chrome
        for f in files:
            for (w, h) in SIZES:
                pg = b.new_page(viewport={'width': w, 'height': h}, reduced_motion='reduce')  # settled frame: animations are off
                pg.goto(f.resolve().as_uri()); pg.wait_for_load_state('networkidle'); pg.evaluate('document.fonts.ready')
                pg.wait_for_timeout(150)
                res = pg.evaluate(JS); checked += 1
                if render: pg.screenshot(path=str(HERE / 'screens' / f'{f.stem}-{w}x{h}.png'))
                for kind, msg in res:
                    total += 1; print(f'{f.stem} {w}x{h}  {kind:12s} {msg}')
                pg.close()
        b.close()
    print(f'\nchecked {checked} screen/size pairs ({len(files)} screens x {len(SIZES)} sizes); {total} finding(s)')
    sys.exit(1 if total else 0)

main()
