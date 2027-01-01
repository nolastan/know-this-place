# date column + street-no column side by side, in 3 vertical chunks, high res
import sys
from PIL import Image
vol,n=sys.argv[1],int(sys.argv[2])
d0,d1,s0,s1=[float(x) for x in (sys.argv[3:7] if len(sys.argv)>6 else (0.0,0.135,0.34,0.47))]
im=Image.open(f'{vol}/n{n}.jpg'); w,h=im.size
top=int(h*0.045)
A=im.crop((int(w*d0),top,int(w*d1),h)); B=im.crop((int(w*s0),top,int(w*s1),h))
W=A.size[0]+B.size[0]; c=Image.new('RGB',(W,A.size[1]),'white'); c.paste(A,(0,0)); c.paste(B,(A.size[0],0))
ch=c.size[1]
for i in range(3):
    p=c.crop((0,int(ch*i/3)-(40 if i else 0),W,int(ch*(i+1)/3)))
    p.save(f'{vol}/c{n}_{i}.jpg')
print(c.size)
