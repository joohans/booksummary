from PIL import Image,ImageStat
import os
R='assets/images/Wuthering_Heights';F=R+'_flux/mood_f'
S='23_2 02_1 01_2 08_1 09_2 12_1 14_1 16_2 18_2 19_1 17_2 22_1 24_1 26_2 30_2 35_1 34_2 37_2 39_2 41_2 38_1 42_1 43_1'.split()
O='18_1 17_1 21_1 20_2 03_1 34_1 33_1 37_1 01_1 35_1 34_2 32_2 05_2 39_1 29_2 40_1 41_2'.split()
os.makedirs(R,exist_ok=True);os.makedirs('/tmp/wh/ov',exist_ok=True)
def load(k):
    im=Image.open(F+k+'.jpg').convert('RGB');W,H=im.size
    b=(0,0,.86,.86) if k=='34_1' else (.015,.015,.985,.985)   # 34_1 오른쪽 아래 라디에이터 제거
    im=im.crop((int(W*b[0]),int(H*b[1]),int(W*b[2]),int(H*b[3]))).resize((1920,1080),Image.LANCZOS)
    for n in range(2):
        m=ImageStat.Stat(im.convert('L')).mean[0]
        if m<(75,60)[n]: im=im.point([int(255*(i/255)**.7) for i in range(256)]*3);print(k,'감마',round(m),round(ImageStat.Stat(im.convert('L')).mean[0]))
    return im
for i,k in enumerate(S): load(k).save(f'{R}/mood_{i:03d}.jpg',quality=93)
for k in O: load(k).save(f'/tmp/wh/ov/{k}.jpg',quality=93)
