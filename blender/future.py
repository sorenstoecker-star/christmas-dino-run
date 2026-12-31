from props import *; from wear import *; from dino import dino
ST=lambda:mat('#b9c3cf',metal=1.,rough=.24,bump=[('noise',.4,.08,.4),('noise',4,.1,.08)])
DK=lambda:mat('#2a3140',metal=.85,rough=.32,bump=('noise',.8,.08,.3))
RD=lambda:mat('#c0142a',metal=.65,rough=.2,coat=1.,coatr=.03)
def NE(c,e=3.): return mat(c,emc=c,emit=e)
CY,PK,GR,AM,VI='#35e6ff','#ff3fa4','#3dff8f','#ffb52e','#9a5cff'
def text(s,size,x,y,z,m,ext=.5,rz=0):
    cu=bpy.data.curves.new('t','FONT'); cu.body=s; cu.size=size; cu.align_x='CENTER'; cu.align_y='CENTER'; cu.extrude=ext; cu.offset=size*.02; t=bpy.data.objects.new('t',cu); bpy.context.scene.collection.objects.link(t); t.matrix_world=TR(x,y,z,rx=math.pi/2,rz=rz); cu.materials.append(m); return t
def bolt(x,y,z,r=.8): ball((x,y,z),(r,r*.6,r),ST(),seg=12)
def bolts(x0,x1,z0,z1,y,r=.8):
    for a in(x0,x1):
        for b in(z0,z1): bolt(a,y,b,r)
def scene_rot(a): 
    for o in list(bpy.data.objects): move(o,TR(rz=a))
def booth():
    cube((0,0,2),(35,30,4),DK(),.8); cube((0,0,57),(35,30,9),RD(),1.4); cube((0,0,63),(30,25,3),ST(),1); 
    for x in(-15.5,15.5):
        for y in(-13,13): cube((x,y,28),(3,3,50),ST(),.7)
    gl=mat('#1e6f8a',metal=.1,rough=.06,coat=1.,coatr=.02,emc='#1fb6d8',emit=.3); cube((0,11,28),(29,1,50),gl,.2); 
    for s in(-1,1): cube((s*14.5,0,28),(1,24,50),gl,.2)
    for z in(16,40): cube((0,-13,z) if z<20 else (0,12.4,z),(29,1.2,1.2),ST(),.3)
    cube((0,-13,8),(29,1.4,11),RD(),.6); cube((2,6,33),(17,7,24),DK(),1); cube((5,2,38),(9,1.2,8),NE(CY,1.8),.3)
    for i in range(3):
        for j in range(3): cube((2+i*3,2,31-j*3),(2,1.4,2),ST(),.4)
    tube(smoothpath([(-7,-1,42),(-9.5,-2,37),(-9.5,-2,31),(-7,-1,26)],30),np.interp(np.linspace(0,1,30),[0,.14,.3,.7,.86,1],[2.6,2.6,1.4,1.4,2.6,2.6]),mat('#14161c',rough=.2,coat=.8),16); tube(smoothpath([(-7,-1,25),(-6,-4,18),(-1,-3,17),(1,2,24)],40),.55,ST(),8)
    text('PHONE',7.2,0,-15.4,57,NE('#ffffff',2.4)); tube([(-17,-14.6,51.8),(17,-14.6,51.8)],.6,NE(CY),8); tube([(-17,-14.6,62),(17,-14.6,62)],.6,NE(CY),8); snowblob((-3,0,65),(12,9,1.6),.5); bolts(-13,13,4.5,11.5,-14)
    scene_rot(-.3)
