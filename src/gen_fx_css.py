import glob
import os
import re
import base64

B = '/Users/herbanu.maharindro/figma-proto/seller-dashboard/'
out = []
for f in sorted(glob.glob(B + 'icons/fx_*.svg')):
    name = os.path.basename(f)[3:-4]  # strip fx_ and .svg
    data = open(f, 'rb').read()
    uri = 'data:image/svg+xml;base64,' + base64.b64encode(data).decode()
    out.append(f'.fx-{name}{{background-image:url("{uri}");background-repeat:no-repeat;background-position:center;background-size:contain}}')
css = ('.fx{display:inline-block;flex:0 0 auto;background-repeat:no-repeat;'
       'background-position:center;background-size:contain}\n' + '\n'.join(out) + '\n')
open(B + 'p13b.html', 'w').write(css)
print(len(out), 'fx icons', os.path.getsize(B + 'p13b.html') // 1024, 'KB')
