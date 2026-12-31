from cast import *
def snowmat(): return mat('#dbe5f3',rough=.65,sss=.22,sssr=1.5,spec=.3,bump=[('noise',.28,.6,1.6),('noise',1.6,.6,.5),('noise',5,.5,.25)])
def cane(h=54,cl=True):
    """hook opens to +x, foot at the origin"""
    P=smoothpath([(0,0,1),(0,0,(h-14)*.5),(0,0,h-14)],70).tolist()+[(10-10*math.cos(a),0,h-14+10*math.sin(a)) for a in np.linspace(0.05,math.pi,60)]+[(20,0,h-14-i) for i in(.8,2,3.2,4.4,5.6,6.4)]
    P=np.array(P); a,b,c=arr('#fffaf6'),arr('#c50f26'),arr('#1c8a4c')
    def col(L,A):
        u=((L*.95+A/TAU*15)%15)/15; k=(u<.4); t=(u>.62)&(u<.68)|(u>.76)&(u<.82); return np.where(k[...,None],b,np.where(t[...,None],b*1.0,a))
    tube(P,5.4,mat(attr=True,rough=.12,coat=1.,coatr=.04,sss=.12,spec=.6),40,col=col); K=set(bpy.data.objects); bow(TR(0,-5.6,h*.42,s=.62),'#12804e'); 
    if cl: snowblob((0,-1,.6),(9.5,7,3.4),.5)
def bauble(c,r,h,seg=32):
    ball(c,r,mat(h,rough=.07,metal=.55,coat=1.,coatr=.02),seg=seg); lathe([(.01,r*1.28),(r*.3,r*1.26),(r*.32,r*.9),(.01,r*.88)],GOLD(),16,c)
def star3(c,r):
    V=[(0,-r*.32,0),(0,r*.32,0)]+[(math.sin(a*math.pi/5)*r*(1 if a%2==0 else .42),0,math.cos(a*math.pi/5)*r*(1 if a%2==0 else .42)) for a in range(10)]
    F=[(0,2+(i+1)%10,2+i) for i in range(10)]+[(1,2+i,2+(i+1)%10) for i in range(10)]; F=[f[::-1] for f in F]
    move(mesh(V,F,mat('#ffc83a',metal=.9,rough=.16,emc='#ffae1e',emit=.75),smooth=False),Matrix.Translation(c))
def fir(h=100,lit=True,c=('#1d6e40','#0d4425','#2f8f55'),snow=.6,seed=1,n=1.):
    """layers of drooping branches, each one a stick with real needles"""
    k=h/100; bark=mat('#4a2f1f',rough=.9,bump=('noise',.8,.8,1)); tube([(0,0,-1),(0,0,h*.5),(0,0,h*.97)],np.array([4*k,2.4*k,.5*k]),bark,12)
    root=[];dirs=[];cols=[];lens=[];tips=[]; cs=np.array([arr(q) for q in c]); Z=np.linspace(.09,.955,30)
    for zi,z in enumerate(Z):
        t=(z-.09)/.865; rad=(37*(1-t)**.92+1.6)*k*(1+.13*math.cos(zi*TAU/5)); m=max(5,int(20*(1-t)+5)); a0=rng.uniform(0,TAU)
        for j in range(m):
            a=a0+j*TAU/m+rng.normal(0,.09); R=rad*rng.uniform(.84,1.08); q=int((26+R/k*3.0)*n*2.0); u=rng.random(q)**.75; d=np.array([math.cos(a),math.sin(a),0]); side=np.array([-d[1],d[0],0])
            droop=.32+.12*(1-t); P=d*(R*u)[:,None]+np.array([0,0,1])*(z*h+R*.12-R*droop*u**1.35+R*.13*u**4)[:,None]
            sp=rng.choice([-1,1],q)[:,None]*side*(1.0*np.sin(u*math.pi*.9+.25)*R*.16)[:,None]*rng.random(q)[:,None]; P=P+sp
            root.append(P); D=d*.75+side*rng.normal(0,.75,(q,1))+np.array([0,0,1])*rng.normal(.05,.42,(q,1)); dirs.append(D); g=.5+.75*u; cols.append(cs[rng.integers(0,len(c),q)]*g[:,None]); lens.append(np.full(q,3.5*k)); tips.append((P[np.argsort(u)[int(q*.78)]],R,t,a))
    strands(np.vstack(root),np.vstack(dirs),np.concatenate(lens)*1.0,.2*k,hairm(.45,.4,0),(0,0,-.1),3,np.vstack(cols),.12)
    if snow:
        S=[]
        for p,R,t,a in tips:
            if rng.random()<snow*(1.0 if math.sin(a)<.35 else .3): s=rng.uniform(.75,1.3)*k*(1.5+2.2*(1-t)); S.append((p*np.array([.95,.95,1])+np.array([0,0,.35*k]),s*.86,a))
        sm=snowmat()
        for i in range(0,len(S),1):
            p,s,a=S[i]; d=np.array([math.cos(a),math.sin(a),-.25]); f=union([ell(p,(s*1.2,s*1.2,s*.42)),ell(p-d*s*1.4,(s*1.1,s*1.1,s*.36)),ell(p+d*s*1.1+np.array([0,0,-.1*s]),(s*.7,s*.7,s*.3)),ell(p+np.array([-d[1],d[0],0])*s*rng.choice([-1,1]),(s*.8,s*.8,s*.33))],s*.5); sculpt(f,max(.5*k,.3),mat=sm)
        sculpt(cap((0,0,h*.93),(0,0,h*.985),2.2*k,.6*k),.4*k,mat=sm)
    def onc(a,z): t=(z-.09)/.865; return (37*(1-t)**.92+1.6)*k*.99
    if lit:
        gold=GOLD()
        for zz,ph in((.72,0.3),(.52,0),(.32,.5),(.15,.2)):
            P=[]; 
            for a in np.linspace(math.pi*.96,TAU*1.02,80): z=zz-.028*abs(math.sin(a*4+ph)); P.append((math.cos(a)*onc(a,z),math.sin(a)*onc(a,z),(z-.085)*h))
            P=np.array(P); L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))])
            for u in np.arange(0,L[-1],1.75*k): ball([np.interp(u,L,P[:,i]) for i in range(3)],.8*k,gold,seg=12)
        for (a,z),q in zip(BAUB,range(99)): r=onc(a,z)+.6*k; bauble((math.cos(a)*r,math.sin(a)*r,(z-.11)*h),3.0*k,['#d0142e','#f0aa1c','#1f9a54','#2a7fd0'][q%4])
        star3((0,-.5*k,h*1.035),8.2*k)