def atm():
    slab([(-20,0),(20,0),(20,55),(-20,55)],-8,14,ST(),1.8); cube((0,-9,49),(41,4,11),mat('#125bd0',metal=.5,rough=.2,coat=1.),1.2); text('ATM',10,0,-11.4,49,NE('#ffffff',2.6))
    cube((0,-9,33),(30,3,17),DK(),1); cube((-4,-10.8,33.4),(18,1,13),NE('#1f9dff',1.2),.4); text('$',10,-4,-11.6,33.4,NE('#eaffff',3)); 
    for i,c in enumerate((GR,AM,PK)): cube((10,-10.8,38-i*4.6),(4,1.2,2.4),NE(c,2),.5)
    m=Matrix(); K=set(bpy.data.objects); cube((0,0,0),(34,11,3),DK(),.8)
    for i in range(4):
        for j in range(3): cube((-9+i*4,-3+j*3,2),(3,2.2,1.4),ST() if i<3 else NE((GR,AM,'#ff3b3b')[j],1.4),.4)
    cube((10,0,1.8),(9,1.6,.8),NE(GR,2.2),.2); move([o for o in bpy.data.objects if o not in K],TR(0,-13,21,rx=.42))
    cube((0,-9,10.5),(26,3,5),DK(),.8)
    for i in range(3): o=cube((0,0,0),(15,7,.35),mat('#5fbf77',rough=.7,bump=('noise',1,.4,.2)),.1); move(o,TR(-1+i*1.6,-12.5-i*.8,9.2-i*.7,rx=.35+i*.22,rz=.1*(i-1)))
    cube((0,2,1.5),(44,26,3),DK(),.8); snowblob((2,2,56),(15,8,1.8),.5); bolts(-17.5,17.5,4.5,41,-8.4); scene_rot(.3)
def vend():
    slab([(-22,0),(22,0),(22,64),(-22,64)],-9,15,RD(),2); cube((-6,-9.6,35),(27,2,46),DK(),.8); cube((-6,-10.5,35),(24.5,1,43),mat('#0f2233',rough=.08,coat=1.,emc='#6fe0ff',emit=.35),.3); C=[PK,GR,AM,CY,'#ff5a3c',VI]
    for j in range(4):
        cube((-6,-11.6,17.4+j*10.4),(24.5,2,.8),ST(),.2)
        for i in range(5): x=-15.6+i*4.8; lathe([(.01,0),(1.7,0),(1.9,.5),(1.9,5.8),(1.4,6.8),(.01,6.9)][::1],mat(C[(i+j*2)%6],metal=.55,rough=.18,coat=1.,emc=C[(i+j*2)%6],emit=.25),20,(x,-12.4,18+j*10.4))
    cube((14.5,-9.8,44),(9,2,14),DK(),.7); cube((14.5,-11,48),(7,1,4),NE(GR,1.8),.3)
    for i in range(3):
        for j in range(3): cube((12.2+i*2.4,-11,42.4-j*2.2),(1.7,1,1.4),ST(),.3)
    cube((14.5,-10,30),(3,2,5),ST(),.5); cube((-6,-10,6.5),(22,2.4,7),DK(),.8); text('SNACKS',6.4,-1,-9.8,60.4,NE('#ffffff',2.6)); tube([(-22,-9.6,3),(-22,-9.6,61)],.6,NE(PK),8); tube([(22,-9.6,3),(22,-9.6,61)],.6,NE(PK),8); snowblob((0,3,65),(17,9,1.9),.5); scene_rot(-.26)
def server():
    slab([(-17,0),(17,0),(17,62),(-17,62)],-8,14,DK(),1.4)
    for j in range(8):
        z=7+j*6.9; cube((0,-9,z),(30,2,5.6),ST() if j%3 else mat('#3a4354',metal=.9,rough=.25),.5)
        for i in range(6): 
            if rng.random()<.86: ball((-12+i*2.6,-10.4,z+1),(.75,.5,.75),NE([GR,CY,AM,'#ff4040'][rng.integers(0,4)],4),seg=10)
        for i in range(5): cube((5+i*2,-10.2,z),(.8,.6,3.6),mat('#10131a',rough=.5),.1)
    for i,c in enumerate((PK,CY,AM,GR)): tube(smoothpath([(-13+i*2,-10.6,54-i*7),(-19-i*1.5,-14,44-i*6),(-15,-15,26-i*4),(-11+i*4,-10.6,12+i*3)],50),.75,mat(c,rough=.3,coat=.7),10)
    cube((0,2,1.5),(37,25,3),ST(),.7); snowblob((0,2,63),(13,8,1.8),.5); scene_rot(-.32)
