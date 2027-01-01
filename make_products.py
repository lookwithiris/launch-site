"""Makes the four product logos: first word (Montserrat Regular outlines, violet) joined to the real WithIris artwork.
Needs fonttools, brotli and svgpathtools, and the font file path as the first argument. Writes products.html."""
import re, sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from svgpathtools import parse_path
src = open('logo.svg').read()
inner = re.search(r'<svg[^>]*>(.*)</svg>', src, re.S).group(1)
big = re.search(r' d="([^"]+)"', src).group(1)
subs = [p.bbox() for p in parse_path(big).continuous_subpaths()]
W = min(subs, key=lambda b: b[0]); top, base = W[2], W[3]
f = TTFont(sys.argv[1]); gs = f.getGlyphSet(); cm = f.getBestCmap(); cap = f['OS/2'].sCapHeight
k = (base - top) / cap
print('W', W, 'cap', cap, 'scale', round(k, 4))
ITEMS = [('Look', 'Dashboards and weekly list'), ('Books', 'Monthly bookkeeping'), ('Recover', 'Bringing patients back, coming soon'), ('Tax', 'Tax filings, with planning later in 2027')]
L, T, R, H = 221, 690, 1378, 205
out = ['<svg width="0" height="0" style="position:absolute" aria-hidden="true"><symbol id="wi" viewBox="%d %d %d %d" overflow="visible">%s</symbol></svg>' % (L, T, R-L, H, inner), '<ul class="family" aria-label="Products">']
for word, what in ITEMS:
    x = 0; d = ''
    for c in word:
        g = gs[cm[ord(c)]]; p = SVGPathPen(gs, lambda v: ('%.1f' % v).rstrip('0').rstrip('.')); g.draw(TransformPen(p, (k, 0, 0, -k, x, base))); d += p.getCommands(); x += g.width * k
    x += 4  # the W in the artwork starts hard on its edge
    w = x + R - L
    out.append(f'<li><svg viewBox="0 {T} {w:.0f} {H}" role="img" aria-label="{word}WithIris"><path class="word" fill="#5B3FA6" d="{d}"/><use href="#wi" x="{x:.0f}" y="{T}" width="{R-L}" height="{H}"/></svg><span>{what}</span></li>')
out.append('</ul>')
open('products.html', 'w').write('\n'.join(out))
