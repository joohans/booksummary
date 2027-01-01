from PIL import Image,ImageStat
import os
R='assets/images/The_Restaurant_of_Love_Regained';F=R+'_flux/mood_f'
S='02_1 18_1 19_1 01_1 09_1 04_1 08_1 10_2 11_1 17_1 20_1 25_1 23_1 29_1 35_2 37_1 42_1 40_1 41_1 45_1 46_1 50_1 51_1'.split()
O='01_2 02_2 09_2 03_2 14_1 13_2 22_1 24_1 40_2 38_1'.split()
os.makedirs(R,exist_ok=True);os.makedirs('/tmp/snail/ov',exist_ok=True)
def load(k):
    im=Image.open(F+k+'.jpg').convert('RGB');W,H=im.size
    im=im.crop((int(W*.015),int(H*.015),int(W*.985),int(H*.985))).resize((1920,1080),Image.LANCZOS)
    m=ImageStat.Stat(im.convert('L')).mean[0]
    if m<75: im=im.point([int(255*(i/255)**.7) for i in range(256)]*3);print(k,'감마',round(m),round(ImageStat.Stat(im.convert('L')).mean[0]))
    return im
for i,k in enumerate(S): load(k).save(f'{R}/mood_{i:03d}.jpg',quality=93)
for k in O: load(k).save(f'/tmp/snail/ov/{k}.jpg',quality=93)
print(len(S),len(O))
