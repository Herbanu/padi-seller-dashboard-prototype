import base64
import os
import re

B = '/Users/herbanu.maharindro/figma-proto/seller-dashboard/'
order = ['p1', 'p2', 'p3', 'p4', 'p5', 'p6', 'p7', 'p10', 'p11', 'p12', 'p13', 'p13b',
         'p8', 'p9', 'c1', 'c2', 'c3', 'c4', 'c5', 'c6']

out = ''.join(open(B + f + '.html').read() for f in order)
out = out.replace('<aside class="sidebar">', '<div class="main"><aside class="sidebar">', 1)
out = out.replace('{{banner}}', 'img/banner.png').replace('{{avatar}}', 'img/avatar.png')
out += '\n' + open(B + 'j1.html').read() + open(B + 'j2.html').read() + open(B + 'j3.html').read()
out += '\n</div><!-- /shell -->\n</body>\n</html>\n'

# inline every local image reference as a data-URI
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

out, n = re.subn(r'(src|href)="((?:img|icons)/[^"]+)"', inline, out)
with open(B + 'index.html', 'w') as fh:
    fh.write(out)
missing = re.findall(r'src="(img/[^"]+)"', out)
print('inlined', n, 'missing', missing, 'size', round(len(out) / 1024), 'KB')
