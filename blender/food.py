from props import *; from wear import *; from dino import dino,eye
def scene_rot(a):
    for o in list(bpy.data.objects): move(o,TR(rz=a))
def grp(fn,M): K=set(bpy.data.objects); fn(); move([o for o in bpy.data.objects if o not in K],M)
BUN=lambda:mat('#c9803a',rough=.42,coat=.35,coatr=.3,sss=.12,var=.18,varscale=.08,bump=('noise',.6,.2,.3))
CREAM=lambda c='#fdf3e4':mat(c,rough=.35,sss=.4,sssr=2.5,coat=.15)
CHO=lambda:mat('#4a2210',rough=.18,coat=.9,coatr=.06,bump=('noise',.35,.15,.5))
CHEESE=lambda:mat('#ffb81f',rough=.3,sss=.35,sssr=2,coat=.3)
SPR=('#ff4d7a','#ffd23a','#4fd07a','#4fb8ff','#ffffff','#b26bff')
def sprinkles(ob,n,keep=None,l=1.5,r=.42):
    p,nn=sample(ob,n); 
    if keep is not None: m=keep(p,nn); p,nn=p[m],nn[m]
    for a,b in zip(p,nn): t=np.cross(b,rng.normal(0,1,3)); t/=np.linalg.norm(t)+1e-6; tube([a+b*r*.5-t*l,a+b*r*.6,a+b*r*.5+t*l],r,mat(SPR[rng.integers(0,6)],rough=.25,coat=.6),6)
def blobring(z,r,amp,h,n,m,c=(0,0),k=2,res=.6):
    a=np.linspace(0,TAU,n,endpoint=False); f=union([ell((c[0]+math.cos(q)*(r+rng.uniform(-amp,amp)),c[1]+math.sin(q)*(r+rng.uniform(-amp,amp)),z+rng.uniform(-.4,.4)),(TAU*r/n*.75,TAU*r/n*.75,h*rng.uniform(.8,1.2))) for q in a]+[ell((c[0],c[1],z),(r,r,h*.7))],k); return sculpt(f,res,mat=m)
def face(x,y,z,s=1,mood='mad',look=(-.35,-.93,0)):
    for q in(-1,1):
        eye((x+q*5*s,y,z),3.6*s,look,iris=('#2a1206','#7a4a1a'))
        if mood!='happy': o=tube([(-4.2*s,0,0),(4.2*s,0,0)],1.05*s,mat('#2a1008',rough=.5),10); move(o,TR(x+q*5*s,y-3.4*s,z+4*s,ry=q*(.45 if mood=='sad' else -.45)))
    P=[(x+a*5*s,y-1.4*s,z-7*s+(-(a*a)*1.8*s if mood!='happy' else (a*a)*2*s)) for a in np.linspace(-1,1,14)]; tube(P,.9*s,mat('#2a1008',rough=.4),8)
def burger():
    lathe([(.01,1),(17,1),(20.5,3.4),(20.8,7),(19,9.4),(.01,9.6)][::1],BUN(),80); blobring(11.4,20,.9,2.8,17,mat('#4ea32c',rough=.35,coat=.4,sss=.2,bump=('noise',.8,.5,.6)),k=1.5)
    o=sculpt(union([cap((0,0,15),(0,0,17),1,1),ell((0,0,16),(21,21,4.6))],1),.7,mat=mat('#4d2412',rough=.6,coat=.35,bump=[('noise',.5,.9,1.6),('cells',.6,.4,.7)])); K=slab([(-17,-17),(17,-17),(17,17),(-17,17)],-.8,.8,CHEESE(),.6); 
    f=union([ell((0,0,20.6),(21,21,1.5))]+[cap((20*math.cos(a),20*math.sin(a),20.4),(21.6*math.cos(a),21.6*math.sin(a),20.4-rng.uniform(2,7)),2.6,1.2) for a in np.linspace(0,TAU,9)+.4],2); move(K,TR(0,0,20.8,rx=math.pi/2,ry=0)); sculpt(f,.55,mat=CHEESE())
    for a in(-1.1,-2.1,0): lathe([(.01,0),(7.8,0),(8,1),(7.8,2),(.01,2)],mat('#d8261a',rough=.15,coat=.9,sss=.2),40,(12.5*math.cos(a),12.5*math.sin(a),22.4))
    tp=[(21,25),(21.8,28),(20.4,34),(16,39.6),(9,43),(.01,44)]; o=lathe([(.01,24.6),(20,24.6)]+tp,BUN(),90)
    for i in range(70): a=rng.uniform(0,TAU); u=rng.uniform(.05,.8); r=20*math.sin(u*math.pi/2); z=26+18*math.cos(u*math.pi/2)*1.0; q=sculpt(ell((0,0,0),(1.25,.75,.5)),.25,mat=mat('#fff0c4',rough=.35)); move(q,TR(r*math.cos(a),r*math.sin(a),z-.2,rz=rng.uniform(0,3),ry=u*1.0*math.cos(a),rx=-u*math.sin(a)))
    face(0,-18.2,32,.95,'sad')
def pizza():
    pr=[(0,1),(22,45),(-22,45)]; slab(pr,-2.4,2.4,mat('#e0a04a',rough=.5,sss=.1,bump=('noise',.6,.4,.5)),1); f=union([cap((-20,0,46.5),(20,0,46.5),4.8,4.8)]+[ell((a,rng.uniform(-1,1),47+rng.uniform(-.6,1)),(5,5.4,5.4)) for a in range(-20,24,7)],3); sculpt(f,.6,mat=BUN())
    f=union([cap((0,-2.4,8),(0,-2.4,40),3,3)]+[cap((s*q*.5*.93,-2.4,q+3),(0,-2.4,q+3),1.9,1.9) for q in range(6,40,4) for s in(-1,1)]+[cap((x,-2.8,z),(x,-3.2,z-l),1.9,1.1) for x,z,l in((-11,24,8),(8,18,7),(2,8,8),(15,33,7),(-16,34,8))],2.4); sculpt(f,.5,mat=mat('#ffcc4a',rough=.25,coat=.5,sss=.3,bump=('noise',.5,.3,.6)))
    for x,z in((-12,38.5),(12,39.5),(0,41.5),(6.6,13),(-5,16)): move(lathe([(.01,.9),(3.8,.8),(4.1,0),(.01,0)][::-1],mat('#b81f14',rough=.25,coat=.6,bump=('noise',1.2,.5,.4)),32),TR(x,-4.2,z,rx=math.pi/2))
    for x,z in((-8,21),(14,30),(-16,41),(5,36)): sculpt(ell((x,-4.6,z),(1.7,.6,1)),.25,mat=mat('#2f8a2a',rough=.4))
    face(0,-3.6,30,.95)
    for s in(-1,1): tube(smoothpath([(s*4,0,5),(s*7,-1,3),(s*8,-2,1)],10),1.2,mat('#e0a04a'),8); ball((s*9,-3,1.4),(3.4,4,1.8),mat('#d8261a',rough=.2,coat=.8))
    scene_rot(-.22)
