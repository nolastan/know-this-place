"""Join a corpus's IA _djvu.txt files into one line each, de-hyphenated. See sweep.py."""
import sys,re,os,glob
src=sys.argv[1]; out=sys.argv[2]; os.makedirs(out,exist_ok=True)
for f in glob.glob(src+'/*.txt'):
    t=open(f,errors='replace').read()
    t=re.sub(r'-\s*\n\s*','',t)
    t=re.sub(r'\s+',' ',t)
    open(os.path.join(out,os.path.basename(f)),'w').write(t)