BAUB=[(4.15,.17),(4.75,.13),(5.4,.18),(4.4,.36),(5.1,.34),(3.75,.33),(4.75,.55),(5.55,.5),(4.2,.62),(4.9,.76)]
def snowman():
    sm=snowmat()
    for z,r in((12.5,(17.5,15.5,14.5)),(34.5,(13,12,12)),(52.5,(9.7,9.2,9.4))): o=ball((0,0,z),r,sm,seg=90); me=o.data; v=pts(o); v+=np.random.default_rng(1).normal(0,.08,v.shape); me.vertices.foreach_set('co',v.ravel())
    tw=mat('#5a3a26',rough=.85,bump=('noise',1.2,.8,.6))
    for s in(-1,1):
        q=lambda P,a,b:tube(smoothpath(P,24),np.linspace(a,b,24),tw,10); q([(s*11,-2,36),(s*18,-3,38),(s*23,-3,43),(s*28,-3.4,45)],1.25,.6); q([(s*21,-3,41),(s*22.5,-3,46),(s*22,-3,50)],.75,.3); q([(s*24,-3,43.5),(s*28,-4,42),(s*31,-4,42.6)],.65,.3)
    knit(ring((0,0,44.4),9.6,9.3,.03),2.7,'#157a45',True); T=smoothpath([(5,-9,44),(7,-12,40),(8,-12.6,33),(9,-12.8,27)],50); knit(T,2.5,'#157a45'); R0=T[-1]+rng.normal(0,1,(200,3))*np.array([1.4,.9,.2]); strands(R0,np.tile([.05,0,-1.],(200,1)),4,.12,hairm(),(0,0,0),4,arr('#157a45')*rng.uniform(.7,1.3,(200,1)),.1)
    co=mat('#17181d',rough=.32,coat=.3,bump=('cells',.9,.8,.6)); H=union([ell((0,0,52.5),(9.7,9.2,9.4))])
    for a,z,r in((-5.4,55.6,1.75),(1.8,55.6,1.75)): sculpt(ell((a,surf(H,a,z),z),r),.25,mat=co)
    for i in range(6): a=-5.6+i*1.55; z=47.9-math.sin(i/5*math.pi)*1.5+.6; sculpt(ell((a,surf(H,a,z)+.1,z),.8),.2,mat=co)
    for z in(38,31.5): sculpt(ell((-1.6,surf(union([ell((0,0,34.5),(13,12,12))]),-1.6,z),z),1.75),.25,mat=co)
    P=smoothpath([(-1.8,-7,52.4),(-5,-13,52),(-12,-17.5,51.4)],40); tube(P,np.linspace(2.4,.35,40),mat('#f07a1c',rough=.45,coat=.2,sss=.25),24,bump=lambda L,A:-.22*(np.abs(np.sin(L*1.05+np.sin(A*2)))>.965))
    ft=mat('#14161c',rough=.6,sheen=.25,bump=('noise',2,.3,.2)); K=set(bpy.data.objects)
    lathe([(.01,0),(13.8,0),(14.6,.9),(13.8,1.8),(8.9,1.9),(8.2,6),(8.4,17),(9.2,18.4),(8.6,19.3),(.01,19.5)],ft); lathe([(9.0,1.9),(9.15,2.2),(9.0,5.9),(8.6,6.2)],mat(RED,rough=.35,sheen=.3))
    for s in(-1,1): 
        lf=[(0,0),(2,2.2),(3.2,1.4),(4.6,3),(6,1.8),(8,2.4),(9.4,0)]; pl=lf+[(a,-b) for a,b in lf[-2:0:-1]]; o=slab(pl,-.25,.25,mat('#157a3c',rough=.2,coat=.7),.15); move(o,TR(4,-8.6,4.4,ry=-.45 if s>0 else math.pi+.45,rz=.35))
    for a,b in((3.4,4.4),(5,4.9),(4.1,3)): ball((a,-9.4,b),1.05,mat('#d0142e',rough=.08,coat=1.))
    snowblob((-1,0,19.8),(8,8,2),.5); move([o for o in bpy.data.objects if o not in K],TR(-.5,0,59.6,ry=-.1,s=.93)); snowblob((0,-2,.5),(20,15,3),.7)