def ketchup():
    r=mat('#d3140f',rough=.14,coat=1.,coatr=.05,sss=.12); lathe([(.01,0),(11,0),(13,2),(13.4,14),(12.4,27),(12.8,36),(10,42),(6.4,45),(.01,45)],r,80); lathe([(6.8,44),(7,49),(5.4,50),(2.6,58),(1.5,61),(.01,61.4)],mat('#f4f2ee',rough=.25,coat=.5),50); lathe([(13.55,11),(13.7,12),(13.0,27),(12.7,28)],mat('#fff6e0',rough=.5),80)
    cu=bpy.data.curves.new('t','FONT'); cu.body='KETCHUP'; cu.size=5; cu.align_x='CENTER'; cu.align_y='CENTER'; cu.extrude=.5; cu.offset=.12; t=bpy.data.objects.new('t',cu); bpy.context.scene.collection.objects.link(t); t.matrix_world=TR(0,-13.8,15.4,rx=math.pi/2); cu.materials.append(mat('#d3140f'))
    face(0,-11.6,33.4,.72,'sad'); sculpt(union([ell((14,-8,0),(10,7,1.6)),ell((21,-9,0),(5,4,1.2)),cap((2,0,60),(6,-4,57),1.4,1.7)],2) if False else union([ell((13,-9,.2),(10,6,1.6)),ell((21,-10,0),(5,4,1.2))],2),.5,mat=r)
def shake():
    lathe([(.01,0),(9,0),(10,1.5),(6,4),(5.6,7),(9.6,10),(12.4,26),(14,43),(14.6,44),(13.6,45),(.01,44)],mat('#ff9ec4',rough=.07,coat=1.,coatr=.02,sss=.25,sssr=3),90)
    for i in range(9): a=i*TAU/9; tube(smoothpath([(9.8*math.cos(a),9.8*math.sin(a),10),(12.7*math.cos(a),12.7*math.sin(a),26),(14.3*math.cos(a),14.3*math.sin(a),43)],20),.6,mat('#ffc4dc',rough=.05,coat=1.),8)
    t=np.linspace(0,1,150); R=12*(1-t)**.8; P=np.stack([np.cos(t*TAU*3.4)*R,np.sin(t*TAU*3.4)*R,46+t*13],1); tube(P,4.4*(1-t*.62),CREAM(),20,bump=lambda L,A:.45*np.sin(A*7)); ball((0,0,61.5),3.4,mat('#d0101e',rough=.06,coat=1.)); tube(smoothpath([(0,0,64),(1,0,67),(3,0,69)],8),.4,mat('#5a7a2a'),6)
    tube([(6,3,44),(10,5,70)],1.6,mat(attr=True,rough=.2,coat=.6),16,col=lambda L,A:np.where((((L*.6+A)%3)<1.5)[...,None],arr('#e01838'),arr('#ffffff'))); o=sculpt(union([ell((0,0,49),(11.5,11.5,3))]),1,mat=CREAM()); sprinkles(o,50,lambda p,n:n[:,2]>.2); face(0,-10.6,29,.8,'happy')
def pine():
    f=ell((0,0,22),(14,14,21)); d=np.random.default_rng(1)
    N=26; 
    o=sculpt(f,.8,mat=mat('#c98a1a',rough=.5,bump=('noise',.8,.5,.6)))
    for i in range(11):
        z=5+i*3.5; r=14*math.sqrt(max(0,1-((z-22)/21)**2)); m=max(6,int(r*1.15)); 
        for j in range(m): a=(j+.5*(i%2))*TAU/m; p=np.array([math.cos(a)*r,math.sin(a)*r,z]); q=sculpt(ell((0,0,0),(1.5,2.9,2.4)),.5,mat=mat(('#e0a62a','#d1901c')[(i+j)%2],rough=.4,coat=.3)); move(q,TR(*p,rz=a)); t=sculpt(cap((1.2,0,0),(2.9,0,.9),.6,.12),.2,mat=mat('#6b4512')); move(t,TR(*p,rz=a))
    for i in range(34): a=rng.uniform(0,TAU); l=rng.uniform(12,25)*(1-.3*(i%3)/3); k=rng.uniform(.2,.9); P=smoothpath([(0,0,40),(math.cos(a)*k*5,math.sin(a)*k*5,40+l*.5),(math.cos(a)*k*13,math.sin(a)*k*13,40+l*(1-.25*k))],14); tube(P,np.linspace(2.2,.12,14),mat(('#2f8a34','#1f6e2c','#4fa83e')[i%3],rough=.35,coat=.4),6)
    move(lathe([(3.2,-.4),(4.6,-.4),(4.8,.4),(4.6,1),(3.2,1)],mat('#14141a',rough=.2,coat=1.),30),TR(-5,-14.6,27,rx=math.pi/2)); move(lathe([(3.2,-.4),(4.6,-.4),(4.8,.4),(4.6,1),(3.2,1)],mat('#14141a',rough=.2,coat=1.),30),TR(5,-14.6,27,rx=math.pi/2))
    for s in(-1,1): ball((s*5,-14.6,27),(3.7,1,3.7),mat('#0c0c12',rough=.04,coat=1.))
    tube([(-1,-15,27.6),(1,-15,27.6)],.6,mat('#14141a'),8); tube([(x*4,-15.4+abs(x)*.4,17+x*x*1.8) for x in np.linspace(-1,1,12)],.8,mat('#5a2a08'),8)
