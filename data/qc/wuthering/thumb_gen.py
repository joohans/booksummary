import base64,json,urllib.request
B="period drama film still, realistic photography, dramatic but bright daylight, clearly readable shapes at small size. Everything is on the RIGHT THIRD of the picture, the LEFT 60% is empty smooth pale stormy sky over a low dark moor horizon. "
P=["Close-up head and shoulders of a tall man with black wavy windblown hair and intense dark eyes, long black 18th century coat and white neckcloth, looking at the viewer, hands not visible",
"Head and shoulders of a tall man with black wavy hair in a long black 18th century coat, intense bitter stare, and behind him a young woman with long dark curly hair in a dark green 18th century dress turning her face away, hands not visible",
"A lonely grey stone farmhouse on a windswept hill with one bent thorn tree, and a man in a long black coat seen from behind"]
for i,p in enumerate(P):
    for s in (10711,10712,10713,10714):
        r=urllib.request.Request('http://192.168.0.150:9010/generate',json.dumps(dict(prompt=B+p,width=1920,height=1080,steps=4,seed=s)).encode(),{'Content-Type':'application/json'})
        open(f'/tmp/wh/th_{i}_{s}.jpg','wb').write(base64.b64decode(json.load(urllib.request.urlopen(r,timeout=600))['image_base64']))