def robin(wing=0):
    """flies to -x; wing -1..1"""
    b=union([(ell((0,0,0),(15.5,9.5,10.5)),4),(ell((-11,0,6),(8.3,7.6,7.8)),5),(cap((10,0,-.5),(18,0,1),6,2.6),5)]); br=lambda p:(p[:,2]<4-(p[:,0]+12)*.33)&(p[:,0]<3)
    def cl(p):
        c=np.array([arr(h) for h in('#6d4c36','#573a28','#846045')])[rng.integers(0,3,len(p))]; m=br(p); c[m]=np.array([arr(h) for h in('#d9401f','#c42d18','#ec6430')])[rng.integers(0,3,m.sum())]; w=(p[:,2]<-3)&(p[:,0]>1); c[w]=arr('#e8ddd0')*rng.uniform(.8,1.05,(w.sum(),1)); return c
    o=sculpt(b,.6,mat=mat('#553a28')); fur(o,26000,2.5,cl,(1,0,-.05),.16,.26,curl=0,k=4,jit=.1)
    def feather(M,L,w,c):
        t=np.linspace(0,1,16); V=[];
        for q in t: 
            ww=w*math.sin(min(1,q*1.25+.12)*math.pi*.8+.2)**.7
            for s in np.linspace(-1,1,7): V.append((q*L,s*ww,-.35*abs(s)*ww*.6+math.sin(abs(s)*18+q*50)*.05))
        F=[(i*7+j,(i+1)*7+j,(i+1)*7+j+1,i*7+j+1) for i in range(15) for j in range(6)]; o=mesh(V,F,mat(c,rough=.5,sheen=.2,var=.2,varscale=.9)); m=o.modifiers.new('s','SOLIDIFY'); m.thickness=.25; sp=tube([(0,0,.2),(L*.97,0,.2)],np.array([.32,.1]),mat('#cdb9a0',rough=.4),6); return move([o,sp],M)
    for i in range(-3,4): feather(TR(14,i*.8,.6+abs(i)*.2,rz=i*.09,ry=-.1),16-abs(i),2,'#4d3425' if i%2 else '#5d4130')
    for s in(-1,1):
        fl=wing*.95
        for row,(n,L,w,c0,c1) in enumerate(((9,21,2.9,'#3f2a1d','#4e3626'),(8,13.5,2.7,'#5a3f2d','#6a4c37'),(7,8.5,2.3,'#7a5a43','#6d4f3a'))):
            for i in range(n):
                u=i/(n-1); M=TR(-5+u*9,s*7.5,3.5+row*.55)@Matrix.Rotation(s*-fl if s<0 else -fl*s,4,'X')@TR(0,s*(2+u*0),0)@Matrix.Rotation(s*(1.62-u*1.05),4,'Z'); feather(M,L*(1-.25*abs(u-.35)),w,c0 if i%2 else c1)
    for s in(-1,1): eye((-14.6,s*5.9,8.2),1.75,(-.5,s*.86,.1),iris=('#1a0c05','#2b150a'))
    sculpt(union([cap((-18.4,0,5.6),(-25,0,4),2,.35)]),.2,mat=mat('#e79a2a',rough=.3,coat=.4)); 
    for s in(-1,1): tube(smoothpath([(4,s*3,-9),(7,s*3,-12),(11,s*3,-12.4)],12),.55,mat('#a0673a',rough=.5),8)
    for o in list(bpy.data.objects): move(o,TR(rz=.25))
def bell():
    g=mat('#f2b02c',metal=1.,rough=.13,bump=('noise',.6,.06,.3)); pr=[(.01,13.2),(3,12.9),(6,11.2),(7.6,7),(8.2,1),(9.3,-4),(12.2,-7.6),(13,-8.8),(12.4,-9.6),(11.4,-9),(8.4,-4),(7.2,1),(6.4,7),(.01,11)]; a=smoothpath([(r,0,z) for r,z in pr],90)[:,[0,2]]; a[:,0]=np.maximum(a[:,0],.01); lathe(a[::-1],g)
    for z,r in((-1.4,8.95),(-5.2,10.35),(4,8.15)): tube(ring((0,0,z),r,r),.38,g,8,True)
    for i in range(26): an=i*TAU/26; ball((9.55*math.cos(an),9.55*math.sin(an),-3.3),.62,g,seg=12)
    ball((0,0,-10.4),3.3,mat('#c9851d',metal=1.,rough=.2)); bow(TR(0,0,14,s=.8),RED)
