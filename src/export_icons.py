import json, os, subprocess, urllib.parse, urllib.request

BASE = '/Users/herbanu.maharindro/figma-proto/seller-dashboard/'
KEY = 'JtaBKNKnXspnAMgIvWwlox'
targets = json.load(open(BASE + 'icon_ids.json'))
os.makedirs(BASE + 'icons', exist_ok=True)

env = {}
for line in open(os.path.expanduser('~/.hermes/.env')):
    line = line.strip()
    if line and not line.startswith('#') and '=' in line:
        k, v = line.split('=', 1)
        env[k] = v.strip().strip('"').strip("'")
token = env['FIGMA_TOKEN']

ids = list(targets.values())
out = {}
for i in range(0, len(ids), 20):
    chunk = ids[i:i+20]
    q = urllib.parse.urlencode({'ids': ','.join(chunk), 'format': 'svg'})
    req = urllib.request.Request(
        f'https://api.figma.com/v1/images/{KEY}?{q}',
        headers={'X-Figma-Token': token})
    data = json.load(urllib.request.urlopen(req, timeout=60))
    out.update(data.get('images', {}))
    print('batch', i, 'err', data.get('err'))

rev = {v: k for k, v in targets.items()}
saved = {}
for node_id, url in out.items():
    if not url:
        print('NO URL', node_id, rev.get(node_id))
        continue
    name = rev.get(node_id, node_id).replace('/', '-')
    body = urllib.request.urlopen(url, timeout=60).read()
    p = BASE + f'icons/{name}.svg'
    open(p, 'wb').write(body)
    saved[name] = len(body)
print(len(saved))
for k, v in sorted(saved.items()):
    print(' ', k, v)
