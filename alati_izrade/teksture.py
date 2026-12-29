# Crta sve teksture (drvo, zid, tepih, cebe...) -> teksture/.  Pokretanje: python alati_izrade/teksture.py
import os;os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
import numpy as np
from PIL import Image,ImageFilter,ImageDraw
rng=np.random.default_rng(1)
def noise(h,w,cells,sx=1):
  a=np.zeros((h,w),np.float32);amp=1
  for c in cells:
    g=(rng.random((c,max(1,int(c*sx))))*255).astype(np.uint8);g=np.pad(g,2,mode='wrap');cy,cx=h//c,w//max(1,int(c*sx))
    im=Image.fromarray(g).resize((g.shape[1]*cx,g.shape[0]*cy),3);a+=amp*np.asarray(im,np.float32)[2*cy:2*cy+h,2*cx:2*cx+w]/255;amp*=.6
  a-=a.mean();return a/a.std()
def save(n,a):Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(f'teksture/{n}.jpg',quality=92)
def col(c):return np.array(c,np.float32)
S=1024
# planks: 8 boards across
f=np.zeros((S,S,3),np.float32)
for i in range(8):
  x=slice(i*128,(i+1)*128);g=noise(S,1024,[4,8,16],8)[:, :128];b=col([104,70,44])*(1+rng.uniform(-.18,.18))
  f[:,x]=b*(1+.11*g[...,None]);f[:,i*128:i*128+3]*=.25
  e=rng.integers(0,S-4);f[e:e+3,x]*=.3
f*=(1+.08*noise(S,S,[4,8,32]))[...,None];save('floor',f)
save('wood',col([92,56,32])*(1+.16*noise(S,S,[2,4,8],16)+.05*noise(S,S,[64]))[...,None])
save('woodl',col([176,166,142])*(1+.04*noise(S,S,[4,8,16])+.02*noise(S,S,[4,8],16))[...,None])
w=np.zeros((S,S,3),np.float32);h=int(S*.46);w[:S-h]=[206,192,164];w[S-h:]=[124,136,112];w[S-h-5:S-h+5]=[84,72,54]
w*=(1+.035*noise(S,S,[4,8,16])+.03*noise(S,S,[64,128]))[...,None]
g=np.linspace(0,1,S)[:,None,None];w*=1-.22*np.clip((g-.9)/.1,0,1);w*=1-.12*np.clip((.08-g)/.08,0,1);im=Image.fromarray(np.clip(w,0,255).astype(np.uint8));d=ImageDraw.Draw(im,'RGBA')
for k in range(9):
  x,y=rng.integers(0,S),rng.integers(0,int(S*.5));a=rng.uniform(.9,2.2)
  for i in range(rng.integers(12,40)):
    a+=rng.uniform(-.5,.5);x2,y2=x+np.cos(a)*9,y+np.sin(a)*9;d.line((x,y,x2,y2),fill=(70,58,44,int(rng.uniform(50,120))),width=1);x,y=x2,y2
w=np.asarray(im,np.float32)*(1+.05*rng.standard_normal((S,S,1)).astype(np.float32)+.035*noise(S,S,[128,256])[...,None]);save('wall',w)
def pic():
  h=512;y,x=np.mgrid[0:h,0:h]/h;sky=np.stack([200-50*y,190-20*y,170+30*y],-1);a=sky
  for k,(b,c) in enumerate([(.45,(120,130,135)),(.56,(86,102,80)),(.70,(70,84,48)),(.84,(96,88,44))]):
    r=b+.05*np.sin(x*(5+3*k)+k*2)+.025*np.sin(x*17+k);a=np.where((y>r)[...,None],np.array(c),a)
  return a*(1+.08*noise(h,h,[16,64]))[...,None]
save('pic',pic())
y,x=np.mgrid[0:512,0:512]/512.;ic=np.zeros((512,512,3))+[176,132,52]
ic[(np.abs(x-.5)/.34)**2+((y-1.02)/.52)**2<1]=[96,26,24];ic[(np.hypot(x-.5,(y-.38))<.235)]=[214,170,74];ic[((x-.5)/.115)**2+((y-.40)/.155)**2<1]=[150,104,70];ic[(((x-.5)/.15)**2+((y-.36)/.19)**2<1)&(y<.30)]=[60,38,26];ic[(((x-.5)/.10)**2+((y-.50)/.10)**2<1)&(y>.47)]=[62,40,28]
m=np.minimum(np.minimum(x,1-x),np.minimum(y,1-y));ic[m<.05]=[92,58,24];save('icon',ic*(1+.10*noise(512,512,[8,32,128]))[...,None])
c=np.zeros((512,1024,3))+[214,206,190];y,x=np.mgrid[0:512,0:1024];q=((x//8*8)%128-64)/64.,((y//8*8)%128-64)/64.;e=np.abs(q[0])+np.abs(q[1]);b=(np.minimum(np.minimum(x,1023-x),np.minimum(y,511-y))<128);c[b&(e<.85)&(e>.6)]=[140,28,30];c[b&(e<.35)]=[36,50,92];r=np.hypot((x-512)/1.5,y-256);c[(np.abs(r-90)<9)&((x//8+y//8)%2==0)]=[140,28,30];c[(r<46)&((x//8+y//8)%3>0)]=[150,34,36]
save('cloth2',c*(1+.05*np.sin(x*np.pi/2)*np.sin(y*np.pi/2))[...,None])
save('ceil',col([196,186,166])*(1+.04*noise(S,S,[4,8,16]))[...,None])
# Pirot-style kilim: stepped diamonds, borders
def kilim(W,H,base,alt,li):
  a=np.zeros((H,W,3),np.float32)+col(base);y,x=np.mgrid[0:H,0:W];q=8;xx=x//q*q;yy=y//q*q
  for cx in range(W//6,W,W//3):
    for cy in range(H//8,H,H//4):
      d=np.abs(xx-cx)/(W/7.2)+np.abs(yy-cy)/(H/9.4)
      for r,c in [(1,li),(.86,alt),(.62,li),(.52,base),(.34,(200,150,60)),(.18,(30,28,40))]:a[d<r]=c
  m=np.minimum(np.minimum(xx,W-q-xx),np.minimum(yy,H-q-yy))
  a[m<72]=alt;t=((xx+yy)//24%3==0)&(m<56)&(m>16);a[t]=li;a[(m<72)&(m>=64)]=li;a[m<8]=(30,24,26)
  a*=(1+.07*np.sin(y*np.pi/2))[...,None];return a*(1+.05*noise(H,W,[8,64]))[...,None]
save('rug',kilim(1024,1024,(128,24,26),(26,34,62),(206,190,160)))
save('blanket',kilim(1024,1024,(92,44,40),(58,62,52),(186,168,136)))
save('cloth',col([188,180,166])*(1+.05*noise(S,S,[8,16,32]))[...,None])
save('dark',col([46,42,40])*(1+.12*noise(S,S,[8,16,64]))[...,None])