def wreath(c,r,B=1):
    n=int(2600*B); g=rng.uniform(0,TAU,n); v=rng.uniform(0,TAU,n); R=r*.82; q=r*.17; d=np.stack([np.cos(g),0*g,np.sin(g)],1); tn=np.stack([-np.sin(g),0*g,np.cos(g)],1); o=d*np.cos(v)[:,None]+np.array([0,-1,0])*np.sin(v)[:,None]
    P=np.array(c)+d*R+o*q; cs=np.array([arr(h) for h in('#1d6e40','#0f4a28','#319a5c')])[rng.integers(0,3,n)]; strands(P,o+tn*rng.choice([-.9,.9],n)[:,None],r*.3,r*.022,hairm(),None,3,cs,.3); tube(np.array(c)+np.stack([np.cos(np.linspace(0,TAU,60,False))*R,np.zeros(60),np.sin(np.linspace(0,TAU,60,False))*R],1),q,mat('#0c3a20'),10,True)
    for i in range(9): a=i*TAU/9+.25; ball((c[0]+math.cos(a)*R,c[1]-q*1.5,c[2]+math.sin(a)*R),r*.115,mat('#d0142e' if i%3 else '#f3b43a',rough=.08,coat=1.),seg=20)
    bow(TR(c[0],c[1]-q*2.2,c[2]-r*.86,s=r*.06),RED)
def gumdrop(c,r,h):
    f=union([cap((c[0],c[1],c[2]+r*.35),(c[0],c[1],c[2]+r*1.0),r*.98,r*.66)]); o=sculpt(f,r*.07,mat=mat(h,rough=.32,trans=.15,sss=.4,sssr=3)); p,n=sample(o,int(260+r*40)); k=[]; V=[];F=[]
    for a,b in zip(p,n):
        s=r*rng.uniform(.028,.05); i=len(V); e=rng.normal(0,1,(4,3)); e/=np.linalg.norm(e,axis=1)[:,None]; V+=list(a+b*s*.5+e*s*1.3); F+=[(i,i+1,i+2),(i,i+2,i+3),(i,i+3,i+1),(i+1,i+3,i+2)]
    mesh(V,F,mat('#ffffff',rough=.15,spec=.8),smooth=False)
def mint(c,r):
    def col(d): a=np.arctan2(d[:,2],d[:,0]); q=np.hypot(d[:,0],d[:,2]); k=((a*6/TAU+q*.55)%1<.5); return np.where(k[:,None],arr('#c50f26'),arr('#fffaf6'))
    ball(c,(r,r*.38,r),mat(attr=True,rough=.08,coat=1.,sss=.1),col,seg=140)
