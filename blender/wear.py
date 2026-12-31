from lib import *
import dino as DN
from PIL import Image,ImageDraw
def shell(body,off,box,mt,col=None,res=.5,edge=.35):
    """a layer of cloth or metal over the body, inside box=(x0,x1,z0,z1)"""
    x0,x1,z0,z1=box
    def f(p):
        d=body(p)-off; x,z=p[...,0],p[...,2]; r=np.maximum(np.maximum(x0-x,x-x1),np.maximum(z0-z,z-z1)); return np.maximum(d,r)
    f.bb=(np.array([x0-1,-48,z0-1.]),np.array([x1+1,48,z1+1.])); return sculpt(f,res,'wear',col,mt)
def suit(body,hx,hz,duck,dz,fat=False):
    st=mat('#c3ccd8',metal=1.,rough=.2,bump=('noise',.5,.08,.3)); bl=mat('#1d5fd0',metal=.7,rough=.22,coat=1.,coatr=.04); neon=mat('#38e8ff',emc='#38e8ff',emit=3.2)
    b=(-15,19,13+dz*.75,42+dz) if not duck else (-14,25,3,31)
    shell(body,1.5,(b[0],b[1],(b[2]+b[3])/2-2,b[3]-2),st); shell(body,1.3,(b[0]-1,b[1],b[2]-4,(b[2]+b[3])/2-3.2),bl); shell(body,1.75,(b[0]-1,b[1]+1,(b[2]+b[3])/2-3.3,(b[2]+b[3])/2-1.9),neon)
    z=30 if not duck else 21; cx=3 if not duck else 8
    for s in(-1,1):
        y=surf(body,cx-7,z+1)-1.6; y=-abs(y)*(-s) if s>0 else -abs(y); move(lathe([(.01,1.3),(2.6,1.2),(3.4,.4),(3.5,-.6)][::-1],neon,24),TR(cx-7,y,z+1,rx=math.pi/2*(1 if s<0 else -1)))
        move(lathe([(4.7,-.8),(4.7,.9),(3.6,1.1),(3.4,.3)],mat('#f3b43a',metal=1.,rough=.2),28),TR(cx-7,y,z+1,rx=math.pi/2*(1 if s<0 else -1)))
        sh=(9,s*12.5,34.5) if not duck else (15,s*11.5,26); o=sculpt(ell(sh,(6.4,5.2,5)),.4,mat=bl); tube(ring((sh[0],sh[1],sh[2]-1.6),6.1,5,0),.6,neon,8,True)
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def pic(kind):
    n=512; im=Image.new('RGB',(n,n),'#ff8fc0'); d=ImageDraw.Draw(im)
    if kind=='duck':
        from PIL import ImageFont
        def ln(t,y,w,c):
            z=300
            while True:
                f=ImageFont.truetype(FONT,z); b=d.textbbox((0,0),t,font=f,stroke_width=9)
                if b[2]-b[0]<=w and b[3]-b[1]<=168: break
                z-=2
            d.text((256-(b[0]+b[2])/2,y-(b[1]+b[3])/2),t,font=f,fill='#ffffff',stroke_width=9,stroke_fill='#a80f52')
        ln("MOMMY'S",92,490,'#e2183c'); ln('LITTLE',250,430,'#e2183c'); ln('FATTY',414,500,'#d4006a')
    else:
        for i in range(-1,6):
            for j in range(-1,6):
                x=(i+.5*(j%2))*104+52; y=j*96+48; r=25; d.ellipse([x-r*1.05,y-r,x+r*.05,y+r*.1],fill='#e2183c'); d.ellipse([x-r*.05,y-r,x+r*1.05,y+r*.1],fill='#e2183c'); d.polygon([(x-r*1.02,y-r*.28),(x+r*1.02,y-r*.28),(x,y+r*1.15)],fill='#e2183c')
    return (np.asarray(im)/255.)**2.2
def duckie(body,hx,hz,duck,dz,fat=False):
    F=max(float(fat),0.); thin=fat<0; L=lambda a,b:a+(b-a)*F; o1,o2=(1.1,1.5) if not thin else (3.6,3.1)
    ZB,ZT=L(23.2,22),L(43.5,59)
    if thin: ZB,ZT=19.5,40
    if duck: ZB,ZT=12,32
    A,H=pic('duck'),pic('heart'); base=np.array(((np.array([255,143,192])/255.)**2.2))
    def sc(v):
        c=np.tile(base,(len(v),1)); u=(v[:,1]/(L(23,46) if not thin else 21)+.5); w=1-((v[:,2]-(L(31.4,40) if not thin else 29.6))/L(15.2,29)+.5); k=(v[:,0]>3)&(not duck)&(u>0)&(u<1)&(w>0)&(w<1)
        i=(w[k]*511).astype(int); j=(u[k]*511).astype(int); c[k]=A[i,j]; e=(v[:,2]<ZB+1.2)|(v[:,2]>ZT-.9); c[e]=arr('#e0357f'); return c
    def bc(v):
        a=np.arctan2(v[:,1],v[:,0]-1)*15; u=(a/26)%1; w=1-((v[:,2]-9)/26)%1; c=H[np.clip((w*511).astype(int),0,511),(u*511).astype(int)]; e=(v[:,2]>ZB-2); c=c.copy(); c[e]=arr('#e0357f'); return c
    cl=dict(attr=True,rough=.85,sheen=.15,bump=[('weave',1.6,.12,.15),('noise',.22,.35,1.4)])
    shell(body,o1,(-L(14,26),30+F*6,ZB,ZT),mat(**cl),sc,.26); shell(body,o2,(-L(15,27),30+F*6,9 if not duck else 3,ZB+.2),mat(**cl),bc,.26)
