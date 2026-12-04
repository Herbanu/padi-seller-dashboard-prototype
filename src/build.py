import base64
import os
import re

B = '/Users/herbanu.maharindro/figma-proto/seller-dashboard/'

STYLE = ['p1', 'p2', 'p3', 'p4', 'p5', 'p6', 'p7', 'p10', 'p11', 'p12', 'p13', 'p13b', 'p14']
HEAD = ['p8', 'p9']

PAGES = {
    'index.html': STYLE + HEAD + ['c1', 'c2', 'c3', 'c4', 'c5', 'c6'],
    'financing.html': STYLE + ['p15'] + HEAD + ['f1', 'c6'],
}
SCRIPTS = {'index.html': ['j1', 'j2', 'j3'], 'financing.html': []}

def inline(m):
    attr, path = m.group(1), m.group(2)
    if path.startswith(('data:', 'http')):
        return m.group(0)
    full = B + path
    if not os.path.exists(full):
        return m.group(0)
    ext = path.rsplit('.', 1)[-1].lower()
    mime = {'png': 'image/png', 'jpg': 'image/jpeg', 'jpeg': 'image/jpeg',
            'svg': 'image/svg+xml', 'webp': 'image/webp'}.get(ext, 'image/png')
    b64 = base64.b64encode(open(full, 'rb').read()).decode()
    return f'{attr}="data:{mime};base64,{b64}"'

def read(n):
    return open(B + n + '.html').read()

for page, parts in PAGES.items():
    out = ''.join(read(p) for p in parts)
    out = out.replace('<aside class="sidebar">', '<div class="main"><aside class="sidebar">', 1)
    out = out.replace('{{banner}}', 'img/banner.png').replace('{{avatar}}', 'img/avatar.png')
    out += '\n' + ''.join(read(s) for s in SCRIPTS[page])
    out += '\n</div><!-- /shell -->\n</body>\n</html>\n'
    out, n = re.subn(r'(src|href)="((?:img|icons)/[^"]+)"', inline, out)
    def inline_css(m):
        path = m.group(1)
        full = B + path
        if not os.path.exists(full):
            return m.group(0)
        b64 = base64.b64encode(open(full, 'rb').read()).decode()
        return f'url("data:image/svg+xml;base64,{b64}")'
    out, n2 = re.subn(r'url\("((?:icons|img)/[^"]+)"\)', inline_css, out)
    with open(B + page, 'w') as fh:
        fh.write(out)
    missing = re.findall(r'(?:src|href)="((?:img|icons)/[^"]+)"', out)
    print(page, 'inlined', n, '+css', n2, 'missing', missing, 'size', round(len(out) / 1024), 'KB')
