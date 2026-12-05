import sys,numpy as np
from PIL import Image
src,out=sys.argv[1],sys.argv[2]
im=np.asarray(Image.open(src).convert('RGB')).astype(np.float32)
H,W,_=im.shape
mn=im.min(2); mx=im.max(2)
whiteish=(mn>200)&((mx-mn)<30)
# grow background region from the border, staying inside whiteish
bg=np.zeros((H,W),bool)
bg[0,:]=whiteish[0,:];bg[-1,:]=whiteish[-1,:];bg[:,0]=whiteish[:,0];bg[:,-1]=whiteish[:,-1]
while True:
    g=bg.copy()
    g[1:]|=bg[:-1];g[:-1]|=bg[1:];g[:,1:]|=bg[:,:-1];g[:,:-1]|=bg[:,1:]
    g&=whiteish
    if (g==bg).all():break
    bg=g
# soft edge: pixels within 2px of background get alpha from distance to white
near=bg.copy()
for _ in range(2):
    n=near.copy();n[1:]|=near[:-1];n[:-1]|=near[1:];n[:,1:]|=near[:,:-1];n[:,:-1]|=near[:,1:];near=n
edge=near&~bg
a=np.where(bg,0.0,1.0)
ea=np.clip((255-mn)/(255-150),0,1)
a=np.where(edge,ea,a)
# un-mix white from edge colors
rgb=im.copy()
safe=np.maximum(a,1e-3)[...,None]
rgb=np.where(edge[...,None],np.clip((im-255*(1-a[...,None]))/safe,0,255),im)
rgba=np.dstack([rgb,a*255]).astype(np.uint8)
img=Image.fromarray(rgba,'RGBA')
bb=img.getchannel('A').point(lambda v:255 if v>8 else 0).getbbox()
img=img.crop(bb)
img.save(out)
print('cropped',img.size)
