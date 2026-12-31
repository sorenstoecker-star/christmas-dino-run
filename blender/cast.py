from lib import *
from dino import dino,eye
COAT=['#8a5a35','#6d4326','#9d6b42','#5a351d']
# ---------- reindeer ----------
def antlers(M):
    mt=mat('#cda872',rough=.45,coat=.15,bump=[('noise',.5,.5,.5),('noise',2.5,.3,.2)]); O=[]
    for s in(-1,1):
        q=lambda P,a,b:O.append(tube(smoothpath(P,40),np.linspace(a,b,40),mt,14))
        q([(0,s*2.5,0),(-7,s*7,6),(-10,s*11,16),(-7,s*13,26),(0,s*12,33)],1.55,.45)
        q([(-10,s*11,16),(-15,s*12,21),(-17.5,s*12,27)],1.05,.3); q([(-9.2,s*12.3,22),(-12,s*15,28),(-12,s*16,35)],.95,.3); q([(-4,s*13,29.5),(-5,s*15,35),(-2.5,s*15,39.5)],.8,.25); q([(-4,s*5,3.5),(4,s*9,6),(9,s*9.5,9),(11,s*9,14)],1.05,.3)
    return move(O,M)
def leg(hx,hy,hz,s,front):
    """same gallop as the drawn deer"""
    if front: a=.35+math.sin(s)*.85; b=a-.25-max(0,math.cos(s))*1.3
    else: a=-.3+math.sin(s)*.8; b=a-.35-max(0,-math.cos(s))*.7
    k=(hx+math.sin(a)*13,hy,hz-math.cos(a)*13); f=(k[0]+math.sin(b)*14,hy,k[2]-math.cos(b)*14); return k,f,b