ICE=lambda c='#f3f1ef':mat(c,rough=.32,coat=.35,coatr=.2,sss=.35,sssr=1.6,spec=.45)
def pipe(P,r,c='#ffffff',n=60,closed=False): return tube(smoothpath(P,n,closed),r,ICE(c),14,closed,bump=lambda L,A:r*.07*np.sin(L*1.3/r+A))
def house(tr='#f3f1ef',dc='#a85f26',cols=('#d0142e','#22a558','#2a86dc','#f3b01c'),seed=1,big=True,chim=50):
    """gable-fronted cottage about 230 wide with its overhangs, base at 0"""
    D=52; dg=mat(dc,rough=.72,sss=.06,var=.16,varscale=.06,bump=[('noise',.22,.35,1.2),('noise',1.4,.5,.6),('cells',.55,.25,.5)]); dk=mat('#6a3514',rough=.65,var=.14,varscale=.1,bump=[('noise',.3,.35,1),('noise',1.6,.5,.5)]); y=-D-.5
    slab([(-82,0),(82,0),(82,98),(0,176),(-82,98)],-D,D,dg,3,4)
    # roof slabs
    n=np.array([math.sin(.76),0,math.cos(.76)])
    for s in(-1,1): slab([(0,190),(s*112,86),(s*106,79.5),(0,178)] if s>0 else [(0,190),(0,178),(-106,79.5),(-112,86)],-D-13,D+8,dk,2,3)
    for s in(-1,1):
        L=[]
        for yy in np.linspace(-D-5,D+3,7):
            for q in np.linspace(.03,.97,9): L.append(ell((s*(q*109+rng.uniform(-2,2)),yy+rng.uniform(-3,3),191.5-q*102),(rng.uniform(11,14),rng.uniform(12,15),rng.uniform(5,7.5))))
        sculpt(union(L,5),1.5,mat=snowmat())
    sculpt(union(chain([(rng.uniform(-1,1),yy,192+rng.uniform(-1,1)) for yy in np.linspace(-D-8,D+5,9)],[7]*9),4),1.2,mat=snowmat())
    yf=-D-13.6
    f=[]
    for s in(-1,1):
        P=[(s*(t*111),yf,188-t*103.5) for t in np.linspace(0,1,14)]; f+=chain([(a+0,b,c+.4*math.sin(i*2.3)) for i,(a,b,c) in enumerate(P)],[5.2]*14)
        for t in np.linspace(.07,.98,13): L=rng.uniform(5,14); a=(s*t*111,yf+.5,184-t*103.5); f.append(cap(a,(a[0],a[1]-.3,a[2]-L),3.6,rng.uniform(1.6,2.5)))
        # snow-like icing running back over the eaves
        for yy in np.linspace(-D-10,D+4,13): L=rng.uniform(4,12); f.append(cap((s*110,yy,84),(s*111,yy,84-L),3.4,2))
    sculpt(union(f,2.6),1.05,mat=ICE(tr))
    i=0
    for s in(-1,1):
        for t in np.linspace(.09,.95,7): gumdrop((s*t*111,yf-1,191.5-t*103.5),5.0,cols[i%4]); i+=1
    gumdrop((0,yf-1,192),6,cols[0])
    # scalloped icing on the gable
    for z in np.arange(104,166,10.5):
        hw=(176-z)/.95-5; m=max(2,int(hw*2/11)); X=np.linspace(-hw,hw,m*8+1); P=np.stack([X,np.full_like(X,y-.6),z-4.2*np.abs(np.sin((X+hw)/(2*hw)*m*math.pi))],1); tube(P,1.05,ICE(tr),10)
    for q,(a,b) in enumerate(((0,126),(-29,113),(29,113),(0,152))): 
        if q in(0,): mint((a,y-1.5,b),9)
        elif q==3: mint((a,y-1.5,b),6)
        else: gumdrop((a,y-1,b-4),5.6,cols[q])
    for _ in range(130): 
        z=rng.uniform(100,166); hw=(174-z)/.95-5; a=rng.uniform(-hw,hw); g=rng.uniform(0,math.pi); d=np.array([math.cos(g),0,math.sin(g)])*1.5; c=np.array([a,y-.4,z]); tube([c-d,c,c+d],.62,mat(cols[rng.integers(0,4)] if rng.random()<.8 else '#ffffff',rough=.25,coat=.6),8)
    pipe([(-80,y-.4,z) for z in(2,30,60,97)],2.3,tr); pipe([(80,y-.4,z) for z in(2,30,60,97)],2.3,tr)
    P=[(-78+t*52,y-.6,9+4*math.sin(t*TAU*3)) for t in np.linspace(0,1,40)]; pipe(P,1.4,tr); pipe([(-a,b,c) for a,b,c in P],1.4,tr)
    # door
    slab([(-17,0),(17,0),(17,44)]+[(17*math.cos(a),44+18*math.sin(a)) for a in np.linspace(.2,math.pi-.2,14)]+[(-17,44)],y-2.6,y+1,mat('#5a2a12',rough=.45,coat=.35,coatr=.25,bump=[('wood',.12,.5,.8),('noise',.8,.25,.4)]),.8)
    for a in(-8.6,0,8.6): tube([(a,y-2.7,1),(a,y-2.7,60-abs(a)*.35)],.35,mat('#2c1206'),6)
    pipe([(-19,y-1.6,0),(-19,y-1.6,22),(-19,y-1.6,45)]+[(19*math.cos(a),y-1.6,45+20*math.sin(a)) for a in np.linspace(math.pi-.35,.35,7)]+[(19,y-1.6,45),(19,y-1.6,22),(19,y-1.6,0)],2.5,tr,120); ball((11.5,y-4.6,26),2.4,GOLD()); wreath((0,y-4.5,43),11,1.5 if big else 1)
    # windows of glowing sugar glass
    for s in(-1,1):
        cx=s*51; sg=mat('#ffb63c',rough=.12,coat=1.,emc='#ff9d2a',emit=1.35,bump=('noise',.16,.4,1.5)); slab([(cx-14,46),(cx+14,46),(cx+14,73),(cx-14,73)],y-.8,y+1,sg,.3)
        for P in([(cx,y-1.4,46),(cx,y-1.4,73)],[(cx-14,y-1.4,59.5),(cx+14,y-1.4,59.5)]): tube(P,1.35,ICE(tr),12)
        q=[(cx-15,46),(cx,45),(cx+15,46),(cx+15.6,59.5),(cx+15,73),(cx,74),(cx-15,73),(cx-15.6,59.5)]; pipe([(a,y-1.3,b) for a,b in q],2.3,tr,90,True)
        fl=union([cap((cx-17,y-4,41.5),(cx+17,y-4,41.5),3,3)]+[cap((cx-15+i*6,y-5,41),(cx-15+i*6,y-5,38-rng.uniform(0,5)),2.2,1.5) for i in range(6)],2); sculpt(fl,.6,mat=ICE(tr))
        for i,a in enumerate((-10.5,0,10.5)): gumdrop((cx+a,y-5,43.4),3.9,cols[(i+(s>0))%4])
        mint((cx,y-1.4,86),5)
    # chimney
    ck=mat('#8c4d20',rough=.7,var=.15,varscale=.1,bump=('noise',1.2,.5,.5)); cube((chim,-8,160),(23,23,52),ck,1.6)
    for i in range(5): pipe([(chim-11.6,-20,141+i*9),(chim,-20,141.5+i*9),(chim+11.6,-20,141+i*9)],.75,tr,20); 
    for i in range(4): a=chim+(-4 if i%2 else 5); tube([(a,-20,141+i*9),(a,-20,150+i*9)],.75,ICE(tr),8)
    sculpt(union([cap((chim-11,-16,186),(chim+11,-16,186),4,4),cap((chim-11,2,186),(chim+11,2,186),4,4),cap((chim-11,-16,186),(chim-11,2,186),4,4),cap((chim+11,-16,186),(chim+11,2,186),4,4)]+[cap((chim-12+i*6,-19.4,185),(chim-12+i*6,-19.6,181-rng.uniform(0,7)),3,1.8) for i in range(5)],2.5),.7,mat=ICE(tr))
    for s in(-1,1):
        K=set(bpy.data.objects); cane(82 if big else 78,False); move([o for o in bpy.data.objects if o not in K],TR(s*94,-D-10,0)@Matrix.Diagonal((-s,1,1,1)) if s>0 else TR(s*94,-D-10,0)) if False else move([o for o in bpy.data.objects if o not in K],TR(s*(100),-D-12,0,rz=math.pi if s>0 else 0))
    for a,h,yy,r in((-116,0,-40,10),(-36,1,-74,10),(37,2,-74,10),(116,3,-40,10)): gumdrop((a,yy,-2),r,cols[h])
    g=union([ell((a,-D-14+rng.uniform(-6,6),-3),(rng.uniform(18,30),13,rng.uniform(5,8))) for a in np.linspace(-112,112,11)],5); sculpt(g,1.4,mat=snowmat())
