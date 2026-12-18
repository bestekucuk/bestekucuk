from PIL import Image,ImageDraw
import math as m
P='#482149';W='#fff9ed';S='#f6cbbb';B='#ff81b2';D='#c93981';Y='#ffcf57';L='#bd89ee';A='#fff3f5'
def frame(n,count):
 global d
 im=Image.new('RGB',(500,153),A);d=ImageDraw.Draw(im)
 def e(x,y,a,b,c,o=P):d.ellipse((x-a,y-b,x+a,y+b),c,o)
 def poly(x,y,points,c,o=P):d.polygon([(x+i,y+j) for i,j in points],c,o)
 def line(x,y,pts,c=P,w=1):d.line([(x+i,y+j) for i,j in pts],c,w)
 def star(x,y,r,c=Y):
  poly(x,y,[(0,-r),(1,-1),(r,0),(1,1),(0,r),(-1,1),(-r,0),(-1,-1)],c,None)
 def heart(x,y,r=1):
  poly(x,y,[(i*r,j*r) for i,j in [(0,-1),(1,-2),(3,-2),(4,-1),(4,1),(0,5),(-4,1),(-4,-1),(-3,-2),(-1,-2)]],Y)
  poly(x,y,[(0,0),(2*r,-r),(3*r,0),(0,4*r),(-3*r,0),(-2*r,-r)],D,None)
  e(x-r,y,1,1,'white',None)
 def bow(x,y,r=1):
  for s in [-1,1]:
   poly(x,y,[(s*i*r,j*r) for i,j in [(0,-1),(5,-4),(7,-3),(7,3),(5,4),(0,1)]],B)
   line(x,y,[(s,0),(4*s*r,r)],D);line(x,y,[(4*s*r,-2*r),(5*s*r,-2*r)],W)
  e(x,y,2,2,Y)
 for k in [stage(count)]:
  x=50+100*k;t=n*m.pi/16+k*.8;h=round(1.4*m.sin(t));y=74+h-(k-2 if k>0 else 0)*3
  d.rounded_rectangle((x-48,26,x+47,149),10,['#ffe4ef','#ffeace','#f8dff8','#e5e6ff','#eadaff'][k])

  jump=round(10*max(0,m.sin((n-4)*m.pi/12))**2) if 4<n<16 else 0
  if k: y-=jump
  e(x,114,26-jump//2,3,'#dcb6d6',None)
  for a,b,j in [(-38,43,0),(34,38,1),(-36,95,2),(30,108,3)]:
   star(x+a,b,round(2+1.6*m.sin(t+j*2)),'white')
  if k==0:
   u=x+round(3*m.sin(t*2));v=88-abs(h)
   for a,b,r,c in [(0,0,20,P),(0,-1,19,B),(0,-3,18,'#ffc2dc')]:
    pts=[(u+a+round(r*m.cos(q)*(1+.19*m.sin(q))),v+b+round((r+5)*m.sin(q))) for q in [i*m.pi/32 for i in range(64)]]
    d.polygon(pts,c,c)
   e(u-7,v-14,3,5,W,None);line(u,v,[(-19,4),(-12,9),(-5,4),(2,9),(9,4),(16,9)],W,3)
   heart(u,v-2,2);star(u+15,v-17,3+h);continue
  if k==4:
   for s in [-1,1]:
    for j in range(3):
     a=44-j*3;b=round(-8+8*m.sin(t*2))+j*11
     poly(x,y,[(s*12,26),(s*a,b),(s*(a-1),b+10),(s*(a-7),b+16),(s*15,35)],W)
     line(x,y,[(s*18,28),(s*(a-5),b+10)],L,2)
  for i in range(16):
   a=x-11-i;b=y+30-round((i/4)**2)+round(i/3*m.sin(t))
   e(a,b,6,6,P,None)
  for i in range(16):
   e(x-11-i,y+30-round((i/4)**2)+round(i/3*m.sin(t)),4,4,W,None)
  e(x,y+23,16,17,W)
  for s in [-1,1]:
   e(x+s*10,y+35,7,5,W);line(x+s*10,y+35,[(0,2),(0,4)],S)
   poly(x,y,[(s*22,-4),(s*20,-25),(s*17,-27),(s*5,-16)],W)
   poly(x,y,[(s*18,-10),(s*17,-22),(s*9,-14)],B,None)
  e(x,y,23,18,S);e(x,y-2,22,17,W,None)
  for s in [-1,1]:
   poly(x,y,[(s*19,0),(s*26,5),(s*22,6),(s*24,10),(s*15,13)],W)
   e(x+s*17,y+5,4,7,W,None)
   e(x+s*16,y+7,4,2,'#ffafbf',None)
   a=x+s*10
   if (n+3*k)%32 in (0,1,2):line(a,y,[(-4,3),(0,0),(4,3)],P,2)
   else:
    e(a,y+1,5,6,P);e(a,y+3,4,4,'#5262bd',None);e(a,y+5,3,2,'#63d7ff',None);e(a-1,y-2,2,2,'white',None);e(a+2,y+2,1,1,'white',None)
   if k>=2:bow(x+s*16,y-15+h)
  line(x,y,[(-4,7),(-2,9),(0,7),(2,9),(4,7)])
  line(x,y,[(-1,5),(1,5)],D)
  if k>=2:
   poly(x,y,[(-15,16),(0,19),(15,16),(20,30),(0,24),(-20,30)],L)
   bow(x,y+21);heart(x,y+21)
  if k==4:
   poly(x,y,[(-10,-18),(-12,-29),(-5,-25),(0,-34),(5,-25),(12,-29),(10,-18)],Y)
   heart(x,y-24);star(x,y-34,4+h,'white')
  if k>=3:
   j=round(4*m.sin(t));a=x+32+j;b=y+1+2*h
   for c,w in [(P,5),(Y,3)]:d.line((x+11,y+34,a,b),c,w)
   heart(a,b-4,2);star(a+6,b-10,4+h,'white');star(a-4,b-14,3-h)
  for s in [-1,1]:
   a=x+s*12;b=y+28
   if s==-1 and k>=1:
    wave=max(0,m.sin((n-14)*m.pi/17)) if n>=14 else 0
    a-=round(wave*(10+3*m.sin(t*4)))
    b-=round(wave*18)
    line(x,y,[(-10,27),(a-x,b-y)],P,10)
    line(x,y,[(-10,27),(a-x,b-y)],W,7)
   if s==1 and k==2: a+=5;b-=round(7+6*m.sin(t*2))
   if s==1 and k>=3:a+=4;b-=4
   e(a,b,5,6,W)
   if (s==1 and k==2) or (s==-1 and wave>.5):e(a,b,2,2,B,None)
 k=stage(count)
 im=im.crop((k*100+2,26,k*100+98,122))
 return im.resize((im.width*3,im.height*3),Image.Resampling.NEAREST)

levels=(0,5,25,100,500)
def stage(count):
 return sum(count>=v for v in levels)-1

def render(count,path):
 frames=[frame(i,count) for i in range(32)]
 frames[0].save(path,save_all=True,append_images=frames[1:],duration=90,loop=0,optimize=True)

if __name__=='__main__':
 import subprocess, json, os
 from pathlib import Path
 owner=os.environ.get('GITHUB_REPOSITORY_OWNER','bestekucuk')
 data=json.loads(subprocess.check_output(['gh','api','search/commits?q=author%3A'+owner+'+is%3Apublic&per_page=1']))
 if data['incomplete_results']: raise RuntimeError('Incomplete GitHub results')
 count=data['total_count']
 print(owner,count,'level',stage(count)+1)
 render(count,Path(__file__).with_name('mochi.gif'))