def deer(ph=0,out=False,legs=None,yaw=-.24,harness=True,flat=False):
    HM=TR(35,0,6.5,ry=.12,rx=-.25)@TR(-29,0,-33) if flat else Matrix(); HI=np.array(HM.inverted()); hp=lambda *q:tuple(HM@Vector(q)); hl=lambda p:(np.c_[p,np.ones(len(p))]@HI.T)[:,:3]; nb=(33,0,7) if flat else (25,0,27)
    parts=[(cap((-13,0,4),(10,0,3.5),10.2,10.6),4),(ell((-17,0,4.5),(11,9.4,10.5)),3),(cap((13,0,7 if not flat else 4),nb,9,5.6),6),(ell(hp(29,0,33),(7.4,6,6.2)),3),(cap(hp(33,0,31.5),hp(44.5,0,26.8),5,3.6),4)]
    L=[]
    for hx,hy,s,fr in((14,-6.5,ph,1),(14,6.5,ph+.7,1),(-17,-6.5,ph+2,0),(-17,6.5,ph+2.7,0)):
        k,f,b=leg(hx,hy,0,s,fr)
        if flat: k=(hx+(2 if fr else -2),hy,13); f=(hx+(4 if fr else -4),hy,27); b=math.pi*(1.05 if fr else .95)
        L.append((f,b)); parts+=[(cap((hx,hy*.8,1 if not flat else 3),k,6.4 if fr else 7.6,3.0),4),(cap(k,f,2.9,1.9),1.5)]
    body=union(parts); 
    def cl(p):
        c=np.array([arr(h) for h in COAT])[rng.integers(0,4,len(p))]
        m=(p[:,2]>8)&(p[:,0]>-24)&(p[:,0]<8); c[m]*=.82
        lo=(p[:,2]<-3)&(p[:,2]>-10)&(p[:,0]<14); c[lo]=c[lo]*.5+arr('#d9b98f')*.5
        r=(hl(p)[:,0]>39.5); c[r]=arr('#e2cba9')*rng.uniform(.8,1.1,(r.sum(),1))
        s=(p[:,2]<-11)|((p[:,2]>14)&(flat)&(p[:,0]<20)); c[s]=c[s]*.6
        return c
    o=sculpt(body,.75,mat=mat('#5b3820',rough=.9))
    def flow(p):
        g=np.tile([-1.,0,-.35],(len(p),1)); n=(p[:,0]>9)&(p[:,2]>8); g[n]=[-.6,0,-1]; h=(p[:,0]>25)&(p[:,2]>25); g[h]=[-1,0,.25]; l=p[:,2]<-9; g[l]=[0,0,-1]; return g
    ln=lambda p:np.where((hl(p)[:,0]>25)&(hl(p)[:,2]>24),1.2,np.where((p[:,2]<-9)|(flat&(p[:,2]>12)&(p[:,0]<20)),1.1,2.6))
    fur(o,46000,ln,cl,flow,.24,.12,curl=.03)
    # pale ruff down the throat and chest
    ch=lambda p,n:(n[:,0]*.75-n[:,2]*.6>.45)&(p[:,0]>11)&(p[:,2]>-5)&(hl(p)[:,0]<(22 if flat else 33))&((p[:,2]<28)|flat)&((p[:,0]>17)|(p[:,2]<12))&(hl(p)[:,2]<29)
    fur(o,26000,6.5,['#fbf3e4','#efe0c6','#dcc6a2'],(.1,0,-1),.4,.13,keep=ch,curl=.06,k=7)
    tl=sculpt(union([cap((-26,0,8),(-31,0,8.5),3.6,2.6)]),.6,mat=mat('#efe2cd')); fur(tl,4500,5,['#ffffff','#efe2cd','#d6bf9b'],(-1,0,.3),.5,.12)
    hf=mat('#1d120c',rough=.25,coat=.6)
    for f,b in L:
        x,y,z=f; d=np.array([math.sin(b),0,-math.cos(b)]); 
        for s in(-1,1): sculpt(cap(np.array(f)+d*.5+[0,s*.9,0],np.array(f)+d*3.8+[.7,s*1.2,0],1.55,2.1),.35,mat=hf)
        c=sculpt(ell(np.array(f)-d*.6,(2.2,2.2,1.6)),.5,mat=mat('#e6d5b8')); fur(c,700,2.2,['#f1e4cc','#d8c4a0'],tuple(d),.45,.09)
    antlers(HM@TR(29,0,38.5))
    for s in(-1,1):
        e=union([ell((0,0,0),(6.2,1.5,2.8))]); q=sculpt(e,.45,mat=mat('#7a4a2c')); fur(q,1800,1.5,COAT,(-1,0,.2),.4,.08); i=sculpt(ell((0,s*.95,.1),(4.6,.9,1.8)),.35,mat=mat('#d49c84',rough=.7,sss=.3)); mv=HM@TR(22.5,s*6.6,38.5,rz=-s*.7,ry=.42); move([q,i],mv); bpy.data.objects[-1]
        for h in [z for z in bpy.data.objects if z.type=='CURVES' and np.allclose(np.array(z.matrix_world),np.eye(4)) and len(z.data.curves)<1801 and len(z.data.curves)>1500 and z.get('ear') is None]: h['ear']=1; h.matrix_world=mv
        K=set(bpy.data.objects); ed=mat(attr=True,rough=.04,coat=1.,coatr=.02)
        if out: 
            for k in(-1,1): tube([(34-1.9,s*6.3,34.5-1.9*k),(34,s*6.9,34.5),(34+1.9,s*6.3,34.5+1.9*k)],.6,mat('#120b08',rough=.3))
        else: ball((34.2,s*4.7,34.4),(2.35,1.9,2.35),ed,lambda v:np.ones((len(v),3))*arr('#1c0c05')); ball((34.8,s*6.4,35.3),.42,mat('#ffffff',emc='#ffffff',emit=1.2))
        move([o for o in bpy.data.objects if o not in K],HM)
    sculpt(ell(hp(48.3,0,27.6),(2.6,3,2.3)),.35,mat=mat('#1a100c',rough=.12,coat=1.,bump=('noise',2.5,.3,.2)))
    if harness:
        lea=mat('#8f1020',rough=.4,coat=.35,bump=('noise',1.5,.3,.2)); by=[]
        def strap(c,rx,ry,tilt,n):
            P=ring(c,rx,ry,tilt); tube(P,1.15,lea,12,True,bump=lambda L,A:.35*np.abs(np.cos(A))); 
            for i in range(n): a=-math.pi/2+(i-(n-1)/2)*.52; R=np.array(Euler((0,tilt,0)).to_matrix()); b=R@np.array([math.cos(a)*(rx+1.4),math.sin(a)*(ry+1.4),0])+np.array(c); bell_s(b,1.75)
        strap((9,0,3.4),12.1,12.1,1.45,5); strap((19.6,0,17.5) if not flat else (21,0,5.5),8.6,8.6,.62 if not flat else 1.4,3); K=set(bpy.data.objects)
        tube(ring((39.5,0,29.2),5.1,4.9,1.2),.7,lea,10,True); 
        for s in(-1,1): tube(smoothpath([(39.5,s*4.9,29.6),(33,s*6.2,29.6),(26,s*6.4,31)],20),.62,lea,10)
        move([o for o in bpy.data.objects if o not in K],HM)
    for o in list(bpy.data.objects): move(o,TR(rz=yaw))