def grave():
    m=mat('#7d8494',rough=.85,var=.25,varscale=.12,bump=[('noise',.35,.6,1.2),('noise',2.2,.6,.5),('cells',.35,.25,.6)]); P=[(-25,-2),(25,-2),(25,36)]+[(25*math.cos(a),37+20*math.sin(a)) for a in np.linspace(.12,math.pi-.12,24)]+[(-25,36)]; o=slab(P,-7,7,m,2.2,4)
    f=None
    for tx,sz,z in(('RIP',19,30),('SANTA',11.5,15)):
        cu=bpy.data.curves.new('t','FONT'); cu.body=tx; cu.size=sz; cu.align_x='CENTER'; cu.extrude=1.2; cu.offset=.35; t=bpy.data.objects.new('t',cu); bpy.context.scene.collection.objects.link(t); t.matrix_world=TR(0,-6.9,z,rx=math.pi/2); cu.materials.append(mat('#262b38',rough=.9))
    pipe_=tube(smoothpath([(-20,-7,1),(-20,-7,36)]+[(20*math.cos(a),-7,37+15*math.sin(a)) for a in np.linspace(math.pi-.2,.2,9)]+[(20,-7,36),(20,-7,1)],90),.75,mat('#a7aebd',rough=.8),8)
    for a,b in((-25,8),(17,12)): 
        n=1500; p=np.stack([a+rng.random(n)**1.6*b*np.sign(-a),np.full(n,-6.8),rng.random(n)*rng.random(n)*13-1],1); strands(p,np.tile([0,-.7,.9],(n,1)),2.6,.12,hairm(.7),(0,0,-.5),4,np.array([arr(h) for h in('#5d7d36','#7c9a4a','#3f5a28')])[rng.integers(0,3,n)],.5)
    move(list(bpy.data.objects),TR(rz=-.22)); snowblob((-17,-9,0),(12,7,4)); snowblob((15,-9,0),(13,7,4.4)); snowblob((0,-9,-.6),(14,6,2.6))
def moon():
    C=rng.normal(0,1,(70,3)); C/=np.linalg.norm(C,axis=1)[:,None]; C[:,1]=-np.abs(C[:,1]); rr=np.concatenate([[.27,.22,.2,.17],rng.uniform(.03,.12,66)])
    n=260; u=np.linspace(0,TAU,2*n,endpoint=False); w=np.linspace(.001,math.pi-.001,n); d=np.stack([np.outer(np.sin(w),np.cos(u)),np.outer(np.sin(w),np.sin(u)),np.outer(np.cos(w),np.ones(2*n))],-1).reshape(-1,3); h=np.zeros(len(d)); dk=np.zeros(len(d))
    for c,r in zip(C,rr): q=np.arccos(np.clip(d@c,-1,1))/r; h+=np.where(q<1,(q**2-1)*r*.2,0)+np.exp(-((q-1)/.16)**2)*r*.055; dk+=np.exp(-(q*1.1)**4)*.24
    m=2*n; F=[(i*m+j,(i+1)*m+j,(i+1)*m+(j+1)%m,i*m+(j+1)%m) for i in range(n-1) for j in range(m)]; c=arr('#fff0c8')*(1-np.clip(dk,0,.5))[:,None]
    mesh(d*(1+h)[:,None]*32,F,mat(attr=True,rough=.95,var=.1,varscale=.09,emc='#ffdf9a',emit=.05,bump=[('noise',.3,.5,1),('noise',1.4,.4,.4)]),c)
