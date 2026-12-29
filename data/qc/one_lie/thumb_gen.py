import base64,json,urllib.request
B="handcrafted stop-motion miniature film still, soft bright winter light, clearly readable shapes at small size, smooth plain surfaces. Everything is on the RIGHT THIRD of the picture, the LEFT 60% is an empty smooth pale blue-grey wall. "
P=["Close-up head and shoulders of a slim Korean teenage boy puppet with black hair in a grey padded winter jacket, big sad eyes looking at the viewer, a small dark spiky lizard with orange rings around its eyes sitting on his shoulder, hands not visible",
"Close-up head and shoulders of a Korean teenage girl puppet with a short black bob haircut in a mustard yellow cardigan, wide worried eyes looking at the viewer, one tear, hands not visible",
"Three Korean teenage puppets close together, head and shoulders, a boy in a grey jacket, a girl with a black bob in a mustard cardigan, a tall boy in a navy tracksuit, secretive worried faces, soft snow, hands not visible"]
for i,p in enumerate(P):
    for s in (10611,10612,10613):
        r=urllib.request.Request('http://192.168.0.150:9010/generate',json.dumps(dict(prompt=B+p,width=1920,height=1080,steps=4,seed=s)).encode(),{'Content-Type':'application/json'})
        open(f'/tmp/lie/th_{i}_{s}.jpg','wb').write(base64.b64decode(json.load(urllib.request.urlopen(r,timeout=300))['image_base64']))
