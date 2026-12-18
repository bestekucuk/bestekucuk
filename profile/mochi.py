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

from PIL import Image,ImageDraw
import math as m, random
p='#271e44';w='#fff6e7';s='#ecbbbf';pink='#ff80af';gold='#ffce81'
def studio(n,crowned):
 im=Image.new('RGB',(320,136),'#514577');d=ImageDraw.Draw(im)
 def b(x,y,a,h,c,o=None):d.rectangle((x,y,x+a-1,y+h-1),c,o)
 def e(x,y,a,h,c,o=None):d.ellipse((x-a,y-h,x+a,y+h),c,o)
 def l(x,y,u,v,c,t=1):d.line((x,y,u,v),c,t)
 def star(x,y,r,c):
  b(x-r,y,r*2+1,1,c);b(x,y-r,1,2*r+1,c)
 rng=random.Random(7)
 for i in range(17):b(i*20,0,1,100,'#584b7d')
 b(0,93,320,43,'#302747');b(0,94,320,4,'#79628e')
 for i in range(4):
  b(0,100+i*10,320,9,'#49395d')
  for j in range(5):b(j*80-i%2*40,100+i*10,1,9,'#352949')
 b(16,9,95,68,'#ab8ab1',p);b(19,12,89,62,p)
 for j,c in enumerate(['#252452','#333470','#474387','#6d549c','#a3649f','#e48ca5']): b(21,14+j*9,85,10,c)
 for i in range(30):
  a=rng.randint(22,104);z=rng.randint(15,48)
  star(a,z,1 if (n+i*3)%48<7 else 0,w)
 e(84,30,10,10,gold);e(88,27,9,9,'#35356e')
 for i in range(14):
  x=21+i*6;h=rng.randint(5,23);b(x,72-h,7,h,'#292750')
  for j in range(3,h,5):b(x+2,72-j,2,2,rng.choice([gold,'#70649c']))
 b(60,12,4,60,p);b(20,45,87,3,p);b(12,74,104,5,'#ae83a5',p)
 for x,y in [(13,8),(111,8)]:
  for j in range(5):b(x+j*2-4,y,2,62-j*3,'#836594' if j%2 else '#a07aa8')
 b(128,41,62,4,'#ce92a6',p)
 for i,c in enumerate([pink,gold,'#a09af2','#76baba']):
  h=[14,17,13,15][i];b(133+i*5,41-h,5,h,c,p);b(134+i*5,43-h,3,1,w)
 def plant(x,y):
  for i in range(-2,3):
   l(x,y,x+i*4,y-10+abs(i)*2,p,2);e(x+i*4,y-12+abs(i)*2,3,5,'#69b5aa' if i%2 else '#43929a',p)
  b(x-6,y-2,13,10,'#efa895',p);b(x-7,y-3,15,4,'#ffc2a6',p)
 plant(174,33);plant(32,96)
 for i in range(31):
  x=198+i*4;y=int(7+9*m.sin(i*m.pi/30));b(x,y,5,1,p)
  if i%5==0:e(x,y+3,2,3,gold,p)
 e(187,116,108,14,'#251e40');e(187,115,106,13,'#806098');e(187,115,99,11,'#bb83ad');e(187,115,96,10,'#916ba0')
 for x in [193,291]:
  b(x,85,7,31,p);b(x+2,86,3,28,'#94658b')
 b(184,80,122,9,'#a76d8c',p);b(185,81,120,3,'#ffbfaf')
 b(247,69,7,10,'#b19abf',p);b(236,77,29,3,'#e1b1c3',p)
 b(213,28,75,45,'#e7bace',p);b(216,31,69,38,'#181e3b',p);b(217,32,67,5,'#3d3a63')
 for i,c in enumerate([pink,gold,'#83e4c6']):b(219+i*4,33,2,2,c)
 b(218,38,7,30,'#27284b')
 for j in range(7):b(220,40+j*4,3,1,'#82799c')
 for j in range(7):
  pos=228+[0,4,8,4,8,4,0][j]
  for i,c in enumerate(['#fc88b2','#8eddf3','#ffcf82']):
   a=rng.randint(5,14)
   if 35+j*6+i*2<=n<109+j:b(pos,40+j*4,a,2,c)
   pos+=a+2
 if n%12<7 and n<109:b(228,40+min(6,max(0,(n-35)//6))*4,1,3,w)
 b(181,76,54,4,p);b(182,76,51,2,'#ffbdd1')
 for i in range(17):b(183+i*3,75,2,1,w)
 e(300,74,4,4,pink,p);b(289,69,10,11,pink,p);b(290,69,8,1,w)
 for i in range(3):b(292+round(m.sin((n+i*4)*.3)*2),64-i*4,1,2,'#dac0d4')
 b(165,98,6,18,p);e(168,116,16,2,p);e(168,97,21,5,pink,p)
 run=n<31 or n>=88
 if n<31:x=-32+round(n*6.5);jump=max(0,(n-20)/10);face=1
 elif n<88:x=163;jump=1;face=1
 else:x=163-round((n-88)*6.5);jump=max(0,1-(n-88)/10);face=-1
 y=90-round(20*jump+16*m.sin(jump*m.pi))-(round(4*abs(m.sin(n*.56))) if run else round(m.sin(n*.28)))
 def X(i):return x+i*face
 def E(i,j,a,h,c,o=p):e(X(i),y+j,a,h,c,o)
 def L(i,j,k,q,c,t=1):l(X(i),y+j,X(k),y+q,c,t)
 if run:e(x,116,19,2,'#312442')
 tail=[(-9-i,14-round((i/18)**2*(17+5*m.sin(n*.21)))) for i in range(20)]
 for r,c in [(6,p),(5,s),(4,w)]:
  for i,j in tail:E(i,j,r,r,c,None)
 E(-3,13,15,13,w)
 for f in [-1,1]:
  off=round(8*m.sin(n*.56)*f) if run else 0
  E(8*f+off,23-(abs(off)//3),6,4,w)
 for f in [-1,1]:
  d.polygon([(X(f*18),y-6),(X(f*15),y-24),(X(f*4),y-14)],w,p)
  d.polygon([(X(f*15),y-9),(X(f*14),y-20),(X(f*8),y-12)],pink)
 E(0,0,19,15,s);E(0,-1,18,14,w,None)
 for f in [-1,1]:
  a=3+9*f
  if n%37 in [15,16]:L(a-3,2,a+3,2,p,2)
  else:
   E(a,1,4,5,p);E(a,3,3,3,'#508bda',None);E(a-1,-1,1,1,w,None);E(a+1,4,1,1,'#a8f5ff',None)
  E(3+12*f,6,2,1,pink,None)
  for q in [-1,1]:E(13*f+4*q,-13,4,4,pink)
  E(13*f,-13,2,2,gold)
 if crowned:
  d.polygon([(x-7,y-14),(x-8,y-22),(x-3,y-19),(x,y-25),(x+3,y-19),(x+8,y-22),(x+7,y-14)],gold,p)
  e(x,y-18,2,2,pink,p)
 L(1,6,3,8,p);L(3,8,6,6,p)
 L(-12,13,9,15,'#b88ce0',3);E(4,15,3,3,gold)
 for f in [0,1]:
  a=13+f*8
  if run:E(a-7,15+round(3*m.sin(n*.56+f*3)),4,4,w)
  else:
   j=73-y+round(2*m.sin(n*1.55+3*f))
   L(a-5,15,a+7,j,p,8);L(a-5,15,a+7,j,w,6);E(a+7,j,4,3,w)
 if 78<=n<=86:
  a=196;z=49-(n-78)
  e(a-2,z,3,3,pink);e(a+2,z,3,3,pink);d.polygon([(a-5,z),(a+5,z),(a,z+6)],pink)
 return im.resize((960,408),Image.Resampling.NEAREST)

def render(count,path):
 if count>=100:
  frames=[studio(i,count>=500) for i in range(120)]
  frames[0].save(path,save_all=True,append_images=frames[1:],duration=70,loop=0,optimize=False)
  return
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
