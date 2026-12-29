import base64,json,urllib.request
B="Painted storybook illustration, bright clear warm light, rich colors, clearly readable shapes at small size. Everything is on the RIGHT THIRD of the picture, the LEFT 60% is an empty smooth pale stone wall. "
P=["A small slim young man with messy brown hair in a blue knitted vest stands in an empty stone storeroom, seen from chest up, wide shocked eyes, looking at a few yellow cheese crumbs, hands not visible",
"A small stocky man with a grey moustache in a red knitted vest shouting angrily, chest up, hands not visible, beside an empty wooden shelf with a few yellow cheese crumbs, one little brown mouse at the bottom",
"A little brown mouse sits beside one last small wedge of yellow cheese in front of a glowing maze corridor opening"]
for i,p in enumerate(P):
    for s in (10511,10512,10513):
        r=urllib.request.Request('http://192.168.0.150:9010/generate',json.dumps(dict(prompt=B+p,width=1920,height=1080,steps=4,seed=s)).encode(),{'Content-Type':'application/json'})
        open(f'/tmp/chz/th_{i}_{s}.jpg','wb').write(base64.b64decode(json.load(urllib.request.urlopen(r,timeout=300))['image_base64']))
