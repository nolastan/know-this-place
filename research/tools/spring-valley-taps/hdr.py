import sys,subprocess,os,time
from PIL import Image,ImageDraw
vol,start,stop,step=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
out=sys.argv[5]
os.makedirs(vol,exist_ok=True)
strips=[]
for n in range(start,stop,step):
    f=f'{vol}/n{n}_w600.jpg'
    if not os.path.exists(f):
        subprocess.run(['curl','-sL','-A','know-this-place-research/1.0','-o',f,f'https://archive.org/download/{vol}/page/n{n}_w600.jpg'])
        time.sleep(0.3)
    try: im=Image.open(f)
    except Exception: continue
    w,h=im.size; s=im.crop((0,0,w,int(h*0.07))).convert('L')
    c=Image.new('L',(w+60,s.size[1]),255); c.paste(s,(60,0)); ImageDraw.Draw(c).text((2,10),str(n),fill=0)
    strips.append(c)
H=sum(s.size[1] for s in strips); W=max(s.size[0] for s in strips)
m=Image.new('L',(W,H),255);y=0
for s in strips: m.paste(s,(0,y)); y+=s.size[1]
m.save(out)
