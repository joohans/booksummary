import sys
from PIL import Image,ImageDraw
out,cols,w,*fs=sys.argv[1:];cols=int(cols);w=int(w);h=w*9//16
s=Image.new('RGB',(cols*w,-(-len(fs)//cols)*h))
for i,f in enumerate(fs):
    im=Image.open(f).convert('RGB').resize((w,h));d=ImageDraw.Draw(im);d.rectangle((0,0,90,14),fill=(0,0,0));d.text((3,1),f.split('/')[-1][:-4].replace('mood_',''),fill=(255,255,0))
    s.paste(im,(i%cols*w,i//cols*h))
s.save(out,quality=90)
