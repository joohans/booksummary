from PIL import Image,ImageFilter
import numpy as np
im=Image.open('z.jpg').convert('RGB');a=np.array(im).astype(float);g=a.mean(2)
x0,y0,x1,y1=192,446,286,522
m=np.zeros(g.shape,bool)
for X0,Y0,X1,Y1 in ((203,460,234,470),(203,460,213,503),(203,490,240,503),(240,454,250,518),(249,477,258,485),(260,499,271,511)): m[Y0:Y1,X0:X1]=True
o=a.copy();o[m]=a[y0:y1,x0:x1][~m[y0:y1,x0:x1]].mean(0)
for _ in range(3000):
    n=(np.roll(o,1,0)+np.roll(o,-1,0)+np.roll(o,1,1)+np.roll(o,-1,1))/4;o[m]=n[m]
r=np.random.default_rng(1).normal(0,2,g.shape);o[m]+=r[m][:,None]
ys,xs=np.where(m);print(xs.min(),xs.max(),ys.min(),ys.max())
out=Image.fromarray(o.clip(0,255).astype('uint8'));out.save('z_fix.png')
s=Image.new('RGB',(1200,1200));b=(150,400,450,550);s.paste(im.crop(b).resize((1200,600)),(0,0));s.paste(out.crop(b).resize((1200,600)),(0,600));s.save('z_cmp.png')
