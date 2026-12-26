import sys;sys.path.insert(0,'.')
from PIL import Image,ImageOps
from src.utils.thumbnail_generator import overlay_text
im=Image.open('/tmp/hsg/th_0_11101.jpg').convert('RGB').crop((470,62,1412,592))
im=ImageOps.mirror(im).resize((1920,1080),Image.LANCZOS)
o=overlay_text(im,"피를 팔아\n지켜낸 아이","위화","허삼관 매혈기","ko")
o.convert('RGB').resize((1280,720),Image.LANCZOS).save('output/Chronicle_of_a_Blood_Merchant_thumbnail_ko.jpg',quality=93)
s=Image.new('RGB',(1280,1440));s.paste(o.resize((1280,720)),(0,0));s.paste(Image.open('assets/images/Chronicle_of_a_Blood_Merchant/mood_012.jpg').resize((1280,720)),(0,720));s.save('/tmp/hsg/tv.jpg')