def canopy():
    n=140;m=40; V=[];C=[];a,b=arr('#c4142b'),arr('#fbf7f2')
    for i in range(m+1):
        p=i/m*1.62
        for j in range(n): 
            t=j/n*TAU; g=(j/n*12)%1; puff=.9+.13*math.sin(g*math.pi)**.6*math.sin(p); r=44*math.sin(p)*puff; V.append((r*math.cos(t),r*math.sin(t)*.8,45*math.cos(p)*(.95+.05*puff)+44-(1-math.sin(g*math.pi))*3*(i/m)**5*-1)); C.append(a if int(j/n*12)%2 else b)
    F=[(i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n) for i in range(m) for j in range(n)]; o=mesh(V,F,mat(attr=True,rough=.38,sheen=.3,sss=.12,coat=.12,bump=[('noise',.13,.5,2),('weave',3,.12,.1)]),np.array(C)); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.4
    for j in range(12): t=j/12*TAU; e=np.array([43.5*.9*math.cos(t),43.5*.72*math.sin(t),42.5]); tube([(14*math.copysign(1,e[0]),0,2),e*.5+np.array([7*math.copysign(1,e[0]),0,0]),e],.32,mat('#e9eef2',rough=.6),6)
def silk():
    X,Y=np.meshgrid(np.linspace(0,1,150),np.linspace(0,1,70)); Z=sum(rng.uniform(1,3.4)/(1+i*.35)*np.sin(X*rng.uniform(4,22)+Y*rng.uniform(-14,14)+rng.uniform(0,6)) for i in range(9)); e=np.clip(np.minimum(np.minimum(X,1-X)*5,np.minimum(Y,1-Y)*4),0,1); Z=(np.abs(Z)*1.3+5)*e**.6
    V=np.stack([16+X*74,-22+Y*40+np.sin(X*9)*3,Z-.6],-1).reshape(-1,3); a,b=arr('#c4142b'),arr('#fbf7f2'); C=np.where((((X+Y*.25)*5).astype(int)%2)[...,None],b,a).reshape(-1,3); F=[(i*150+j,i*150+j+1,(i+1)*150+j+1,(i+1)*150+j) for i in range(69) for j in range(149)]; mesh(V,F,mat(attr=True,rough=.35,sheen=.3,coat=.15,bump=('noise',.2,.4,1.5)),C)
def garland(w=150):
    n=26000; u=rng.random(n); c=np.stack([u*w,0*u,-(2+64*u*(1-u))],1); v=rng.uniform(0,TAU,n); t=np.stack([0*u+1,0*u,-(64-128*u)/w],1); o=np.stack([0*v,np.cos(v),np.sin(v)],1); cs=np.array([arr(h) for h in('#1d6e40','#0f4a28','#319a5c','#17593a')])[rng.integers(0,4,n)]
    strands(c+o*rng.random((n,1))*1.6,o+t*rng.choice([-.55,.55],n)[:,None],6,.17,hairm(),(0,0,-.1),3,cs,.25)
    for i in range(11): q=rng.random(); a=rng.uniform(0,6); ball((q*w,-3.4,-(2+64*q*(1-q))+math.sin(a)*2.5),1.6,mat('#c50f26',rough=.08,coat=1.),seg=24)
    for i in range(5): q=(i+.2+rng.random()*.6)/5; snowblob((q*w,-1,-(64*q*(1-q))+1.7),(8,3,1.6),.4)
    for q in(0,w): bow(TR(q,-5,-3,s=.72),RED)
def bulb(h,lit):
    lathe([(.01,1),(2.5,1),(2.7,.4),(2.7,-3),(2.4,-3.6),(.01,-3.6)][::-1],mat('#1f3a2b',rough=.4,metal=.3)); a=smoothpath([(r,0,z) for r,z in[(2.3,-3),(3.6,-5.6),(4.2,-8.4),(3.4,-12),(1.6,-15),(.01,-16.2)]],40)[:,[0,2]]; a[:,0]=np.maximum(a[:,0],.01); lathe(a[::-1],mat(h,rough=.06,coat=1.,trans=.35,sss=.2,**(dict(emc=h,emit=1.1) if lit else {})),48)
