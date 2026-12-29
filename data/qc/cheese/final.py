from PIL import Image,ImageStat
import os
R='assets/images/Who_Moved_My_Cheese';F=R+'_flux/mood_f'
S='17_1 18_2 19_1 25_1 11_1 01_2 02_1 05_1 13_1 14_1 10_1 07_1 41_1 15_2 18_1 07_2 19_2 21_2 22_1 24_2 26_2 32_2 30_1 28_2 36_2 38_1 39_2 44_1'.split()
O='13_2 08_2 20_2 22_2 32_1 25_2 42_2 28_1 40_1 37_2'.split()
os.makedirs(R,exist_ok=True);os.makedirs('/tmp/chz/ov',exist_ok=True)
def load(k):
    im=Image.open(F+k+'.jpg').convert('RGB');W,H=im.size
    im=im.crop((int(W*.015),int(H*.015),int(W*.985),int(H*.985))).resize((1920,1080),Image.LANCZOS)
    b=ImageStat.Stat(im.convert('L')).mean[0]
    if b<75: im=im.point([int(255*(i/255)**.7) for i in range(256)]*3);print(k,'감마',round(b),round(ImageStat.Stat(im.convert('L')).mean[0]))
    return im
for i,k in enumerate(S): load(k).save(f'{R}/mood_{i:03d}.jpg',quality=93)
for k in O: load(k).save(f'/tmp/chz/ov/{k}.jpg',quality=93)