def tvs():
    def tv(M,w,h,c,face):
        K=set(bpy.data.objects); cube((0,0,h/2),(w,16,h),ST(),1.8); cube((-w*.08,-8,h/2),(w*.74,2,h*.8),DK(),1.2); o=sculpt(ell((-w*.08,-4,h/2),(w*.37,6.6,h*.42)),.35,mat=mat(c,rough=.08,coat=1.,emc=c,emit=.9)); 
        for i in range(2): ball((w*.39,-8.4,h*(.7-.25*i)),(1.5,1,1.5),mat('#f3b43a',metal=1.,rough=.2),seg=16)
        for i in range(4): cube((w*.39,-8.4,h*(.3-.05*i)),(3.4,.6,.5),mat('#10131a'),.1)
        text(face,h*(.42 if len(face)<3 else .34),-w*.08,-11.1,h/2,NE('#ffffff',2.6),.3); move([o for o in bpy.data.objects if o not in K],M)
    tv(TR(0,0,0),48,25,'#1f7dff',':)'); tv(TR(-5,1,25.3,rz=.16),36,20,'#ff2f8e','X_X'); tv(TR(4,0,45.6,rz=-.2),25,14,'#22d47a','OK')
    for s in(-1,1): tube([(4,2,59),(4+s*8,2,69)],np.array([.6,.35]),ST(),8); ball((4+s*8,2,69),.95,NE('#ff4040',3),seg=14)
    scene_rot(-.24)
def dish():
    cube((0,0,2),(40,24,4),DK(),1); cube((0,0,9),(20,16,12),ST(),1.4); bolts(-8,8,5,13,-8.4); tube([(0,0,14),(0,0,24)],3.4,ST(),24); ball((0,0,25),4.6,DK()); K=set(bpy.data.objects); pr=[(.01,0),(6,.7),(12,2.7),(18,6.2),(22.5,10.2),(23.4,10.4),(22.6,9),(18,5),(12,1.5),(6,-.5),(.01,-1.2)]; lathe(pr[::-1],mat('#d5dde6',metal=.8,rough=.22),80)
    for a in range(3): t=a*TAU/3+.5; tube([(16*math.cos(t),16*math.sin(t),5),(0,0,20)],.6,ST(),8)
    ball((0,0,20),2.4,NE('#ff4040',3)); tube(ring((0,0,10.4),23,23),.7,NE(CY),8,True); move([o for o in bpy.data.objects if o not in K],TR(-1,-2,27,ry=-.62,rx=.62)); cube((0,-8.6,9),(9,1,5),NE(GR,1.6),.4); scene_rot(-.2)
def vac():
    lathe([(.01,18),(12,17.6),(19,15.6),(22.4,11),(22.8,6),(21.6,2.4),(.01,2)][::-1],ST(),90); tube(ring((0,0,8),22.6,22.6),1.1,NE('#ff3b3b',3),10,True); lathe([(.01,3.4),(7,3.2),(8.6,1.6),(9,0)][::-1],DK(),60,(0,0,17)); lathe([(.01,.9),(3,.8),(3.6,0)][::-1],NE(CY),40,(0,0,20.4))
    for s in(-1,1): o=sculpt(cap((0,0,0),(6.4,0,-2.6),1.6,1.6),.25,mat=NE('#ffef6a',3.4)); move(o,TR(s*3 if s>0 else -9.4,-21.4,14.2 if s<0 else 11.6)@(Matrix.Identity(4) if s<0 else Matrix.Rotation(-.75,4,'Y')))
    for i in range(7): sculpt(cap((-9+i*3,-22.2+abs(i-3)*.35,5.6),(-9+i*3,-22.6+abs(i-3)*.35,2.6),1.35,.2),.25,mat=mat('#e8eef5',metal=1.,rough=.15))
    for s in(-1,1): ball((s*15,-4,3),(4,4,3.6),mat('#14161c',rough=.6)); 
    for i in range(14): a=rng.uniform(0,TAU); tube([(-19+rng.uniform(-1,1),-10,3),(-24+rng.uniform(-3,2),-13+rng.uniform(-3,3),.4)],.35,mat('#ffb52e',rough=.6),5)
