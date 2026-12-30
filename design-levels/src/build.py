# Builds standalone level-1/2/3 HTML files: inlines fonts, images, brand symbols and libraries,
# so each level opens by double-click and works offline.
import base64, json, pathlib, sys
here = pathlib.Path(__file__).parent
root = here.parent.parent
pub = root / 'public'
tooling = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else None

def b64(p, mime):
    return f"data:{mime};base64," + base64.b64encode(p.read_bytes()).decode()

links = json.loads((here / 'links.json').read_text())
rep = {
    '{{FONT_FELIX}}': b64(pub / 'fonts/felix007-400.woff2', 'font/woff2'),
    '{{FONT_GVERET}}': b64(pub / 'fonts/gveret-levin-hebrew-400-normal.woff2', 'font/woff2'),
    '{{FONT_STAM}}': b64(pub / 'fonts/stam-ashkenaz-verse.woff2', 'font/woff2'),
    '{{IMG_SUIT}}': b64(pub / 'images/about-1000.webp', 'image/webp'),
    '{{IMG_TALLIT}}': b64(pub / 'images/hero-1000.webp', 'image/webp'),
    '{{IMG_OREN}}': b64(pub / 'images/oren-about.webp', 'image/webp'),
    '{{IMG_AVATAR}}': b64(pub / 'images/oren-avatar.webp', 'image/webp'),
    '{{IMG_LOGO}}': b64(pub / 'images/ra-logo.webp', 'image/webp'),
    '{{IMG_PATTERN}}': b64(pub / 'images/chat-pattern.svg', 'image/svg+xml'),
    '{{WA}}': links['wa'], '{{CREDIT}}': links['credit'], '{{WAGLYPH}}': links['waglyph'],
    '{{SYMBOLS}}': (here / 'symbols.html').read_text(),
}
if tooling:
    nm = tooling / 'node_modules'
    rep['{{LIB_GSAP}}'] = (nm / 'gsap/dist/gsap.min.js').read_text()
    rep['{{LIB_ST}}'] = (nm / 'gsap/dist/ScrollTrigger.min.js').read_text()
    rep['{{LIB_THREE}}'] = (nm / 'three/build/three.min.js').read_text()
base = (here / 'base.css').read_text()
for n in (1, 2, 3):
    tpl = here / f'level-{n}.html'
    if not tpl.exists():
        continue
    s = tpl.read_text().replace('{{BASE_CSS}}', base)
    for k, v in rep.items():
        s = s.replace(k, v)
    left = [k for k in rep if k in s] + [t for t in ('{{LIB_GSAP}}', '{{LIB_ST}}', '{{LIB_THREE}}') if t in s]
    assert not left, f'level {n}: unreplaced {left}'
    out = root / 'design-levels' / f'level-{n}.html'
    out.write_text(s)
    print('built', out.name, round(len(s) / 1024), 'KB')