def bell_s(c,r): ball(c,r,GOLD()); tube([(c[0]-r*.6,c[1]-r*.86,c[2]-r*.35),(c[0],c[1]-r*1.02,c[2]-r*.4),(c[0]+r*.6,c[1]-r*.86,c[2]-r*.35)],r*.14,mat('#241505'))
def dead():
    deer(0,True,yaw=-.2,flat=True); move(list(bpy.data.objects),Matrix.Translation((-4,0,10.5)))
# ---------- Santa ----------
FE=lambda:mat('#b80f25',rough=.9,sheen=.1,bump=[('noise',1.6,.3,.3),('noise',5,.3,.15)])
SKN=lambda:mat('#f0b18e',rough=.42,sss=.35,sssr=2.2,coat=.08,bump=('noise',4,.06,.1))
def beard(o,n,l,fl=(0,-.3,-1)): fur(o,n,l,['#ffffff','#f6f8fc','#e3e8f1'],fl,.35,.085,mat=WHAIR(),curl=.07,k=7,bend=(0,0,-.2))
def arm(a,b,r=3.5):
    a=np.array(a,float);b=np.array(b,float); d=(b-a)/np.linalg.norm(b-a); m=(a+b)/2+np.array([0,-.6,-1.2]); s=sculpt(union(chain([a,m,b],[r+.7,r,r-.1]),2),.45,mat=FE()); fur(s,2500,.7,[RED,'#a00f22'],None,1,.04)
    c=union([cap(b-d*.8,b+d*.8,3.7,3.7)],1); fluff(c,2600,1.7,.5); sculpt(union([ell(b+d*4.2,3.3),cap(b+d*3.4,b+d*3.6+np.array([0,-1,3.4]),1.6,1.2)],1),.35,mat=mat('#1d6b3e',rough=.85,sheen=.2,bump=('noise',2,.4,.3)))