def drone(k=0):
    sculpt(union([ell((0,0,0),(13,9,6.4)),cap((-8,0,-.5),(-13,0,-1.5),5,3.6)],3),.4,mat=RD()); ball((-13.8,-1.5,-1),(3.8,4.2,4),mat('#0c0f16',rough=.05,coat=1.)); ball((-16.4,-2.6,-1),2,NE('#ff3b3b',5)); tube(ring((0,0,.2),12.9,9),.7,ST(),10,True); text('HO',6.4,2,-8.7,.4,NE('#ffffff',2),.4)
    for i,(a,b) in enumerate(((-15,-11),(15,-11),(-15,11),(15,11))):
        tube([(a*.4,b*.4,2),(a,b,6)],np.array([1.7,1.1]),ST(),12); lathe([(.01,4),(1.6,4),(1.8,0),(.01,0)][::-1],DK(),20,(a,b,5)); r=k*.8+i
        for q in range(2): o=sculpt(ell((0,0,0),(8.6,1.3,.35)),.25,mat=mat('#dfe7f0',metal=.7,rough=.2)); move(o,TR(a,b,9.6,rz=r+q*math.pi/2,rx=.1))
        tube(ring((a,b,9.4),9.3,9.3),.45,NE(CY if i%2 else PK,2.6),8,True); ball((a,b,10),1.2,GOLD(),seg=14)
    for s in(-1,1): tube(smoothpath([(-8,s*5,-5),(-9,s*6,-10),(-4,s*6,-11),(9,s*6,-11)],20),.7,ST(),8)
    scene_rot(.22)
# ---------- Mech Santa ----------
def limb(a,b,r,mt): 
    a=np.array(a,float);b=np.array(b,float); tube([a,a+(b-a)*.5,b],r*.55,ST(),18); d=(b-a); p=a+d*.18; q=a+d*.86; sculpt(cap(p,q,r,r*.82),.5,mat=mt); 
    n=d/np.linalg.norm(d); s=np.cross(n,[0,1,0]); s/=np.linalg.norm(s)+1e-6; tube([a+s*r*1.15,b+s*r*1.05],r*.2,GOLD(),8)
def claw(b,M=None,open_=.55):
    b=np.array(b,float); ball(b,5.4,ST()); 
    for i in range(3): a=i*TAU/3+.5; d=np.array([math.cos(a),0,math.sin(a)]); P=smoothpath([b+d*2.5+[0,-3,0],b+d*7+[0,-6,0],b+d*(4+open_*4)+[0,-11,0]],16); tube(P,np.linspace(2.3,.9,16),DK(),12)
    ball(b+np.array([0,-4.6,0]),2.4,NE(CY,3))
def mhead(eyes=True,dead_=False):
    """steel head, origin at the neck"""
    lathe([(.01,0),(9,0),(11.6,3),(12.2,9),(11.4,15),(9,18),(.01,18.4)][::1],mat('#d9b09a',metal=.75,rough=.25),64); cube((0,-9.6,12.6),(20,6,6.4),DK(),1.6)
    for s in(-1,1): ball((s*4.8,-12.6,12.6),(2.7,1.4,2.3),NE('#ff2a2a',5) if eyes else mat('#141418',rough=.2,coat=1.),seg=28); move(lathe([(.01,2),(3.2,2),(3.8,0),(.01,0)][::-1],GOLD(),28),TR(s*12,0,10,ry=s*math.pi/2))
    ball((0,-12.4,8.2),2.7,mat('#ff4a4a',metal=.5,rough=.12,coat=1.,emc='#ff3030',emit=.6))
    wh=mat('#eef3f8',metal=.85,rough=.16)
    for r,(n,l,z,yy) in enumerate(((9,19,4.6,-8.4),(8,14,5.4,-10.4),(7,9,6,-12))):
        for i in range(n): u=(i/(n-1)-.5)*2; x=u*10.5*(1-r*.13); tube(smoothpath([(x,yy+abs(u)*5,z),(x*1.02,yy-1.6+abs(u)*5,z-l*.45),(x*.62,yy-.6+abs(u)*3,z-l*(1-abs(u)*.45))],20),np.concatenate([np.full(12,1.75),np.linspace(1.75,.4,8)]),wh,12)
    for s in(-1,1): tube(smoothpath([(0,-13.4,5.8),(s*5,-13.8,5.2),(s*10.5,-10.4,7.4)],20),np.linspace(2.1,.7,20),wh,14); o=cube((0,0,0),(7.4,2,1.9),wh,.6); move(o,TR(s*5,-12.4,17,ry=s*.32))
    lathe([(12.4,0),(14.4,1),(14.8,3.4),(14.4,5.8),(12.4,6.6)],mat('#eef3f8',metal=.7,rough=.2),64,(0,0,16.4)); tube(ring((0,0,19.8),14.9,14.9),.7,NE(CY,3),8,True)
    P=smoothpath([(0,0,21),(1,0,29),(-2,0,37),(-10,0,40.5),(-18,0,35)],70); R=np.interp(np.linspace(0,1,70),[0,.35,.7,1],[12.4,9,5.4,2.6]); tube(P,R,RD(),40,bump=lambda L,A:-.55*((L%7)<.9)); ball((-19.5,0,32.4),4.6,NE('#ffffff',1.7))
