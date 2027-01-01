from PIL import Image,ImageStat
import os
R='assets/images/Eternal_Heaven';F=R+'_flux/mood_f'
S='01_1 02_1 53_1 03_2 06_2 11_1 23_1 22_1 25_1 28_2 33_2 32_2 40_1 41_1 37_1 18_1 12_2 48_2 56_2 57_2 44_1'.split()
O='04_2 05_1 07_1 08_1 10_2 01_2 02_2 30_1 29_2 39_1 09_2 50_2 31_1 42_1 49_2 54_1 56_1 14_1 20_2 41_2 33_1 53_2'.split()
os.makedirs(R,exist_ok=True);os.makedirs('/tmp/heaven/ov',exist_ok=True)
def load(k):
    im=Image.open(F+k+'.jpg').convert('RGB');W,H=im.size
    im=im.crop((int(W*.015),int(H*.015),int(W*.985),int(H*.985))).resize((1920,1080),Image.LANCZOS)
    m=ImageStat.Stat(im.convert('L')).mean[0]
    if m<75: im=im.point([int(255*(i/255)**.7) for i in range(256)]*3);print(k,'감마',round(m),round(ImageStat.Stat(im.convert('L')).mean[0]))
    return im
for i,k in enumerate(S): load(k).save(f'{R}/mood_{i:03d}.jpg',quality=93)
for k in O: load(k).save(f'/tmp/heaven/ov/{k}.jpg',quality=93)
print(len(S),len(O))
