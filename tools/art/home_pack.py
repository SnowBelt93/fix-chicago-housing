"""frames -> shape/art/home/: city-<look>.webp (first frame), city-<look>.mp4 (loop), <topic>-<look>.webp (22-frame sheets)"""
import sys,os,subprocess
import numpy as np
from PIL import Image
W='/home/claude/work/';O='/home/claude/fix-chicago-housing/shape/art/home/';BG={'day':'#e9efe9','night':'#26375a','snow':'#e6ecf2','snownight':'#22314f'}
def flat(f,c):
    i=Image.open(f).convert('RGBA'); a=np.asarray(i.getchannel('A')).astype(np.float32)
    b=float(np.median(np.concatenate([a[0],a[-1],a[:,0],a[:,-1]]))); b=min(b+3,40)      # the ground haze at the frame's edge goes to zero, so no box shows on the page
    i.putalpha(Image.fromarray(np.clip((a-b)*255/(255-b),0,255).astype(np.uint8)))
    o=Image.new('RGB',i.size,c);o.paste(i,(0,0),i);return o
for L in sys.argv[1:]:
    c=BG[L];D=W+('f' if L=='day' else 'f_'+L)+'/'
    cf=lambda n:(D+f'city_{n//2:02d}.png' if n%2==0 else W+f'f96/city_{n:02d}.png') if L=='day' else D+f'city_{n:02d}.png'
    for k in ('housing','transit','budget','pensions','bears'):
        if not os.path.exists(D+k+'_21.png'): continue
        s=Image.new('RGB',(2880,2880),c)
        for n in range(22): s.paste(flat(D+f'{k}_{n:02d}.png',c),(n%4*720,n//4*480))
        s.save(O+f'{k}-{L}.webp',quality=78,method=5)
    if all(os.path.exists(cf(n)) for n in range(96)):
        v=W+'v_'+L;os.makedirs(v,exist_ok=True)
        for n in range(96): flat(cf(n),c).save(f'{v}/{n:02d}.png',compress_level=1)
        subprocess.run(f'ffmpeg -y -loglevel error -stream_loop 2 -framerate 12 -i {v}/%02d.png -vf "scale=in_range=pc:out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuv420p,setparams=colorspace=bt709:range=tv,minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:vsbmc=1,trim=start=8:end=16,setpts=PTS-STARTPTS" -c:v libx264 -crf 22 -preset slow -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -movflags +faststart -an {O}city-{L}.mp4',shell=True,check=True)
        Image.open(f'{v}/00.png').save(O+f'city-{L}.webp',quality=86,method=5)
for f in sorted(os.listdir(O)): print(f,os.path.getsize(O+f)//1024)