def mech(arms=2,legs=True,head=True,eyes=True,hands=None,stand=False,yaw=0,sag=0):
    """origin at the middle of the chest, about 100 tall"""
    R=RD(); lathe([(.01,-24),(12,-24),(19,-20),(22,-10),(23,0),(21.5,9),(15,17),(9,19),(.01,19)],R,90); tube(ring((0,0,-10),23.2,23.2),2.6,DK(),14,True); cube((0,-22.8,-10),(13,4,11),GOLD(),1.2); cube((0,-24.6,-10),(8,2,6.4),DK(),.6); ball((0,-23.6,4),(6,3,6),NE(CY,3.4)); move(tube(ring((0,0,0),6.8,6.8),1.4,ST(),12,True),TR(0,-22.6,4,rx=math.pi/2))
    for z in(13.5,): tube(ring((0,0,z),18.6,18.6),1.9,mat('#eef3f8',metal=.75,rough=.2),12,True)
    tube(ring((0,0,-22.4),16.6,16.6),2.6,mat('#eef3f8',metal=.75,rough=.2),12,True)
    for i in range(12): a=i*TAU/12+.13; ball((22.2*math.cos(a),22.2*math.sin(a),-1.8+math.sin(a*0)),1,ST(),seg=12)
    for s in(-1,1): tube(smoothpath([(s*9,14,10),(s*11,20,24),(s*13,20,31)],20),np.linspace(4,3.2,20),ST(),18); ball((s*13,20,32),(2.7,2.7,1.4),NE(AM,2.5))
    hands=hands or [(-41,-10,-22),(41,-10,-22)]
    for i,s in enumerate((-1,1)):
        if i>=arms: 
            tube([(s*19,0,10),(s*25,-1,9)],3,DK(),14); 
            for q in range(4): tube(smoothpath([(s*24,0,9),(s*(28+q),-2+q,8+q*2),(s*(30+q*1.4),-3,2+q*4)],12),.5,mat((PK,AM,CY,GR)[q],rough=.3),6)
            continue
        i=1-i if arms==1 and False else i
        sh=np.array([s*24,0,10]); ball(sh,9.6,R); tube(ring(sh,9.8,9.8,.5*s),1.1,GOLD(),10,True); h=np.array(hands[i],float); m=(sh+h)/2+np.array([s*5,2,-3]) if h[2]<20 else (sh+h)/2+np.array([s*4,2,-2]); limb(sh,m,5.2,ST()); ball(m,5.6,DK()); limb(m,h,5.6,R); claw(h)
    if legs:
        for s in(-1,1):
            hp=(s*10,0,-22); k=(s*13,-3,-36); f=(s*13.5,0,-50 if stand else -47); ball(hp,6.6,DK()); limb(hp,k,5.4,ST()); ball(k,5.6,DK()); limb(k,f,6.6,R); fz=f[2]; sculpt(union([cap((f[0],2,fz-3),(f[0],-8,fz-5),7.4,6)],1),.5,mat=DK()); tube(ring((f[0],0,fz+3.2),7.6,7.6),1.9,mat('#eef3f8',metal=.7,rough=.2),12,True); 
            if not stand: ball((f[0],1,fz-10),(4.6,4.6,2),NE(AM,4))
    else:
        for s in(-1,1): ball((s*10,0,-24),5.4,DK()); tube(smoothpath([(s*10,0,-26),(s*11,-2,-32),(s*8,-1,-36)],12),.7,mat(PK,rough=.3),6)
    if head: K=set(bpy.data.objects); mhead(eyes); move([o for o in bpy.data.objects if o not in K],TR(0,-2,18.5+sag))
    else: tube(smoothpath([(0,0,18),(1.5,-1,22),(-1,0,26),(2,0,30)],30),1.3,ST(),10); tube(ring((0,0,19),7,7),1.6,DK(),10,True)
    if yaw: scene_rot(yaw)
