import sys,io
from PIL import Image,ImageFilter,ImageEnhance
src,out=sys.argv[1],sys.argv[2]; blur=float(sys.argv[3]); f=float(sys.argv[4]); q=int(sys.argv[5])
im=Image.open(src).convert('RGB')
W,H=1080,1350
im=im.filter(ImageFilter.GaussianBlur(blur)).resize((W,H),Image.BICUBIC)
small=im.resize((int(W/f),int(H/f)),Image.BOX)
small=ImageEnhance.Color(small).enhance(0.95)
b=io.BytesIO();small.save(b,'JPEG',quality=q);small=Image.open(b).convert('RGB')
up=small.resize((W,H),Image.BILINEAR)
b=io.BytesIO();up.save(b,'JPEG',quality=70);Image.open(b).save(out,quality=92)