def toaster():
    m=mat('#ff6f61',rough=.12,coat=1.,coatr=.03,metal=.2); slab([(-21,2),(21,2),(21,28),(16,33),(-16,33),(-21,28)],-12,12,m,4,6); ch=mat('#d8dee6',metal=1.,rough=.12); cube((0,0,2),(44,26,3),ch,1); cube((0,0,33),(34,15,1.4),mat('#1a1a20'),.4)
    for y,z,rr in((-4,45,.12),(4,41,-.1)):
        def one(): pl=[(-12,-14),(12,-14),(12,6)]+[(6+7*math.cos(a),7+6*math.sin(a)) for a in np.linspace(0,math.pi*.6,8)]+[(-6+7*math.cos(a),7+6*math.sin(a)) for a in np.linspace(math.pi*.4,math.pi,8)]+[(-12,6)]; slab(pl,-2.2,2.2,mat('#8a4a1c',rough=.7,bump=('noise',.8,.4,.4)),1); slab([(a*.86,b*.86) for a,b in pl],-2.7,2.7,mat('#e2a95a',rough=.8,var=.25,varscale=.12,bump=('noise',1.4,.7,.5)),.5)
        grp(one,TR(0,y,z,ry=rr))
    slab([(-4,40),(4.6,41),(4,48),(-4.4,47)],-8.2,-6.4,mat('#ffe27a',rough=.12,coat=.8,sss=.4),.8); cube((23,0,20),(4,5,5),mat('#22222a'),1); cube((21.4,0,17),(.8,2,20),mat('#22222a'),.1); move(lathe([(.01,2),(3.4,2),(3.8,0),(.01,0)][::-1],ch,30),TR(14,-12.4,10,rx=math.pi/2)); face(-3,-10.6,19,.95); scene_rot(-.24)
def donut():
    def fd(p): r=np.hypot(p[...,0],p[...,2]); return np.hypot(r-12.4,p[...,1])-7.4+.25*np.sin(np.arctan2(p[...,2],p[...,0])*7)
    fd.bb=(np.array([-21,-8,-21.]),np.array([21,8,21.])); sculpt(fd,.6,mat=BUN())
    def ic(p): r=np.hypot(p[...,0],p[...,2]); a=np.arctan2(p[...,2],p[...,0]); return np.maximum(np.hypot(r-12.4,p[...,1])-8.1,p[...,1]+.6+1.5*np.sin(a*8)+.8*np.sin(a*13+1))
    ic.bb=fd.bb; o=sculpt(ic,.5,mat=mat('#ff6fae',rough=.12,coat=1.,coatr=.04,sss=.2)); sprinkles(o,130,lambda p,n:n[:,1]<-.2)
    def eyes():
        for s in(-1,1): eye((s*5,-8.4,13),3.3,(-.3,-.95,0),iris=('#2a1206','#7a4a1a'))
    eyes(); tube([(x*3.4,-8.6,-12.6+x*x*1.6) for x in np.linspace(-1,1,10)],.8,mat('#7a1040'),8)
def turkey(ph):
    m=mat('#b8601f',rough=.25,coat=.8,coatr=.12,sss=.15,var=.22,varscale=.09,bump=[('noise',.5,.35,.6),('noise',2.6,.3,.2)]); sculpt(union([ell((0,0,0),(15.5,11,10)),ell((-9,0,3),(9,9,8)),cap((13,0,-1),(17,0,-1),5,3)],4),.6,mat=m); w=mat('#fbf3e6',rough=.35)
    for s in(-1,1):
        sculpt(union([cap((8,s*8,-2),(19,s*7,3),5.4,2.4)],1),.5,mat=m); tube([(19,s*7,3),(25,s*6.6,5.6)],1.4,w,10); blobring(0,2.2,.2,1.2,6,w,k=.8,res=.35) if False else ball((25,s*6.6,5.6),(2.4,2.2,2.2),w); f=lambda p:ell((0,0,0),(6,10,2.2))(p); f.bb=(np.array([-7,-11,-3.]),np.array([7,11,3.])); o=sculpt(f,.5,mat=m); K=[o]+[tube(smoothpath([(-3+i*3,-7*1,0),(-3.4+i*3.4,-13,0),(-2+i*3.4,-18+abs(i-1),0)],8) if s<0 else smoothpath([(-3+i*3,7,0),(-3.4+i*3.4,13,0),(-2+i*3.4,18-abs(i-1),0)],8),np.linspace(1.7,.7,8),mat('#ffffff',rough=.8,sheen=.4),10) for i in range(3)]; move(K,TR(-3,s*8,5)@Matrix.Rotation(s*math.sin(ph)*.95+s*.1,4,'X')@TR(0,s*8,0))
    face(-17.4,-2.6,5.6,.7,'mad',(-.7,-.7,0)) if False else None
    for s in(-1,1): eye((-15.6,s*5,7.4),3.2,(-.72,s*.68,0),iris=('#2a1206','#7a4a1a'))
    sculpt(cap((-18,0,3.4),(-24,0,1.6),2.4,.3),.3,mat=mat('#f5a623',rough=.25,coat=.6)); sculpt(union([cap((-19,0,1.6),(-20.4,0,-3.6),1.4,1.8)]),.3,mat=mat('#d8182c',rough=.2,coat=.7)); f=[sculpt(ell((-4+i*4,-10.4,-4+abs(i-1)),(1.6,.6,1)),.3,mat=mat('#2f8a2a')) for i in range(3)]; scene_rot(.3)
def cookie():
    o=sculpt(ell((0,0,0),(12,2.8,12)),.5,mat=mat('#c98440',rough=.75,sss=.08,bump=[('noise',.45,.8,1.2),('noise',1.8,.5,.4)])); 
    for x,z in((-5,5),(4,6.4),(6.6,-1),(-1,-1.4),(-7,-3),(2,-7.4),(-3,9),(9,3.6)): sculpt(ell((x,-2.3,z),(2.1,1.4,1.9)),.35,mat=CHO())
