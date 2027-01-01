import sys;sys.path.insert(0,'.')
from PIL import Image
from src.utils.thumbnail_generator import overlay_text
L=Image.LANCZOS;F='assets/images/Eternal_Heaven_flux/mood_f'
def sh(p,s,cut=600):   # 인물을 오른쪽으로 s px 민다(왼쪽 배경을 늘린다)
    b=Image.open(p).convert('RGB').resize((1920,1080),L);o=Image.new('RGB',(1920,1080))
    o.paste(b.crop((0,0,cut,1080)).resize((cut+s,1080),L),(0,0));o.paste(b.crop((cut,0,1920-s,1080)),(cut+s,0));return o
s=Image.new('RGB',(1280,1440))
for n,(k,d,c) in enumerate((('33_1',380,600),('33_2',330,600))):
    im=overlay_text(sh(F+k+'.jpg',d,c),"천국을 버리고\n고통으로 돌아가다","정유정","영원한 천국","ko").convert('RGB').resize((1280,720),L);im.save(f'/tmp/heaven/tv_{n}.jpg',quality=93);s.paste(im,(0,720*n))
s.save('/tmp/heaven/tv.jpg')
