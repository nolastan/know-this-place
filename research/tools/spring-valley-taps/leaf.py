import sys,subprocess,os
from PIL import Image
vol,n=sys.argv[1],int(sys.argv[2]); x1=float(sys.argv[3]) if len(sys.argv)>3 else 0.62
os.makedirs(vol,exist_ok=True)
f=f'{vol}/n{n}.jpg'
if not os.path.exists(f):
    subprocess.run(['curl','-sL','-A','know-this-place-research/1.0','-o',f,f'https://archive.org/download/{vol}/page/n{n}.jpg'])
im=Image.open(f); w,h=im.size
c=im.crop((0,int(h*0.04),int(w*x1),h))
cw,ch=c.size
for i,(a,b) in enumerate([(0,0.52),(0.48,1.0)]):
    p=c.crop((0,int(ch*a),cw,int(ch*b)))
    p=p.resize((1500,int(1500*p.size[1]/p.size[0])))
    p.save(f'{vol}/n{n}_{i}.jpg')
print(im.size)