def grub(k):
    """desserts that Santa throws, about 30 wide"""
    if k==0:
        lathe([(.01,0),(12,0),(15.6,9),(16.6,10.4),(15,11),(.01,10)],BUN(),64,col=None); blobring(11,15.4,.3,2.2,20,BUN(),k=1); o=sculpt(ell((0,0,11),(13.6,13.6,4)),.6,mat=mat('#c4122c',rough=.1,coat=1.,sss=.2,bump=('cells',.5,.8,1.4))); 
        for q in range(-2,3): 
            l=math.sqrt(14.6**2-(q*5)**2); tube(smoothpath([(q*5,-l,11.6),(q*5,0,15.6),(q*5,l,11.6)],16),1.35,BUN(),10); tube(smoothpath([(-l,q*5,11.8),(0,q*5,16.2),(l,q*5,11.8)],16),1.35,BUN(),10)
        t=np.linspace(0,1,60); tube(np.stack([np.cos(t*14)*5*(1-t),np.sin(t*14)*5*(1-t),17+t*8],1),3*(1-t*.7),CREAM(),14)
    if k==1:
        lathe([(.01,0),(9.6,0),(13.4,14),(.01,14)],mat('#7a3fd0',rough=.6),72); 
        for i in range(24): a=i*TAU/24; tube([(9.8*math.cos(a),9.8*math.sin(a),0),(13.6*math.cos(a),13.6*math.sin(a),14)],.8,mat('#9a5cf0',rough=.6),6)
        t=np.linspace(0,1,170); R=12.4*(1-t)**.75; o=tube(np.stack([np.cos(t*TAU*3.6)*R,np.sin(t*TAU*3.6)*R,15+t*13],1),4.6*(1-t*.6),mat('#6fe0c8',rough=.3,sss=.35,coat=.2),20,bump=lambda L,A:.5*np.sin(A*7)); sprinkles(o,90,lambda p,n:n[:,2]>-.1); ball((0,0,31),3.4,mat('#d0101e',rough=.06,coat=1.))
    if k==2:
        j=mat('#39d353',rough=.03,coat=1.,trans=.55,sss=.5,sssr=6,emc='#1fbf3f',emit=.12); lathe([(.01,2),(15,2),(14.6,6),(12.6,15),(11,22),(8.6,24.6),(.01,25)],j,10); lathe([(.01,0),(18,0),(19,1.4),(17,2.2),(.01,2)],mat('#ffffff',rough=.12,coat=.8),64); ball((0,0,26),(5,5,2.6),CREAM()); ball((0,0,29.4),2.8,mat('#d0101e',rough=.06,coat=1.))
    if k==3:
        def f(p):
            a=np.arctan2(p[...,1],p[...,0]); r=np.hypot(p[...,0],p[...,1]); d=np.maximum(np.maximum(r-16.5,np.abs(p[...,2]-11)-11),-(np.maximum(-np.cos(a+1.35)*r*1.0+9.0,0)*0+np.where(np.cos(a+1.1)>.86,-1,1)*np.minimum(np.abs(np.arccos(np.clip(np.cos(a+1.1),-1,1))-.535)*r,6)))
            for c,q in H: d=np.maximum(d,-(np.linalg.norm(p-c,axis=-1)-q))
            return d
        H=[(np.array(c,float),q) for c,q in(((-12,-12,15),4.4),((-3,-16,6),3.6),((-15,-5,6),3),((6,2,22),4.6),((-6,4,22),3.4),((3,-9,12),3.4),((9,-3,6),2.8))]; f.bb=(np.array([-17,-17,-.5]),np.array([17,17,22.5])); sculpt(f,.45,mat=CHEESE())
    scene_rot(-.2)
# ---------- hot dog reindeer ----------
PRZ=lambda:mat('#9a4d16',rough=.3,coat=.7,coatr=.15,bump=('noise',.8,.2,.3))
def salt(o,n): 
    p,b=sample(o,n)
    for a,q in zip(p,b): ball(a+q*.2,rng.uniform(.35,.6),mat('#ffffff',rough=.2),seg=6)
def hotdog(ph=0,out=False,flat=False,yaw=-.24):
    s=mat('#c8482a',rough=.16,coat=1.,coatr=.06,sss=.2,bump=('noise',.35,.1,.4)); K=set(bpy.data.objects)
    for q in(-1,1): sculpt(union(chain([(-24,q*6,2),(-8,q*7,-1),(8,q*7,-1),(19,q*6,2)],[6,8,8,6]),3),.6,mat=BUN())
    tube(smoothpath([(-31,0,6),(-26,0,7),(-8,0,6),(10,0,7),(20,0,13),(27,0,26),(31,0,34)],60),np.interp(np.linspace(0,1,60),[0,.06,.2,.8,1],[2.5,6,7,6.6,6.4]),s,30)
    P=[(x,math.sin(x*.62)*4.2,13.4-abs(x+4)*.03+ (0 if x<12 else (x-12)*.6)) for x in np.linspace(-25,15,70)]; tube(np.array(P),1.35,mat('#ffc814',rough=.2,coat=.8),12)
    sculpt(union([cap((31,0,35),(44,0,30),7.2,5.4)],1),.5,mat=s); ball((50,0,29.4),(3.4,3.4,3.2),mat('#1f2a14',rough=.08,coat=1.)); ball((52.6,-1,30),(.9,1,1),mat('#d0101e',rough=.1))
    for q in(-1,1):
        if out: 
            for k in(-1,1): tube([(35-2,q*7.4,39-2*k),(36,q*8,39),(35+3,q*7.4,39+2*k)],.7,mat('#20100a'),8)
        else: eye((35.6,q*5,39.4),3.4,(.6,q*.8,0),iris=('#2a1206','#7a4a1a'))
        o=sculpt(ell((0,0,0),(6,1.4,2.8)),.4,mat=mat('#5fae34',rough=.35,coat=.3)); move(o,TR(25,q*8.6,41,rz=-q*.6,ry=.4))
        # pretzel antlers
        t=np.linspace(0,1,80); X=np.sin(t*TAU*1.0)*9*np.sin(t*math.pi)**.3; L=[(-9,0),(-10.5,8),(-6,14),(0,10),(4,3),(8,-3)]; M=[(9,0),(10.5,8),(6,14),(0,10),(-4,3),(-8,-3)]
        def pz():
            for pts_ in(L,M): o=tube(smoothpath([(a,0,b) for a,b in pts_],40),1.55,PRZ(),14); salt(o,14)
            o=tube(smoothpath([(-9,0,0),(-7,0,-5),(0,0,-7),(7,0,-5),(9,0,0)],30),1.55,PRZ(),14); salt(o,10)
        grp(pz,TR(29,q*7,56,rz=.35*q,ry=-.25,rx=-q*.28,s=.95)); tube([(30,q*3,40),(29.6,q*6,50)],1.4,PRZ(),10)
    tube(ring((22,0,16),7.6,7.6,.62),1.3,mat('#2f9a3a',rough=.4),10,True); 
    for i in range(3): a=-math.pi/2+(i-1)*.6; ball((22+math.cos(a)*7.4*math.cos(.62),math.sin(a)*8.6,16-math.cos(a)*7*math.sin(.62)),1.8,mat('#d8261a',rough=.1,coat=1.),seg=16)
    tube(smoothpath([(-30,0,7),(-35,0,11),(-38,0,9)],12),np.linspace(1.8,.9,12),mat('#ffd76a',rough=.4),10)
    from cast import leg
    fr=mat('#f2b63c',rough=.55,sss=.2,bump=('noise',1.2,.4,.3)); hf=mat('#c4141c',rough=.15,coat=.9)
    for hx,hy,sx,fo in((13,-6.5,ph,1),(13,6.5,ph+.7,1),(-19,-6.5,ph+2,0),(-19,6.5,ph+2.7,0)):
        k,f,b=leg(hx,hy,-1,sx,fo)
        if flat: k=(hx+(2 if fo else -2),hy,17); f=(hx+(4 if fo else -4),hy,31)
        tube([(hx,hy,0),k],2.7,fr,4); tube([k,f],2.3,fr,4); ball(k,2.6,fr,seg=14); sculpt(ell(f,(3,3,2.8)),.4,mat=hf)
    scene_rot(yaw)
    if flat: move(list(bpy.data.objects),TR(-6,0,9))
