"""Render relative intensity of archived overhead views, never metric Z."""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter

here=Path(__file__).resolve().parent
frames=[]
for n in range(100,1000,10):
    with Image.open(here.parent/f'image/结果展示/gif2/{n}.jpg') as f:
        h=np.array(f.convert('L').crop((166,76,1080,786)).resize((101,101)),float)
    h=gaussian_filter(h,.85)/255
    im=Image.new('RGB',(400,300),'#091827')
    draw=ImageDraw.Draw(im)
    for y in range(101):
        points=[(200+1.85*(x-y),55+.99*(x+y)-65*h[y,x]) for x in range(101)]
        if y:
            for x in range(100):
                v=h[y,x]
                color=(int(20+210*v**2),int(52+189*v),int(75+145*v))
                draw.polygon([prev[x],prev[x+1],points[x+1],points[x]],fill=color)
        if y%10==0: draw.line(points,fill='#448193')
        prev=points
    draw.text((15,275),f'FRAME  {n:03d}    /    RELATIVE INTENSITY',fill='#89dcca')
    frames.append(im.quantize(32))
frames[0].save(here/'relative.gif',save_all=True,append_images=frames[1:],duration=80,loop=0)