def spring(n=7,h=26): 
    t=np.linspace(0,1,160); tube(np.stack([np.cos(t*n*TAU)*5,np.sin(t*n*TAU)*5,t*h],1),1.1,ST(),10)
def marm():
    limb((-30,0,6),(-6,2,9),5.2,ST()); ball((-6,2,9),6,DK()); limb((-6,2,9),(24,0,7),6,RD()); ball((-32,0,7),8.6,RD()); 
    b=np.array([26,0,7.]); ball(b,5.8,ST())
    for i in range(3): a=i*TAU/3; d=np.array([0,math.cos(a),math.sin(a)]); tube(smoothpath([b+d*3+[3,0,0],b+d*7.4+[6,0,0],b+d*5.5+[12,0,0]],16),np.linspace(2.4,.9,16),DK(),12)
    for q in range(5): tube(smoothpath([(-38,0,8),(-43-q,-1+q,9+q*2),(-45-q*.6,q-2,4+q*4)],12),.6,mat((PK,AM,CY,GR,'#fff')[q] if q<4 else '#ffffff',rough=.3),6)
    move(list(bpy.data.objects),TR(z=2,rz=-.15))
def mleg():
    limb((-28,0,8),(-2,0,10),6,ST()); ball((-2,0,10),6.4,DK()); limb((-2,0,10),(24,0,9),7,RD()); sculpt(union([cap((28,2,9),(31,0,20),7.4,6)],1),.5,mat=DK()); move(tube(ring((0,0,0),8,8),2,mat('#eef3f8',metal=.7,rough=.2),12,True),TR(21,0,9,ry=math.pi/2)); ball((-29,0,8),7,DK()); ball((36,0,8),(2,4.6,4.6),NE(AM,2))
    for q in range(4): tube(smoothpath([(-34,0,8),(-40-q,-1+q,9+q*2),(-42,q-2,4+q*4)],12),.6,mat((PK,AM,CY,GR)[q],rough=.3),6)
    move(list(bpy.data.objects),TR(z=1,rz=.12))
def mwreck(): mech(0,False,False); move(list(bpy.data.objects),TR(0,0,22,ry=1.25))
def mgift(k):
    c=(PK,CY,GR,AM)[k]; w=30; cube((0,0,15),(w,w,29),ST() if k%2 else DK(),1.6)
    for a in(-1,1):
        for b in(-1,1): tube([(a*(w/2-.4),b*(w/2-.4),2),(a*(w/2-.4),b*(w/2-.4),28)],1.1,NE(c),8)
    for z in(1.5,28.5): 
        for a,b in(((-1,-1),(1,-1)),((1,-1),(1,1)),((-1,-1),(-1,1)),((-1,1),(1,1))): tube([(a[0]*(w/2-.4),a[1]*(w/2-.4),z),(b[0]*(w/2-.4),b[1]*(w/2-.4),z)],1.1,NE(c),8)
    for s,(x,y,rz) in enumerate(((0,-15.6,0),(15.6,0,math.pi/2))): text('!',19,x,y,15,NE(c,3.4),.5,rz)
    lathe([(.01,2),(4,2),(5,0),(.01,0)][::-1],DK(),30,(0,0,29.4)); ball((0,0,33),3,NE('#ff3b3b',4)); scene_rot(-.36)
# ---------- the city ----------
def boxuv(w,d,h,z0,m,M=None,su=40.,bev=.8):
    o=cube((0,0,z0+h/2),(w,d,h),m,bev); me=o.data; l=me.uv_layers.new(name='UV')
    for pl in me.polygons:
        n=pl.normal
        for li in pl.loop_indices: v=me.vertices[me.loops[li].vertex_index].co; q=(0.001,0.001) if abs(n.z)>.7 else ((v.x,v.z) if abs(n.y)>.7 else (v.y+w,v.z)); l.data[li].uv=(q[0]/su+.5,q[1]/su)
    if M: move(o,M)
    return o