# ---------- Spaghetti Santa ----------
def noodles(n,src,l,r=.75,seed=2,spread=1.):
    d=np.random.default_rng(seed); m=mat('#f6cf6a',rough=.22,coat=.6,sss=.35)
    for i in range(n):
        a,b,c=src(d); w=d.uniform(.6,1.6); ph=d.uniform(0,6); L=l*d.uniform(.75,1.15); P=[(a+math.sin(t*5*w+ph)*1.7*t**.5*spread+ (a*.12)*t,b-1.2*math.sin(t*2.6)+math.cos(t*4*w+ph)*.9*t-(1.2*t),c-L*t) for t in np.linspace(0,1,22)]; tube(P,r,m,8)
def link(a,b,r=3.4):
    s=mat('#b8442a',rough=.18,coat=.9,sss=.15); a=np.array(a,float);b=np.array(b,float); n=max(2,int(np.linalg.norm(b-a)/9)); m=(a+b)/2+np.array([0,-1,-2]); Q=smoothpath([a,m,b],n+1)
    for i in range(n): d=Q[i+1]-Q[i]; sculpt(cap(Q[i]+d*.22,Q[i+1]-d*.22,r,r),.5,mat=s)
def ssanta(hands=((-19,-4,12),(19,-4,12)),shock=False,legs=True,hat_=True):
    tm=mat('#d3201a',rough=.12,coat=1.,coatr=.05,sss=.2,bump=('noise',.12,.12,1.4)); f=lambda p:ell((0,0,19),(15.5,13.5,14))(p)+.5*np.cos(np.arctan2(p[...,1],p[...,0])*6)*np.exp(-((p[...,2]-19)/12)**2); f.bb=(np.array([-17,-15,3.]),np.array([17,15,35.])); sculpt(f,.6,mat=tm)
    tube(ring((0,0,17),16.2,14.4),1.9,mat('#1c0f16',rough=.15,coat=1.),14,True,bump=lambda L,A:.3*np.sin(L*1.6+A)); cube((0,-15.4,17),(9,2.4,8),CHEESE(),.8); cube((0,-16.8,17),(4,1,3.4),mat('#1c0f16',rough=.2),.4)
    for i in range(9): a=i*TAU/9; sculpt(cap((3*math.cos(a),2.6*math.sin(a),32.4),(10*math.cos(a),8.6*math.sin(a),31),1.6,.4),.35,mat=mat('#3f8f2f',rough=.4))
    blobring(6.6,12,.6,2.6,18,CREAM(),k=1.6)
    for s,h in zip((-1,1),hands): 
        h=np.array(h,float); link((s*14,-1,26),h); d=h-np.array([s*14,-1,26]); d/=np.linalg.norm(d); blobring(0,3.4,.2,1.4,9,CREAM(),k=1,res=.45); o=bpy.data.objects[sorted([q.name for q in bpy.data.objects if q.name.startswith('s')])[0]] if False else None; g=mat('#3f9a3a',rough=.75,bump=('noise',1.5,1,.8)); tube([h,h+d*4],2,mat('#8fc46a'),10); sculpt(union([ell(h+d*6+rng.normal(0,2.4,3),2.7) for _ in range(9)],1),.4,mat=g)
    for o in list(bpy.data.objects):
        pass
    if legs:
        for s in(-1,1): tube([(s*6,0,8),(s*7,0,3)],[4,3.4] if False else np.array([4.2,3.6]),mat('#f08a1c',rough=.4,coat=.3),16); sculpt(union([cap((s*7,2,2.6),(s*8.4,-8,2.4),3.6,4)],1),.45,mat=mat('#3a1450',rough=.08,coat=1.))
    hz=42; mb=mat('#6b3318',rough=.45,coat=.5,coatr=.25,bump=[('noise',.45,1,2),('cells',.5,.5,1),('noise',2,.5,.4)]); fm=lambda p:np.linalg.norm(p-np.array([0,0,hz]),axis=-1)-10.8+.5*np.sin(p[...,0]*.8+p[...,2]*.6)*np.sin(p[...,1]*.7); fm.bb=(np.array([-12.,-12,hz-12]),np.array([12.,12,hz+12])); sculpt(fm,.45,mat=mb)
    sauce=mat('#c81a10',rough=.08,coat=1.,sss=.2,bump=('noise',.5,.4,.6)); sculpt(union([ell((0,1,hz+7),(9.4,9.4,4))]+[cap((9.2*math.cos(a),1+9.2*math.sin(a),hz+5.6),(10.6*math.cos(a),1+10.4*math.sin(a),hz+5-rng.uniform(1,6)),2.2,1.3) for a in np.linspace(0,TAU,10)],2),.5,mat=sauce)
    for s in(-1,1): eye((s*4.1,-9.2,hz+2.2),3.5 if not shock else 4.6,(0 if not shock else -.45,-1,0),iris=('#143a63','#4a97d6')); n=[(s*1.2,-11.6,hz+(6.4 if not shock else 9)),(s*4.4,-12.4,hz+(7.4 if not shock else 10.6)),(s*8.4,-9.6,hz+(6.6 if not shock else 9.4))]; [tube(smoothpath([(a,b,c+k*.9) for a,b,c in n],10),.7,mat('#f6cf6a',rough=.25,coat=.5),8) for k in range(3)]
    ball((0,-12.6,hz-1.4),3,mat('#e01a1a',rough=.05,coat=1.)); ball((0,-13.6 if shock else -11.6,hz-6.8),(2.6,1.6,1.6) if not shock else (4,2,4.6),mat('#3a0a0a',rough=.3))
    noodles(60,lambda d:(lambda a:(math.sin(a)*8.6,-math.cos(a)*9.6-1.2+d.uniform(-.8,.8),hz-(8.2 if abs(a)<.45 else 5.6)+d.uniform(-1,1)))(d.uniform(-1.35,1.35)),17,.72); 
    for s in(-1,1):
        for k in range(5): tube(smoothpath([(s*.6,-12.8,hz-3.8-k*.3),(s*(5),-13+k*.3,hz-4.6-k*.7),(s*(9.4+k*.4),-9.4,hz-2.6-k*.9)],14),.72,mat('#f6cf6a',rough=.22,coat=.6),8)
    for a,b,c in((-4,-15,hz-14),(5,-14.6,hz-18)): sculpt(ell((a,b,c),2.6),.4,mat=mb)
    if hat_: grp(conehat,TR(0,0,hz+8.4))
