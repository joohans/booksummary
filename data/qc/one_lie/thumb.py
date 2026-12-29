import sys;sys.path.insert(0,'.')
from PIL import Image,ImageFilter
from src.utils.thumbnail_generator import overlay_text
L=Image.LANCZOS
def sh(p,s):
    b=Image.open(p).convert('RGB').resize((1920,1080),L);o=Image.new('RGB',(1920,1080))
    o.paste(b.crop((0,0,40,1080)).resize((1,1080),L).filter(ImageFilter.GaussianBlur(3)).resize((s+20,1080)),(0,0))
    m=Image.new('L',(1920-s,1080),255);m.paste(Image.linear_gradient('L').rotate(90).resize((200,1080)),(0,0))
    o.paste(b.crop((0,0,1920-s,1080)),(s,0)) if 0 else (o.paste(b.crop((0,0,1,1080)).resize((1920-s,1080)),(s,0)),o.paste(b.crop((0,0,1920-s,1080)),(s,0),m)); return o
s=Image.new('RGB',(1280,1440))
for n,(p,d) in enumerate((('/tmp/lie/th_0_10612.jpg',430),('/tmp/lie/th_1_10612.jpg',400))):
    im=overlay_text(sh(p,d),"친구의 비밀을\n알아 버렸다","김애란","이중 하나는 거짓말","ko").convert('RGB').resize((1280,720),L);im.save(f'/tmp/lie/tv_{n}.jpg',quality=93);s.paste(im,(0,720*n))
s.save('/tmp/lie/tv.jpg')
