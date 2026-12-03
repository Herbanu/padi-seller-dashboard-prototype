import json, os, urllib.request, urllib.parse, sys

B = '/Users/herbanu.maharindro/figma-proto/seller-dashboard/'
tok = None
for line in open(os.path.expanduser('~/.hermes/.env')):
    if line.startswith('FIGMA_TOKEN'):
        tok = line.split('=', 1)[1].strip().strip('"').strip("'")
        break

ids = {
    'tick-circle': 'I35:8264;91219:1615',
    'level-reguler': 'I35:7718;4379:33794',
    'level-jawara': 'I35:8241;4379:33723',
    'info-circle': 'I35:8253;4379:33999',
}

url = ('https://api.figma.com/v1/images/JtaBKNKnXspnAMgIvWwlox?ids='
       + urllib.parse.quote(','.join(ids.values()), safe=',:;') + '&format=svg')
req = urllib.request.Request(url, headers={'X-Figma-Token': tok})
meta = json.load(urllib.request.urlopen(req))
print(json.dumps(meta)[:600])
for name, node in ids.items():
    link = meta['images'][node]
    if not link:
        print('NULL', name, node)
        continue
    data = urllib.request.urlopen(link).read()
    with open(B + 'icons/' + name + '.svg', 'wb') as fh:
        fh.write(data)
    print(name, len(data), data[:90].decode('utf8', 'ignore').replace('\n', ' '))