def conehat():
    n=120; t=np.linspace(0,1,60); wf=mat('#d99a4a',rough=.55,bump=('noise',1,.2,.2)); tube([(0,0,z) for z in np.linspace(1,25,60)],10.6*(1-t)+.5,wf,48,bump=lambda L,A:-.55*((np.abs(((A*16/TAU+L*.32)%1)-.5)>.36)|(np.abs(((A*16/TAU-L*.32)%1)-.5)>.36)))
    blobring(1,10.6,.5,3.1,15,CREAM(),k=1.6); o=sculpt(ell((0,0,2.6),(9,9,2)),.8,mat=CREAM()); ball((0,0,27.6),3.8,mat('#d0101e',rough=.05,coat=1.)); sprinkles(o,1)
def boat(p=None,threw=False,empty=False,yaw=-.2):
    """a flying gravy boat, same poses as the sleigh"""
    ch=mat('#f6f1ea',rough=.1,coat=1.,coatr=.03,sss=.1); 
    def f(p_):
        x=p_[...,0]+3; z=p_[...,2]; w=np.clip((x+38)/80,0,1); top=6+np.clip((x-18)/16,0,1)**2*9+np.clip((-22-x)/12,0,1)**2*3; r=np.sqrt((x/36)**2+(p_[...,1]/(15-6*np.clip((x-10)/30,0,1)))**2); h=(z+13)/(top+13); q=np.clip(h,0,1.05); prof=np.sqrt(np.clip(q,0,1))*.52+.48*q**.3; o=(r-prof)*13; i=(r-prof+.085)*13; d=np.maximum(np.maximum(o,z-top),-13-z); return np.maximum(d,-np.maximum(i,-(z+9)))
    f.bb=(np.array([-41,-17,-14.]),np.array([36,17,18.])); sculpt(f,.6,mat=ch); tube(smoothpath([(-36,0,7),(-47,0,13),(-50,0,2),(-42,0,-6),(-32,0,-6)],50),2.3,ch,18); lathe([(.01,-20),(15,-20),(16,-18.6),(8,-15.4),(7,-12),(.01,-12)],ch,64,(-3,0,0)); tube(ring((-3,0,-18.8),15.9,15.9),.6,GOLD(),8,True)
    gv=mat('#8a4a1a',rough=.06,coat=1.,sss=.15,bump=('noise',.18,.25,1.5)); sculpt(ell((-4,0,3.4),(29,12.6,2.4)),.8,mat=gv); sculpt(union([cap((-16,-13.6,6),(-16.4,-14.6,-5),1.8,2.2),cap((3,-14,6),(3.2,-14.8,0),1.5,1.9),cap((-9,-14,6),(-9,-14.8,2.6),1.4,1.5),cap((-20,-12.4,6.4),(8,-13.6,6.4),1.3,1.3)],1.4),.45,mat=gv)
    for s in(-1,1):
        for q in range(4): move(lathe([(.01,.5),(1.9,.4),(2.1,0),(.01,0)][::-1],mat(('#2f6fd0','#d84a7a')[q%2],rough=.2,coat=.8),16),TR(9+q*4.6 if False else 12+q*4,s*(-13.6+q*1.3)*-1*(1 if s<0 else 1) if False else (-13.9+q*1.55),-1-q*.2,rx=math.pi/2)) if s<0 else None
    grp(lambda:grub(1),TR(-26,2,3,s=.62)); grp(lambda:grub(3),TR(-15,5,3,s=.62)); grp(lambda:grub(2),TR(-20,-5,3,s=.5)); 
    if not empty:
        B=set(bpy.data.objects)
        if p is None: M=TR(7,0,-4,rz=.95); tg=[(27,-7,12),(27,5,11.6)]
        else:
            M=TR(6-10*p if not threw else -3,0,-4,rz=-.95); gx,gy=(-14-44*p,-32-16*math.sin(p*math.pi)+4*p) if not threw else (-58,-28); h=(gx+19,-7,-gy-(6 if not threw else -8)); tg=[(h[0]+3,7,h[2]),h]
        iv=M.inverted(); hs=sorted([iv@Vector(t) for t in tg],key=lambda v:v.x); ssanta([tuple(v) for v in hs],legs=False); move([o for o in bpy.data.objects if o not in B],M)
    scene_rot(yaw)
def egg(flat=False):
    d=np.random.default_rng(4); wh=mat('#fdfaf2',rough=.16,coat=.7,sss=.35,sssr=3); y=mat('#ffb300',rough=.05,coat=1.,sss=.4)
    if flat:
        sculpt(union([ell((52+a*13,b*5,1.4+d.uniform(-.5,.8)),(d.uniform(12,17),12,d.uniform(2.6,4))) for a in range(-2,3) for b in(-1,1)],5),.7,mat=wh); ball((50,-3,5),(10,9,7),y); return
    n=150; m=44; V=[]
    for i in range(m+1):
        p=i/m*1.5
        for j in range(n): t=j/n*TAU; w=1+(.09*math.sin(t*5+1)+.07*math.sin(t*3))*(i/m)**2; r=45*math.sin(p)*w; V.append((r*math.cos(t),r*math.sin(t)*.82,40*math.cos(p)+44-3*(i/m)**4+2.6*(i/m)**3*math.sin(t*9)))
    F=[(i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n) for i in range(m) for j in range(n)]; o=mesh(V,F,wh); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=1.6; tube(np.array(V[m*n:(m+1)*n]),1.7,mat('#c98a3c',rough=.5),10,True); ball((-4,-6,76),(17,15,13),y)
    nd=mat('#f6cf6a',rough=.25,coat=.5)
    for j in range(10): t=j/10*TAU; e=np.array([42*math.cos(t),34*math.sin(t),42.]); s=math.copysign(1,e[0]); tube(smoothpath([(14*s,0,2),e*.5+np.array([9*s,0,-2]),e],16),.65,nd,8)