def santa(hands=((-17,-3,11),(17,-3,11)),bald=False,dead_=False,mouth=2,legs=True,look=(0,-1,0)):
    """front faces the camera, feet at 0, crown near 48"""
    if legs:
        for s in(-1,1):
            sculpt(cap((s*5,0,13),(s*6,0,6),5,4),.5,mat=FE()); sculpt(union([cap((s*6,0,7),(s*6.3,0,2.6),3.7,3.5),cap((s*6.3,0,2.4),(s*8,-5,2.1),3.1,2.9)],2),.4,mat=mat('#15100f',rough=.16,coat=.9,bump=('noise',.7,.12,.3))); fluff(union([cap((s*6-1.6,0,8),(s*6+1.6,0,8),3.7,3.7)]),2200,1.7,.5)
    b=union([ell((0,0,19.5),(13.2,11.5,12.5)),cap((0,0,24),(0,0,30),9.5,6)],5); o=sculpt(b,.6,mat=FE()); fur(o,9000,.75,[RED,'#a00f22'],None,1,.04)
    a=np.linspace(0,TAU,22); fluff(union([cap((11.9*math.cos(p),10.6*math.sin(p),10.5),(11.9*math.cos(q),10.6*math.sin(q),10.5),2.3,2.3) for p,q in zip(a,a[1:])],1),6500,1.9,.6)
    fluff(union(chain([(0,-surf(b,0,z)*0+surf(b,0,z),z) for z in(10,14,18,22,26)],[1.9]*5),1),2400,1.6,.5)
    P=ring((0,0,17),13.7,12.1); tube(P,1.7,mat('#1a1210',rough=.28,coat=.6),12,True)
    y=-13.4
    for u,v in(((-3.6,y,20),(3.6,y,20)),((3.6,y,20),(3.6,y,14)),((3.6,y,14),(-3.6,y,14)),((-3.6,y,14),(-3.6,y,20)),((0,y-.4,17),(3.6,y-.4,17))): sculpt(cap(u,v,.85,.85),.25,mat=GOLD())
    for s,h in zip((-1,1),hands): arm((s*9,-1,27),h)
    hd=[(ell((0,0,38),(8.3,7.8,9.4 if bald else 8.6)),2)]+[(ell((s*4.6,-5.4,35.6),(3,2.6,2.5)),1.5) for s in(-1,1)]+[(ell((s*8.3,.5,37.5),(1.5,1.6,2.4)),.8) for s in(-1,1)]
    H=union(hd); ck=arr('#d9574d'); sk=arr('#efb594')
    def hc(v): 
        k=np.zeros(len(v))
        for s in(-1,1): k=np.maximum(k,np.exp(-((v-np.array([s*4.8,-7.4,35.4]))**2).sum(1)/6))
        return sk+(ck-sk)*(k*.75)[:,None]
    sculpt(H,.4,'head',hc,mat(attr=True,rough=.38,sss=.3,sssr=2,coat=.25 if bald else .05,coatr=.12,bump=('noise',4,.05,.1)))
    sculpt(ell((0,-9.8,36.7),(2.7,2.6,2.3)),.3,mat=mat('#dc6d5c',rough=.35,sss=.4,coat=.2))
    for s in(-1,1):
        if dead_:
            for q in(-1,1): tube([(s*3.1-1.7,-7.6,39.6-1.7*q),(s*3.1,-8.2,39.6),(s*3.1+1.7,-7.6,39.6+1.7*q)],.55,mat('#16232b',rough=.4))
        else: eye((s*3.1,-6.3,39.5),1.95,look,'open',iris=('#143a63','#4a97d6'))
        e=sculpt(cap((s*1.6,-7.6,42.6),(s*5.2,-6.7,42.4),.8,.6),.3,mat=mat('#eef2f8')); beard(e,700,1.7,(s,0,.3))
    bd=union([ell((0,-3.6,28.6),(8.6,5.5,5.4)),ell((0,-6.5,25),(6.4,4.5,6.5)),ell((0,-6.5,20.5),(3.2,3,4)),cap((-8.2,-1,35),(-7.5,-3,30),1.3,2.8),cap((8.2,-1,35),(7.5,-3,30),1.3,2.8)],3); o=sculpt(bd,.6,mat=mat('#edf1f7',rough=.9)); beard(o,17000,3.0)
    sculpt(ell((0,-11.0,31.6),(2,1.2,mouth*.75)),.25,mat=mat('#5a121b',rough=.3))
    if dead_: sculpt(union(chain([(.6,-10.6,31.8),(1.4,-12.6,30.6),(2,-12.8,27.6)],[1.5,1.6,1.4]),1),.25,mat=mat('#e8606e',rough=.25,sss=.4,coat=.5))
    for s in(-1,1): o=sculpt(union(chain([(s*.6,-10.4,34),(s*4,-9.8,33),(s*7.6,-8,33.8)],[1.2,1.4,.5]),1),.35,mat=mat('#f2f5fa')); beard(o,2200,1.5,(s,0,-.25))
    if bald:
        for s in(-1,1): o=sculpt(ell((s*7.9,2,38.5),(1.7,4,3.8)),.45,mat=mat('#edf1f7')); beard(o,1600,3,(s*.8,.3,.4))
        p=np.array([[-.6,0,47],[.3,-.5,47.2],[1,.3,47]]); strands(p,np.array([[-.3,0,1],[.2,0,1],[.5,0,.9]]),5,.09,hairm(),(1.6,0,-.7),9,np.ones((3,3))*.9,.05)
    else: hat(TR(.5,0,43.5,s=.61))