def mom(body,hx,hz,duck,dz,fat=False):
    from PIL import ImageFont
    n=512; im=Image.new('RGB',(n,n),'#fff4d8'); d=ImageDraw.Draw(im); f=ImageFont.truetype(FONT,150); b=d.textbbox((0,0),'MOM',font=f); d.text((256-(b[0]+b[2])/2,170),'MOM',font=f,fill='#d4145a',stroke_width=6,stroke_fill='#d4145a')
    for i in range(6): d.ellipse([i*92+4,30,i*92+58,84],fill='#ff8fc0'); d.ellipse([i*92+4,430,i*92+58,484],fill='#ff8fc0')
    A=(np.asarray(im)/255.)**2.2
    def ac(v): u=np.clip(v[:,1]/24+.5,0,.999); w=np.clip(1-(v[:,2]-11)/28,0,.999); c=A[(w*512).astype(int),(u*512).astype(int)].copy(); e=(v[:,2]<11.4)|(np.abs(v[:,1])>12.6); c[e]=arr('#d4145a'); return c
    cl=dict(rough=.85,sheen=.15,bump=[('weave',1.6,.12,.15),('noise',.22,.35,1.4)]); shell(body,.9,(-15,30,9,42.5),mat('#7a4fc0',**cl)); shell(body,1.7,(7,32,10,38),mat(attr=True,**cl),ac,.28)
    pe=mat('#fbf6ee',rough=.12,coat=1.,sss=.2)
    for p in ring((6.4,0,43.4),11.6,11.6,.14,28): ball(p,1.7,pe,seg=18)
    c=(('#ff7ab8',0),('#ffd24a',1),('#66d0ff',2)); cm=lambda h:mat(h,rough=.35,coat=.4)
    for i in range(5):
        a=-1.0+i*.5; x=hx-9+i*4.6; z=hz+12.6+math.sin((i+.6)/5.2*math.pi)*3.4-3.2; tube([(x,-9.5+abs(i-2)*1.6,z),(x,9.5-abs(i-2)*1.6,z)],3.3,cm(c[i%3][0]),24,bump=lambda L,A:.35*np.abs(np.sin(A*6)))
        tube(smoothpath([(x+3.1,-7,z+.4),(x+3.4,0,z+.6),(x+3.1,7,z+.4)],10),1.0,mat('#a03a12',rough=.5),8)
    lip=mat('#e01846',rough=.12,coat=1.)
    mzf=lambda x:hz-8.2+((x-hx-15)/9)**2*2.4
    for o,rr in((1.0,1.25),(-1.3,1.45)):
        L=[]
        for q in np.linspace(-1.25,1.25,26): x=hx+17.4+math.cos(q)*7.6; y=math.sin(q)*8.2; L.append((x-1.2,y,mzf(x)+o*.9))
        tube(np.array(L),np.sin(np.linspace(.35,math.pi-.35,26))**.5*rr,lip,14)
    for s in(-1,1):
        for i in range(4): e=np.array([hx+7.6+i*1.7,s*(14.6-i*.45),hz+10.4-i*.5]); tube(smoothpath([e,e+[1.0,s*1.7,1.6],e+[2.6,s*2.6,3.2]],8),np.linspace(.42,.14,8),mat('#1a0f14'),6)
        ball((hx-2,s*13,hz-3),2.3,GOLD())
DN.OUTFITS=dict(mom=mom,suit=suit,duck=duckie)
def scrap(k):
    """torn halves of the space suit"""
    st=mat('#c3ccd8',metal=1.,rough=.2,bump=('noise',.5,.08,.3)); bl=mat('#1d5fd0',metal=.7,rough=.22,coat=1.); ne=mat('#38e8ff',emc='#38e8ff',emit=3)
    def f(p):
        d=np.abs(ell((0,0,0),(15,12,13))(p))-.9; jag=np.sin(p[...,2]*1.3)*1.6+np.sin(p[...,2]*3.1)*.7; r=(-(p[...,0]+jag) if k==0 else p[...,0]+jag) if k<2 else np.abs(p[...,2])-6+np.sin(p[...,0]*1.5)*1.2; return np.maximum(np.maximum(d,r),np.abs(p[...,2])-10)
    f.bb=(np.array([-16.,-13,-12]),np.array([16.,13,12])); sculpt(f,.45,mat=st if k<2 else bl); 
    if k<2: tube(ring((0,0,-2),14.9,12.1,0)[(0 if k==0 else 32):(28 if k==0 else 88)],.7,ne,8)