def windows(c1,c2,seed,dens=.55):
    r=np.random.default_rng(seed); n=512; k=8; im=Image.new('RGB',(n,n),(0,0,0)); d=ImageDraw.Draw(im); s=n//k
    for i in range(k):
        for j in range(k*2):
            if r.random()<dens: c=c1 if r.random()<.7 else c2; b=r.uniform(.35,1); q=tuple(int(int(c[a:a+2],16)*b) for a in(1,3,5)); d.rectangle([i*s+12,j*s//2+8,i*s+s-12,j*s//2+s//2-8],fill=q)
    f=f'/tmp/win{seed}.png'; im.save(f); g=bpy.data.images.load(f); m,t,b=nodes('win'); setp(b,metal=.8,rough=.25); b.inputs['Base Color'].default_value=hexc('#39445f'); x=t.nodes.new('ShaderNodeTexImage'); x.image=g; t.links.new(x.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=1.5; return m
def tower(k):
    c=(CY,PK,VI,AM)[k]; w1=windows(('#7fe9ff','#ffd08a','#ffb0e0','#9fd0ff')[k],'#ffe7b0',k+5); H=(190,150,220,172)[k]; w=(46,58,42,54)[k]
    boxuv(w,36,H*.62,0,w1); boxuv(w*.76,28,H*.28,H*.62,w1); boxuv(w*.46,18,H*.1,H*.9,w1)
    for z,ww,d in((H*.62,w,36),(H*.9,w*.76,28),(H*.3,w+1.6,37)): P=[(-ww/2,-d/2,z),(ww/2,-d/2,z),(ww/2,d/2,z),(-ww/2,d/2,z)]; [tube([P[i],P[(i+1)%4]],1.1,NE(c,2.6),8) for i in range(4)]
    tube([(0,0,H),(0,0,H+24)],np.array([1.4,.5]),ST(),10); ball((0,0,H+24),1.8,NE('#ff3b3b',5))
    if k in(1,3): cube((0,-20,H*.44),(w*.8,2,26),DK(),1); text(('','HO HO','','XMAS\n3000')[k],12 if k==1 else 10.5,0,-21.6,H*.44,NE(c,3.4),.5)
    if k==2: tube(ring((0,0,H*.78),30,30,.12),1.8,ST(),14,True); tube(ring((0,0,H*.78+1.6),30,30,.12),.7,NE(PK),8,True)
    snowblob((0,-6,H*.62),(w*.36,8,2),.8); scene_rot((.3,-.28,.25,-.3)[k])
def mtree(k=0):
    m=mat('#1f9c6a',metal=.9,rough=.2,coat=.6) if k==0 else ST(); tube([(0,0,0),(0,0,20)],4,DK(),20); cube((0,0,1.5),(26,20,3),DK(),1)
    for i in range(5):
        z=14+i*16.5; r=36*(1-i*.17); lathe([(.01,z+1),(r*.6,z+1),(r,z-2),(r+.8,z),(r*.55,z+13),(r*.3,z+20),(.01,z+21)],m,10 if k else 72); tube(ring((0,0,z-.6),r+.6,r+.6),1.15,NE((CY,PK,AM,GR,VI)[(i+k)%5],3.2),8,True)
        for j in range(9-i): a=-math.pi+(j+.5)*math.pi/(9-i); q=r*.8; ball((q*math.cos(a),q*math.sin(a),z+6.4),1.9,NE((PK,AM,CY,GR)[(i+j)%4],3),seg=14)
    star3((0,-.5,106),9); tube(ring((0,0,106),12,12,.3),.7,NE(CY),8,True)
def pod(k=0):
    c=(CY,PK)[k]; lathe([(.01,52),(14,50.4),(27,44.6),(37,34),(42,20),(43,6),(43,0)][::-1],ST() if k==0 else mat('#a9682f',metal=.75,rough=.25,coat=.8),100); 
    for z,r in((6,43.4),(26,40.6)): tube(ring((0,0,z),r,r),1.3,NE(c),10,True)
    for i in range(9): a=-math.pi+(i+.5)*math.pi/9; ball((38.4*math.cos(a),38.4*math.sin(a),33),2.2,NE((PK,AM,GR,CY)[i%4],3),seg=16)
    slab([(-10,0),(10,0),(10,20)]+[(10*math.cos(a),20+10*math.sin(a)) for a in np.linspace(.2,math.pi-.2,12)]+[(-10,20)],-46,-34,DK(),1); pipe_=tube(smoothpath([(-11,-46,0),(-11,-46,20)]+[(11*math.cos(a),-46,20+11*math.sin(a)) for a in np.linspace(math.pi-.3,.3,7)]+[(11,-46,20),(11,-46,0)],70),1.2,NE(c),8); cube((0,-46.4,14),(1,1,22),NE(c),.2)
    for s in(-1,1): t=s*.72-math.pi/2; p=(41.5*math.cos(t),41.5*math.sin(t),17); ball(p,(6.6,6.6,6.6),NE('#ffc65a',1.5)); move(tube(ring((0,0,0),7,7),1.4,DK(),12,True),TR(p[0]*1.05,p[1]*1.05,17,rz=s*.72)@Matrix.Rotation(math.pi/2,4,'X'))
    tube([(18,6,46),(18,6,66)],4,DK(),20); tube(ring((18,6,66),4.6,4.6),1.2,NE(AM),8,True); tube([(-12,0,50),(-12,0,68)],.8,ST(),8); ball((-12,0,68),1.8,NE('#ff3b3b',4)); snowblob((-3,-6,51),(16,10,2.6),.7); g=union([ell((a,-44+rng.uniform(-3,3),-1.5),(rng.uniform(12,18),8,rng.uniform(3,4.5))) for a in(-38,-24,24,38)],3); sculpt(g,1,mat=snowmat())
def car(k=0):
    c=mat(('#ff3fa4','#2f8dff')[k],metal=.5,rough=.16,coat=1.,coatr=.03); sculpt(union([ell((0,0,0),(30,11,6)),ell((18,0,-1),(13,10,4.6)),ell((-20,0,1),(11,10,5.6))],5),.6,mat=c); sculpt(ell((-2,0,5),(14,8.6,7)),.5,mat=mat('#0f2536',rough=.05,coat=1.,emc='#5fd8ff',emit=.25)); tube(ring((0,0,-1.6),30,11.4),.9,NE(CY,3.2),8,True)
    for s in(-1,1): ball((29,s*5,0),(2,2.4,1.7),NE('#ffffff',4)); ball((-29.6,s*5,1.5),(1.8,3,1.8),NE('#ff3b3b',4)); lathe([(.01,3),(5,3),(6,0),(5,-2),(.01,-2)][::-1],DK(),30,(16*s,-6,-6)); ball((16*s,-6,-8.4),(4,4,1.2),NE(CY,3.6))
    o=slab([(-28,4),(-20,4),(-26,15),(-32,15)],-9,9,c,1); scene_rot(-.18)
def floor(w=640,d=540):
    pw,ph=80,60
    for i in range(-1,9):
        for j in range(10):
            v=np.random.default_rng((i%8)*31+j).uniform(-.12,.12); q='#%02x%02x%02x'%tuple(int(a*(1+v)) for a in(112,124,148)); K=np.random.default_rng((i%8)*17+j*5)
            m=mat(q,metal=.9,rough=.28+.1*K.random(),bump=[('noise',.1,.12,1.),('noise',2.4,.12,.12)]); cube((i*pw+pw/2+(40 if j%2 else 0),-j*ph-ph/2,-2),(pw-1.6,ph-1.6,4),m,.9)
            for a in(-1,1):
                for b in(-1,1): ball((i*pw+pw/2+(40 if j%2 else 0)+a*34,-j*ph-ph/2+b*24,.2),(1.5,1.5,.8),ST(),seg=12)
            if K.random()<.3: cube((i*pw+pw/2+(40 if j%2 else 0),-j*ph-ph/2,.3),(40,3,.8),NE((CY,PK)[K.integers(0,2)],2.2),.3)
            elif K.random()<.25:
                for z in range(6): cube((i*pw+pw/2+(40 if j%2 else 0)-15+z*6,-j*ph-ph/2,.2),(3,26,.8),DK(),.3)
    m=NE(CY,2.6); cube((320,-1.5,.6),(900,2,1.6),m,.3); cube((320,-8*ph,-6),(1000,9*ph*2.4,1),NE('#123a5c',.6),0)