# ---------- sleigh ----------
def sleigh(p=None,threw=False,empty=False,yaw=-.2):
    """p None: Santa drives. 0..1: lifting a present out behind"""
    pr=[(-42,20),(-43.5,5),(-40,-4),(-33,-9.6),(-22,-12),(14,-12),(24,-9),(29,-2),(30.5,9),(26,4.5),(19,2.6),(12,2.6),(-15,2.6),(-24,5),(-29,11),(-31.5,20),(-34,24),(-38,24.6)]
    P2=smoothpath([(a,0,b) for a,b in pr],90,True)[:,[0,2]]; pt=mat('#b30d20',rough=.22,coat=1.,coatr=.04,metal=.25,spec=.6)
    slab([tuple(q) for q in P2],-13,13,pt,1.3,4); g=GOLD()
    top=smoothpath([(-42,0,20),(-38,0,24.8),(-34,0,24.2),(-31.3,0,19),(-28.5,0,10.8),(-23,0,4.6),(-15,0,2.7),(0,0,2.6),(12,0,2.6),(21,0,3.2),(30,0,9.6)],90)
    for s in(-1,1):
        q=top.copy(); q[:,1]=s*13.2; tube(q,1.25,g,14)
        rn=smoothpath([(-42,s*11,-17.5),(-39,s*11,-21.6),(-34,s*11,-22),(0,s*11,-22),(20,s*11,-22),(29,s*11,-20),(33.5,s*11,-13),(32,s*11,-6.5),(27.5,s*11,-6),(27,s*11,-9.5)],90); tube(rn,1.25,g,14)
        for a,b in((-24,-26),(-8,-8),(10,12)): tube([(a,s*10,-10),(a*.5+b*.5,s*10.6,-16),(b,s*11,-21.6)],np.array([1.7,1,1.4]),g,12)
        for cx,k in((-20,1),(-4,1.05),(12,1)):
            t=np.linspace(0,1,50); a=t*TAU*1.35; r=(4.4*(1-t)+.5)*k; X=cx+np.cos(a)*r; Z=-4.6+np.sin(a)*r; tube(np.stack([X,np.full(50,s*13.4),Z],1),np.linspace(.7,.35,50),g,10); tube(smoothpath([(cx+4.4*k,s*13.4,-4.6),(cx+6.5,s*13.4,-1.6),(cx+10,s*13.4,-1.7)],16),np.linspace(.65,.3,16),g,10)
        ball((-37,s*13.2,25),2,g)
    sk=union([ell((-20,1,14),(15,11,15.5)),cap((-23,1,27),(-25,1,33),5,4.4),ell((-26,1,37),(8,6.6,4))],3)
    w=lambda p:sk(p)+.5*np.sin(p[...,0]*.9+p[...,1]*.5)*np.exp(-((p[...,2]-28)/7)**2)
    w.bb=sk.bb; o=sculpt(w,.55,mat=mat('#8f6a3d',rough=.95,var=.15,bump=[('weave',1.05,.55,.5),('noise',.25,.4,1.5)])); fur(o,3500,1.2,['#b58c58','#7a5830'],None,1,.03,jit=.5,curl=.3); tube(ring((-23.7,1,30),5.4,5.1,.12),.95,mat('#ead7a4',rough=.7,bump=('weave',2,.5,.3)),12,True,bump=lambda L,A:.2*np.sin(L*3+A*2))
    gift(TR(-7,-3,8,rz=.35,ry=.12),14,13,1)
    if not empty:
        B=set(bpy.data.objects)
        if p is None: M=TR(6,0,-3.5,rz=1.12); tg=[(27,-6,9.6),(27,5,9.2)]
        else:
            M=TR(6-10*p if not threw else -3,0,-3.5,rz=-1.12); gx,gy=(-14-44*p,-32-16*math.sin(p*math.pi)+4*p) if not threw else (-58,-28); h=(gx+16,-7,-gy-(4 if not threw else -8)); tg=[(max(h[0],h[0]),6,h[2]),h]
        iv=M.inverted(); hs=[]
        for t in tg:
            v=iv@Vector(t); hs.append(v)
        hs.sort(key=lambda v:v.x); santa([tuple(v) for v in hs],legs=False,look=(0.0,-1,.02)); move([o for o in bpy.data.objects if o not in B],M)
    for o in list(bpy.data.objects): move(o,TR(rz=yaw))
