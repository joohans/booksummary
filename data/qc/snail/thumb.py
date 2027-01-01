import sys;sys.path.insert(0,'.')
from PIL import Image
from src.utils.thumbnail_generator import overlay_text
L=Image.LANCZOS;F='assets/images/The_Restaurant_of_Love_Regained_flux/mood_f'
def sh(p,s):   # 인물을 오른쪽으로 s px 민다(왼쪽 배경을 늘린다)
    b=Image.open(p).convert('RGB').resize((1920,1080),L);o=Image.new('RGB',(1920,1080))
    o.paste(b.crop((0,0,600,1080)).resize((600+s,1080),L),(0,0));o.paste(b.crop((600,0,1920-s,1080)),(600+s,0));return o
s=Image.new('RGB',(1280,1440))
for n,(k,d) in enumerate((('41_1',260),('09_2',0))):
    im=overlay_text(sh(F+k+'.jpg',d),"목소리를 잃고\n식당을 열다","오가와 이토","달팽이 식당","ko").convert('RGB').resize((1280,720),L);im.save(f'/tmp/snail/tv_{n}.jpg',quality=93);s.paste(im,(0,720*n))
s.save('/tmp/snail/tv.jpg')