# ---------- the land of food ----------
def bhouse(k=0):
    grp(burger,TR(0,0,0,s=2.05)) if False else None
    sc=2.0
    if k==0:
        lathe([(.01,1),(40,1),(42.6,6),(42.6,34),(40,38),(.01,38)],BUN(),100); blobring(40,43,2,5,22,mat('#4ea32c',rough=.35,coat=.4,sss=.2,bump=('noise',.5,.5,1)),k=3,res=1); sculpt(ell((0,0,47),(43,43,8)),1.2,mat=mat('#4d2412',rough=.6,coat=.35,bump=[('noise',.25,.9,3),('cells',.3,.4,1.4)])); sculpt(union([ell((0,0,55),(43,43,2.6))]+[cap((41*math.cos(a),41*math.sin(a),55),(44*math.cos(a),44*math.sin(a),55-rng.uniform(4,14)),5,2.4) for a in np.linspace(0,TAU,13)+.3],4),1,mat=CHEESE()); lathe([(.01,57),(41,57),(43,61),(41,72),(33,84),(18,92),(.01,94)],BUN(),100)
        for i in range(90): a=rng.uniform(-math.pi,0); u=rng.uniform(.05,.8); r=41*math.sin(u*math.pi/2); q=sculpt(ell((0,0,0),(2.5,1.5,1)),.5,mat=mat('#fff0c4',rough=.35)); move(q,TR(r*math.cos(a),r*math.sin(a),59+35*math.cos(u*math.pi/2),rz=rng.uniform(0,3),rx=-u*math.sin(a)*1.0,ry=u*math.cos(a)))
        tr='#d3140f'
    else:
        lathe([(.01,0),(32,0),(41,44),(.01,44)],mat('#ff5fa0',rough=.6),100)
        for i in range(36): a=i*TAU/36; tube([(32.4*math.cos(a),32.4*math.sin(a),0),(41.4*math.cos(a),41.4*math.sin(a),44)],1.9,mat('#ff8fc0',rough=.6),8)
        t=np.linspace(0,1,220); R=39*(1-t)**.75; o=tube(np.stack([np.cos(t*TAU*3.6)*R,np.sin(t*TAU*3.6)*R,48+t*42],1),14*(1-t*.6),CREAM('#fff3f8'),28,bump=lambda L,A:1.4*np.sin(A*7)); sprinkles(o,170,lambda p,n:(n[:,2]>-.1)&(p[:,1]<10),4,1.1); ball((0,0,100),10,mat('#d0101e',rough=.06,coat=1.)); tube(smoothpath([(0,0,108),(3,0,116),(9,0,120)],12),1.1,mat('#5a7a2a'),8); tr='#7a3fd0'
    y=-42.6 if k==0 else -36.4
    slab([(-9,0),(9,0),(9,19)]+[(9*math.cos(a),19+9*math.sin(a)) for a in np.linspace(.2,math.pi-.2,10)]+[(-9,19)],y-1.5,y+6,CHO(),1); ball((5.6,y-3,14),1.6,GOLD()); tube(smoothpath([(-10.6,y,0),(-10.6,y,19)]+[(10.6*math.cos(a),y,19+10.6*math.sin(a)) for a in np.linspace(math.pi-.3,.3,7)]+[(10.6,y,19),(10.6,y,0)],60),1.8,CREAM(),12)
    for s in(-1,1): t=s*.62-math.pi/2; R_=43 if k==0 else 37; grp(lambda:(ball((0,0,0),(6.6,2,6.6),mat('#ffc24a',rough=.1,coat=1.,emc='#ffa52a',emit=1.)),move(tube(ring((0,0,0),7,7),1.7,CREAM(),12,True),TR(0,-1,0,rx=math.pi/2)),cube((0,-1.8,0),(12,1,1.3),CREAM(),.3),cube((0,-1.8,0),(1.3,1,12),CREAM(),.3)),TR(R_*math.cos(t),R_*math.sin(t),20,rz=s*.62))
def broc(k=0):
    m=mat(('#3f9a3a','#6fbf4a')[k],rough=.75,sss=.1,bump=[('noise',.9,1,1.2),('cells',1.2,.8,.8)]); st=mat('#a8d07a',rough=.45,sss=.25,bump=('noise',.4,.2,.4)); f=[cap((0,0,-1),(0,0,44),11,9)]
    T=[(0,0,84,24),(-22,-4,70,18),(22,-3,72,18),(-13,-12,88,17),(13,-11,90,17),(0,-14,70,17),(-30,2,58,12),(31,2,60,12)]; f+=[cap((0,0,38),(a*.75,b,c-r*.4),7,5) for a,b,c,r in T]; sculpt(union(f,5),1.2,mat=st); d=np.random.default_rng(k)
    B=[]
    for a,b,c,r in T:
        for i in range(int(r*2.4)): u=d.normal(0,1,3); u/=np.linalg.norm(u); u[2]=abs(u[2])*1.0-.25; u[1]=-abs(u[1]) if d.random()<.75 else u[1]; B.append(ell(np.array([a,b,c])+u*r*.78,r*d.uniform(.2,.33)))
    sculpt(union(B+[ell((a,b,c),r*.8) for a,b,c,r in T],1.2),1.0,mat=m)
def sundae(k=0):
    """ice cream mountains"""
    C=(('#ffb6cf','#fff1dc','#a7ead2'),('#c9a27a','#ffd6ea','#fff1dc'))[k]; d=np.random.default_rng(k+3); 
    for (x,z,r),c in zip(((-46,34,48),(48,30,44),(0,66,54)),C): f=union([ell((x,0,z),(r,r*.7,r))]+[ell((x+math.cos(a)*r*.93,math.sin(a)*r*.6,z-r*.55+d.uniform(-3,3)),(r*.25,r*.25,r*.17)) for a in np.linspace(0,TAU,14)],6); sculpt(f,2.2,mat=mat(c,rough=.55,sss=.3,sssr=6,bump=[('noise',.12,.9,5),('noise',.6,.5,1)]))
    s=CHO() if k==0 else mat('#d0142e',rough=.1,coat=1.,sss=.2); sculpt(union([ell((0,0,92),(44,33,25))]+[cap((40*math.cos(a),30*math.sin(a),88),(50*math.cos(a),37*math.sin(a),84-d.uniform(12,36)),9,5) for a in np.linspace(0,TAU,12)],7),1.8,mat=s); ball((0,0,126),13,mat('#d0101e',rough=.06,coat=1.)); tube(smoothpath([(0,0,137),(4,0,150),(14,0,156)],12),1.4,mat('#5a7a2a'),8)
    tube([(30,10,90),(52,14,150)],6,mat(attr=True,rough=.5),20,col=lambda L,A:np.where((((L*.16+A)%3)<1.5)[...,None],arr('#7a4218'),arr('#d9a35a')))
def candy():
    c=[arr(q) for q in('#ff3f7f','#ffffff','#ffb52e','#ffffff','#3fc0ff','#ffffff')]
    def col(d): a=np.arctan2(d[:,2],d[:,0]); q=np.hypot(d[:,0],d[:,2]); return np.array(c)[(((a/TAU+q*1.1)%1)*6).astype(int)%6]
    ball((0,0,74),(25,6,25),mat(attr=True,rough=.06,coat=1.,sss=.1),col,seg=200); tube([(0,0,-2),(0,0,52)],2.6,mat('#fffaf2',rough=.3,coat=.4),16); bow(TR(0,-4,48,s=1.1),'#ff3f7f')