# ---------- presents ----------
WR=[('#c4142b','#ffe2a0','snow'),('#12804e','#ffffff','stripe'),('#1f6fc0','#ffffff','dot'),('#eda51c','#c9142b','star')]
def paper(k,w,h):
    from PIL import Image,ImageDraw
    c,rb,kind=WR[k]; n=512; im=Image.new('RGB',(n,n),c); d=ImageDraw.Draw(im); lt=tuple(int(int(c[i:i+2],16)*.42+255*.58) for i in(1,3,5)); s=n/6
    for i in range(-1,8):
        for j in range(-1,8):
            x=(i+.5*(j%2))*s+s/2; y=j*s+s/2
            if kind=='snow':
                for a in range(6):
                    q=a*TAU/6; ex,ey=x+math.cos(q)*s*.34,y+math.sin(q)*s*.34; d.line([x,y,ex,ey],fill=lt,width=5); mx,my=x+math.cos(q)*s*.2,y+math.sin(q)*s*.2
                    for z in(-.7,.7): d.line([mx,my,mx+math.cos(q+z)*s*.12,my+math.sin(q+z)*s*.12],fill=lt,width=4)
            if kind=='dot': d.ellipse([x-s*.17,y-s*.17,x+s*.17,y+s*.17],fill=lt)
            if kind=='star': d.polygon([(x+math.sin(a*math.pi/5)*s*(.3 if a%2==0 else .13),y-math.cos(a*math.pi/5)*s*(.3 if a%2==0 else .13)) for a in range(10)],fill='#fff3c4')
    if kind=='stripe':
        for i in range(-12,14): d.line([i*n/6,n,i*n/6+n,0],fill=lt,width=22)
    f=f'/tmp/w{k}.png'; im.save(f); return bpy.data.images.load(f)
def gift(M,w,h,k,big=1):
    """box standing on the origin"""
    m=imgmat(paper(k,w,h),rough=.22,coat=.65,coatr=.12,spec=.6); rb=WR[k][1]; rm=mat(rb,rough=.27,coat=.4,coatr=.2,spec=.6); O=[]
    def bx(a,z0,z1,mt,bev,uv=True):
        o=cube((0,0,(z0+z1)/2),(a,a,z1-z0),mt,bev); me=o.data; l=me.uv_layers.new(name='UV'); 
        for pl in me.polygons:
            n=pl.normal
            for li in pl.loop_indices:
                v=me.vertices[me.loops[li].vertex_index].co; q=(v.x,v.y) if abs(n.z)>.7 else ((v.x,v.z) if abs(n.y)>.7 else (v.y,v.z)); l.data[li].uv=(q[0]/w+.5,q[1]/w)
        O.append(o); return o
    lh=h*.25; bx(w*.95,0,h-lh+.3,m,.7); bx(w*1.03,h-lh,h,m,.8); q=w*.15
    for sx,sy in((q,w*.965),(w*.965,q)): O.append(cube((0,0,(h-lh)/2),(sx,sy,h-lh),rm,.3))
    for sx,sy in((q,w*1.05),(w*1.05,q)): O.append(cube((0,0,h-lh/2+.12),(sx,sy,lh+.35),rm,.35))
    O+=bow(TR(0,0,h+.4,rz=.3),rb,min(1.05,w/34)); return move(O,M)
