import sys;sys.path.insert(0,'.')
from PIL import Image
from src.utils.thumbnail_generator import overlay_text
L=Image.LANCZOS
def sh(p,s):
    b=Image.open(p).convert('RGB').resize((1920,1080),L);o=Image.new('RGB',(1920,1080))
    o.paste(b.crop((0,0,600,1080)).resize((600+s,1080),L),(0,0));o.paste(b.crop((600,0,1920-s,1080)),(600+s,0));return o
s=Image.new('RGB',(1280,1440))
for n,(p,d) in enumerate((('/tmp/wh/th_1_10714.jpg',285),('/tmp/wh/th_0_10714.jpg',150))):
    im=overlay_text(sh(p,d),"사랑을 잃고\n복수를 택하다","에밀리 브론테","폭풍의 언덕","ko").convert('RGB').resize((1280,720),L);im.save(f'/tmp/wh/tv_{n}.jpg',quality=93);s.paste(im,(0,720*n))
s.save('/tmp/wh/tv.jpg')
