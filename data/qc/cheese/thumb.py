import sys;sys.path.insert(0,'.')
from PIL import Image
from src.utils.thumbnail_generator import overlay_text
L=Image.LANCZOS
a=Image.open('/tmp/chz/th_0_10512.jpg').convert('RGB').crop((130,200,1570,1010)).resize((1920,1080),L)
b0=Image.open('assets/images/Who_Moved_My_Cheese_flux/mood_f20_2.jpg').convert('RGB').resize((1920,1080),L)
b=Image.new('RGB',(1920,1080));sh=430
b.paste(b0.crop((330,0,360,1080)).resize((330+sh,1080),L),(0,0));b.paste(b0.crop((330,0,1920-sh,1080)),(330+sh,0))
for n,i in(('a',a),('b',b)):
    overlay_text(i,"두렵지 않다면\n무엇을 할까?","스펜서 존슨","누가 내 치즈를 옮겼을까","ko").convert('RGB').resize((1280,720),L).save(f'/tmp/chz/tv_{n}.jpg',quality=93)
s=Image.new('RGB',(1280,1440));s.paste(Image.open('/tmp/chz/tv_a.jpg'),(0,0));s.paste(Image.open('/tmp/chz/tv_b.jpg'),(0,720));s.save('/tmp/chz/tv.jpg')