def cheesemoon():
    d=np.random.default_rng(2); H=[]
    while len(H)<30: u=d.normal(0,1,3); u/=np.linalg.norm(u); u[1]=-abs(u[1]); H.append((u*31.5,d.uniform(2,8)))
    def f(p):
        q=np.linalg.norm(p,axis=-1)-32
        for c,r in H: q=np.maximum(q,-(np.linalg.norm(p-c,axis=-1)-r))
        return q
    f.bb=(np.array([-32.,-32,-32]),np.array([32.,32,32])); sculpt(f,.7,mat=mat('#ffd24a',rough=.4,sss=.3,coat=.2,emc='#ffb020',emit=.1))
def cakefloor(w=640):
    """side of an endless layer cake; frosting drips over the top"""
    def cy(x,seed,a): return sum(a/(k**.7)*math.sin(x/w*TAU*k+seed*k*1.7) for k in(2,3,5,8))
    z=6; layers=[(-44,'#e9b565'),(-14,'#ff9ec4'),(-46,'#6b3a1c'),(-13,'#fff1dc'),(-46,'#f0c070'),(-14,'#d0142e'),(-46,'#6b3a1c'),(-13,'#ff9ec4'),(-48,'#e9b565'),(-14,'#fff1dc'),(-60,'#6b3a1c')]
    for i,(h,c) in enumerate(layers):
        spg=i%2==0; m=mat(c,rough=.9 if spg else .3,sss=.12 if spg else .35,sssr=2,coat=0 if spg else .3,var=.12 if spg else .02,varscale=.06,bump=[('noise',.35,1,1.8),('cells',.45,.9,1.5)] if spg else ('noise',.15,.3,1.5)); y=0 if spg else -3
        X=np.linspace(-w,2*w,900); N=len(X); prof=[(y+40,z)]+[(y-(0 if spg else 3)*math.sin(q*math.pi),z+h*q) for q in np.linspace(0,1,2 if spg else 9)]+[(y+40,z+h)]
        V=[(x,yy+cy(x,i,.8),zz+cy(x,i+3,1.1)*(1 if k not in(0,) else 1)) for x in X for k,(yy,zz) in enumerate(prof)]; k=len(prof); mesh(V,[(a*k+b,a*k+b+1,(a+1)*k+b+1,(a+1)*k+b) for a in range(N-1) for b in range(k-1)],m); z+=h
    d=np.random.default_rng(5); n=26; L=[(d.uniform(8,34),d.uniform(6.5,10)) for _ in range(n)]; fr=mat('#ff7ab5',rough=.14,coat=1.,coatr=.06,sss=.25,bump=('noise',.08,.12,2))
    for s in range(-1,2):
        for part in range(4):
            I=range(part*7-1,min(n+1,part*7+8)); F=[cap((s*w+(i+.5)*w/n,-3,2),(s*w+(i+.5)*w/n,-5.5,2-L[i%n][0]),9.5,L[i%n][1]) for i in I]; f=union(F,7); 
            if s*w+I[-1]*w/n<-40 or s*w+I[0]*w/n>w+40: continue
            sculpt(f,1.5,mat=fr)
    q=cube((w/2,18,3),(3*w,44,11),fr,4)
    for i in range(300):
        x=d.uniform(0,w); y=d.uniform(-9,30); 
        if d.random()<.45: j=int(x/w*n); x=(j+.5)*w/n+d.uniform(-4,4); zz=2-d.uniform(0,L[j][0]); y=-5.5-L[j][1]*.97+abs(x-(j+.5)*w/n)*.16-.4
        else: zz=8.8
        t=d.normal(0,1,3); t[1]*=.25; t/=np.linalg.norm(t)
        if zz>8: t[2]*=.15
        for o in(-w,0,w):
            if -20<x+o<w+20: p=np.array([x+o,y,zz]); tube([p-t*3,p,p+t*3],.95,mat(SPR[i%6],rough=.25,coat=.6),6)
def bcake():
    """mom's birthday cake, 74 wide, candles on top"""
    z=0
    for r,h,c,dr in((36,24,'#fff3f8','#ff7ab5'),(26,21,'#ffe28a','#4fb8ff'),(16.5,18,'#c9f2dd','#b26bff')):
        lathe([(.01,z),(r,z),(r+.6,z+1.4),(r+.4,z+h-2),(r-1.4,z+h),(.01,z+h)],CREAM(c),110); a=np.linspace(0,TAU,int(r*.62),endpoint=False); sculpt(union([ell((0,0,z+h),(r,r,2.2))]+[cap(((r-.6)*math.cos(q),(r-.6)*math.sin(q),z+h-.4),((r+1)*math.cos(q),(r+1)*math.sin(q),z+h-rng.uniform(4,12)),3,2) for q in a],2.4),.7,mat=mat(dr,rough=.12,coat=1.,sss=.2)); blobring(z+1.6,r+1.4,.1,2.4,int(r*1.1),CREAM(),k=1,res=.7)
        for q in np.linspace(0,TAU,int(r*.5),endpoint=False): ball(((r+1.2)*math.cos(q+.1),(r+1.2)*math.sin(q+.1),z+h*.36),1.7,mat(SPR[int(q*9)%6],rough=.1,coat=1.),seg=14)
        z+=h
    for i in range(13): 
        a=i*TAU/12; r=12 if i<12 else 0; h=14 if i<12 else 19; r=r; p=(r*math.cos(a),r*math.sin(a),z); cd=(SPR[i%4],'#ffffff'); tube([p,(p[0],p[1],z+h)],1.35,mat(attr=True,rough=.25,coat=.5),12,col=lambda L,A,cd=cd:np.where((((L*.7+A)%3.1416)<1.57)[...,None],arr(cd[0]),arr(cd[1]))); sculpt(cap((p[0],p[1],z+h+2.6),(p[0],p[1],z+h+6),1.5,.2),.25,mat=mat('#ffd23a',emc='#ff9a1a',emit=4))
    lathe([(.01,-2),(41,-2),(44,0),(42,.8),(.01,.6)],mat('#dfe6ee',metal=1.,rough=.12),90)
def candle(): 
    tube([(0,0,0),(0,0,14)],1.5,mat(attr=True,rough=.25,coat=.5),14,col=lambda L,A:np.where((((L*.7+A)%3.1416)<1.57)[...,None],arr('#4fb8ff'),arr('#ffffff'))); sculpt(cap((0,0,16.6),(0,0,20.6),1.8,.2),.25,mat=mat('#ffd23a',emc='#ff9a1a',emit=4))
