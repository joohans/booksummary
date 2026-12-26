from PIL import Image,ImageDraw,ImageFilter,ImageStat
import os,glob
R='assets/images/Chronicle_of_a_Blood_Merchant'
A=R+'_flux/mood_f';B=R+'_flux2/mood_f'
S='B02_1 B04_2 A01_1 A06_2 A09_2 B10_2 B06_2 B09_2 A22_2 A25_1 A31_1 B07_2 A21_1 B05_1 A32_2 B11_2 B12_1 A39_2 A40_1 B15_1 B13_2 B16_2 A13_2 A37_1 A06_1 A17_2 A36_2 A28_1'.split()
O='A24_1 A26_2 B18_2 A08_2 A09_1 B04_1 A13_2 A14_1 B02_2 B06_1 B07_1 A22_1 B13_1 B15_2 A43_1 B16_1 A13_1 B14_2 A37_2 B12_2 A36_1 A36_2'.split()
os.makedirs(R,exist_ok=True);os.makedirs('/tmp/hsg/ov',exist_ok=True)
def load(k):
    im=Image.open({'A':A,'B':B}[k[0]]+k[1:]+'.jpg').convert('RGB')
    W,H=im.size
    box={'A22_1':(80,20,1780,976),'A43_1':(130,20,1910,1021),'A13_1':(60,60,1820,1050),'A40_1':(290,60,1860,943)}.get(k)
    if k=='A21_1':
        p=im.crop((958,320,1018,342)).resize((60,78));m=Image.new('L',im.size,0);ImageDraw.Draw(m).rectangle((961,248,1016,318),fill=255)
        t=im.copy();t.paste(p,(958,244));im=Image.composite(t,im,m.filter(ImageFilter.GaussianBlur(2)))
    im=im.crop(box or (int(W*.025),int(H*.025),int(W*.975),int(H*.975))).resize((1920,1080),Image.LANCZOS)
    b=ImageStat.Stat(im.convert('L')).mean[0]
    if b<62: im=im.point([int(255*(i/255)**.7) for i in range(256)]*3)
    return im
al=[]
for i,k in enumerate(S): 
    p=f'{R}/mood_{i:03d}.jpg';load(k).save(p,quality=93);al.append((k,p))
for k in O:
    p=f'/tmp/hsg/ov/{k}.jpg';load(k).save(p,quality=93);al.append((k,p))
seen=set();u=[x for x in al if not(x[0] in seen or seen.add(x[0]))]
for n in range(0,len(u),6):
    s=Image.new('RGB',(1920,3*564),'white');d=ImageDraw.Draw(s)
    for j,(k,p) in enumerate(u[n:n+6]):
        x,y=j%2*960,j//2*564;s.paste(Image.open(p).resize((960,540)),(x,y+24));d.text((x+4,y+5),k,fill='black')
    s.save(f'/tmp/hsg/fin{n//6+1}.jpg',quality=88)
print(len(u))
