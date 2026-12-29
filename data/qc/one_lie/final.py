from PIL import Image,ImageStat
import os
R='assets/images/One_of_Them_Is_a_Lie';F=R+'_flux/mood_f'
S='01_1 02_1 05_2 04_1 10_1 12_1 13_1 15_1 07_1 17_1 18_1 02_2 29_1 26_1 31_1 32_2 33_1 34_2 35_2 37_1 38_1 41_1 42_2 43_2 46_2 39_1 36_2 22_2'.split()
O='20_1 08_1 19_1 09_1 28_2 21_2 24_2 25_2 29_2 32_1'.split()
os.makedirs(R,exist_ok=True);os.makedirs('/tmp/lie/ov',exist_ok=True)
def load(k):
    im=Image.open(F+k+'.jpg').convert('RGB');W,H=im.size
    c=.045 if k=='38_1' else .015
    im=im.crop((int(W*c),int(H*c),int(W*(1-c)),int(H*(1-c)))).resize((1920,1080),Image.LANCZOS)
    b=ImageStat.Stat(im.convert('L')).mean[0]
    if b<75: im=im.point([int(255*(i/255)**.7) for i in range(256)]*3);print(k,'감마',round(b),round(ImageStat.Stat(im.convert('L')).mean[0]))
    return im
for i,k in enumerate(S): load(k).save(f'{R}/mood_{i:03d}.jpg',quality=93)
for k in O: load(k).save(f'/tmp/lie/ov/{k}.jpg',quality=93)