def ground(w=640,d=530):
    """a strip of snow seen from above, tiling left to right"""
    nx,ny=760,640; X=np.linspace(0,w,nx+1); Y=np.linspace(0,d,ny+1); XX,YY=np.meshgrid(X,Y); H=0*XX; a=XX/w*TAU
    for i in range(46): k=rng.integers(1,9)*(1 if i<30 else 3); q=rng.uniform(.02,.12)*(1 if i<30 else 2.4); H+=np.sin(a*k*rng.choice([-1,1])+YY*q+rng.uniform(0,6)+1.5*np.sin(a*rng.integers(1,4)+YY*.02))*1.0/(k**.55+q*14)
    H=H*2.1; V=np.stack([XX,-YY,H],-1).reshape(-1,3); m=nx+1; F=[(i*m+j,(i+1)*m+j,(i+1)*m+j+1,i*m+j+1) for i in range(ny) for j in range(nx)]
    g,t,b=nodes('snow'); setp(b,rough=.6,sss=.25,spec=.3); b.inputs['Base Color'].default_value=hexc('#eaf2ff'); b.inputs['Subsurface Radius'].default_value=(.5,.8,1); b.inputs['Subsurface Scale'].default_value=2; L=t.links; co=t.nodes.new('ShaderNodeTexCoord').outputs['Object']
    sx=t.nodes.new('ShaderNodeSeparateXYZ'); L.new(co,sx.inputs[0]); cb=t.nodes.new('ShaderNodeCombineXYZ'); mu=t.nodes.new('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=TAU/w; L.new(sx.outputs[0],mu.inputs[0])
    for f,i in(('COSINE',0),('SINE',2)): q=t.nodes.new('ShaderNodeMath'); q.operation=f; L.new(mu.outputs[0],q.inputs[0]); s=t.nodes.new('ShaderNodeMath'); s.operation='MULTIPLY'; s.inputs[1].default_value=w/TAU; L.new(q.outputs[0],s.inputs[0]); L.new(s.outputs[0],cb.inputs[i])
    L.new(sx.outputs[1],cb.inputs[1]); pv=None
    for sc,st,di in((.12,.45,2.5),(.9,.5,.6),(3.5,.4,.25)): nz=t.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=sc; nz.inputs['Detail'].default_value=6; L.new(cb.outputs[0],nz.inputs['Vector']); bp=t.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=st; bp.inputs['Distance'].default_value=di; L.new(nz.outputs[0],bp.inputs['Height']); (L.new(pv,bp.inputs['Normal']) if pv else None); pv=bp.outputs[0]
    L.new(pv,b.inputs['Normal']); 
    for o in(-w,0,w): z=mesh(V+np.array([o,0,0]),F,g)
    P=[];Dr=[];C=[];Ln=[]
    for i in range(15): 
        cx,cy=rng.uniform(15,w-15),rng.uniform(4,d-12) if i>3 else rng.uniform(5,12); n=70; q=rng.normal(0,2.2,(n,2)); hh=H[min(ny,int(cy/d*ny)),int(cx/w*nx)]
        for o in(0,): P.append(np.stack([cx+q[:,0],-cy+q[:,1],np.full(n,hh-1)],1)); Dr.append(np.stack([rng.normal(0,.5,n),rng.normal(.35,.2,n),np.ones(n)],1)); C.append(np.array([arr(h) for h in('#a59a55','#c9b877','#7f8a49','#8b7a3e')])[rng.integers(0,4,n)]); Ln.append(np.full(n,9.))
        snowblob((cx,-cy-2,hh-.6),(7,3,2),.6,4)
    strands(np.vstack(P),np.vstack(Dr),np.concatenate(Ln),.24,hairm(.6),(.0,.2,-.35),6,np.vstack(C),.2)
if __name__=='__main__':
    T=dict(cane=lambda:(cane(),(-14,-60,30,8)),fir=lambda:(fir(snow=.4),(-50,-112,50,14)),firb=lambda:(fir(100,False,('#3f8587','#2c6a70','#5a9fa0'),.55),(-50,-106,50,14)),snowman=lambda:(snowman(),(-40,-86,40,10)),robin=lambda:(robin(.7),(-34,-34,36,24)),bell=lambda:(bell(),(-18,-30,18,16)),
     house=lambda:(move(house() or list(bpy.data.objects),TR(rz=.12)),(-132,-212,132,28)),grave=lambda:(grave(),(-34,-64,34,8)),moon=lambda:(moon(),(-34,-34,34,34)),canopy=lambda:(canopy(),(-50,-98,50,4)),silk=lambda:(silk(),(8,-24,98,10)),garland=lambda:(garland(),(-8,-9,158,40)),bulb=lambda:(bulb('#ff2d3f',True),(-7,-4,7,18)),ground=lambda:(ground(),(0,0,640,330)))
    for n in(sys.argv[1:] or T):
        reset(); _,b=T[n](); render('t_'+n,*b,2 if n in('house','ground') else 4,spp=24,**(dict(pitch=38,low=True,expo=-.1) if n=='ground' else {}))
