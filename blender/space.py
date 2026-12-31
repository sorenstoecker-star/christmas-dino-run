from sky import *
from food import face
# ---------- level 5: outer space ----------
def rockwall(w=640,h=404):
    """the side of an endless moon, tiling left to right, craters and all"""
    nx,ny=900,560; X=np.linspace(-20,w+20,nx+1); Z=np.linspace(0,1,ny+1); XX,TT=np.meshgrid(X,Z); a=XX/w*TAU; d=np.random.default_rng(8)
    top=1.6*np.sin(a*3+1)+1.2*np.sin(a*7+2)+.7*np.sin(a*13); ZZ=top*(1-TT)**6-TT*h; Y=12*np.exp(-(-ZZ)/3.2)+0*XX; dk=0*XX
    for i in range(60): k=d.integers(1,12); q=d.uniform(.01,.12); Y+=np.sin(a*k*d.choice([-1,1])+ZZ*q+d.uniform(0,6))*1.1/(k**.5+q*12)
    for i in range(95):
        r=d.uniform(24,44) if i<9 else d.uniform(4,17); cx=d.uniform(0,w); cz=-d.uniform(r+6,h-4)
        dx=(XX-cx+w/2)%w-w/2; q=np.sqrt(dx**2+((ZZ-cz)*1.08)**2)/r; Y+=np.where(q<1,(1-q**2)*r*.34,0)-np.exp(-((q-1)/.15)**2)*r*.11; dk+=np.exp(-(q*1.1)**4)*.2
    V=np.stack([XX,Y,ZZ],-1).reshape(-1,3); m=nx+1; F=[(i*m+j,(i+1)*m+j,(i+1)*m+j+1,i*m+j+1) for i in range(ny) for j in range(nx)]
    c=(arr('#a9a0d0')*(1-np.clip(dk,0,.45)).reshape(-1)[:,None]); mesh(V,F,mat(attr=True,rough=.95,emc='#5a3fae',emit=.05,bump=[('noise',.9,.35,.5)]),c)
SK=lambda:mat('#5fd65a',rough=.35,sss=.4,sssr=3,coat=.5)
def alien(ufo=False):
    b=[ell((0,0,15),(12.5,10,14)),ell((0,0,27),(14.5,11,11))]
    P=[(b[0],6),(b[1],6)]
    for s in(-1,1): P+=[(cap((s*10,-2,17),(s*18,-4,26),2.6,2),3),(cap((s*18,-4,26),(s*20,-4,30),2,2.8),2),(cap((s*6,0,5),(s*8,-3,1.5),4,4),3),(cap((s*6,0,36),(s*10,0,45),1.6,1.2),2)]
    sculpt(union(P,4),.45,mat=SK())
    for s in(-1,1): ball((s*10.4,0,46.5),2.8,NE('#ff4fb8',2.6))
    from food import eye
    for q,z,r in((-1,28,3.9),(1,28,3.9),(0,33.6,4.6)): eye((q*7.4,-9.6,z),r,(-.4,-.9,-.05),iris=('#2a0a4a','#8a3cff'))
    tube([(a*7,-10.6+abs(a)*1.5,19.6-(1-a*a)*3) for a in np.linspace(-1,1,16)],1,mat('#123a18',rough=.4),8)
    for x in(-3,3): spike((x,-11.4,17.9),(0,-.1,-1),3,1.1,mat('#ffffff',rough=.3))
def crystal():
    d=np.random.default_rng(3)
    for i,(x,y,l,r,t) in enumerate(((0,0,48,7,.02),(-10,-4,34,5.4,-.3),(11,-3,36,5.6,.28),(-17,-1,20,4,-.55),(18,0,21,4.2,.5),(-4,-9,24,4.6,-.12),(6,-9,20,4,.16))):
        o=lathe([(.01,-6),(r*.8,-6),(r,l*.62),(.01,l)][::-1],mat(('#c04dff','#7a5cff','#ff4fc0')[i%3],rough=.08,coat=1.,emc=('#a020ff','#4a3cff','#ff2fa0')[i%3],emit=.55),6,(0,0,0))
        for p in o.data.polygons: p.use_smooth=False
        move(o,TR(x,y,0,ry=t,rz=0))
    for i in range(9): ball((d.uniform(-22,22),d.uniform(-11,-4),1),d.uniform(2,4),mat('#8a80b0',rough=.95))
def flag():
    tube([(0,0,-2),(0,0,63)],1.5,ST(),16); ball((0,0,64),2.4,GOLD()); n=40; V=[];F=[]
    for i in range(n+1):
        for j in range(17): u=i/n; V.append((1+u*33,-1+math.sin(u*7)*2.2*u,61-j*1.32-u*1.5+math.sin(u*6)*.8))
    F=[(i*17+j,i*17+j+1,(i+1)*17+j+1,(i+1)*17+j) for i in range(n) for j in range(16)]; m=mat('#e0243c',rough=.6,sheen=.4); m.use_backface_culling=False; mesh(np.array(V),F,m)
    text('DIBS',11,18,-4.2,45.6,mat('#ffffff',rough=.5,emc='#ffffff',emit=.25),.4); 
    for i in range(6): ball((-7+i*3,-2+i%2*2,.6),2.6+i%3,mat('#8a80b0',rough=.95))
def loo():
    w=mat('#f4f7fb',rough=.12,coat=1.,sss=.1)
    lathe([(.01,0),(9,0),(9,2.5),(6.4,6),(6.6,11),(12.6,18),(13.6,22.6),(12.6,23.4),(.01,23.4)],w,72,(-3,0,0)); o=lathe([(8.4,23.4),(14.2,23.4),(14.4,25.4),(9,25.4)],mat('#ff8fc0',rough=.25,coat=.8),72,(-3,0,0))
    cube((12.6,0,33),(8.5,24,21),w,2.4); cube((12.6,0,44.6),(10,26,3),w,1.2); tube([(8,-9,39),(5.6,-9,38.6),(5.4,-5,38)],.9,GOLD(),12); ball((-3,0,22.6),(8,8,1.4),mat('#35c9ff',rough=.05,emc='#35c9ff',emit=.5))
    tube([(12.6,-13.4,30),(12.6,-15,30)],1.4,ST(),12); tube([(12.6,-18,30),(12.6,-13,30)],3.6,mat('#ffffff',rough=.9),24); scene_rot(.28)
def ufo():
    lathe([(.01,-7),(10,-7),(17,-4.5),(30,0),(31,1.6),(28,3.4),(14,6.6),(.01,6.6)],ST(),120); tube(ring((0,0,.8),31,31),1.2,NE(CY,3),10,True)
    for i in range(14): a=i/14*TAU; ball((25*math.cos(a),25*math.sin(a),-2.6),1.9,NE((GR,PK,AM)[i%3],4),seg=16)
    K=set(bpy.data.objects); alien(); move([o for o in bpy.data.objects if o not in K],Matrix.Translation((0,0,-2))@Matrix.Scale(.5,4))
    K=glass(); ball((0,0,6),(14.5,14.5,17.5),K); lathe([(4,-9),(11,-6.8),(4,-6.8)],NE('#eaffb0',3),64); scene_rot(.1)
def glass(c='#cfeaff',k=.32):
    m=bpy.data.materials.new('glass'); m.use_nodes=True; t=m.node_tree; L=t.links; b=next(n for n in t.nodes if n.type=='BSDF_PRINCIPLED'); out=next(n for n in t.nodes if n.type=='OUTPUT_MATERIAL')
    b.inputs['Base Color'].default_value=hexc(c); b.inputs['Roughness'].default_value=.03; b.inputs['Metallic'].default_value=.6; tr=t.nodes.new('ShaderNodeBsdfTransparent'); lw=t.nodes.new('ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value=k
    mr=t.nodes.new('ShaderNodeMapRange'); mr.inputs['To Min'].default_value=.05; mr.inputs['To Max'].default_value=.85; L.new(lw.outputs['Facing'],mr.inputs['Value']); mx=t.nodes.new('ShaderNodeMixShader'); L.new(mr.outputs[0],mx.inputs[0]); L.new(tr.outputs[0],mx.inputs[1]); L.new(b.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],out.inputs['Surface']); return m
def bowl():
    """goes over his head, hat and all"""
    ball((0,0,0),(34,34,33),glass(),seg=128); tube(ring((0,0,-27.4),20.4,20.4),2.6,ST(),20,True); tube(ring((0,0,-30.6),21,21),1.6,mat('#d0142e',rough=.2,coat=1.),16,True)
    hl=mat('#ffffff',emc='#ffffff',emit=1.); a=np.linspace(2.3,2.95,30); tube(np.stack([np.cos(a)*27,0*a-20,np.sin(a)*27],1),np.sin(np.linspace(0,math.pi,30))*1.7+.1,hl,12); ball((-19,-26,-1),1.5,hl)
def lumpy(R,seed,c='#8d7f76'):
    d=np.random.default_rng(seed); C=d.normal(0,1,(46,3)); C/=np.linalg.norm(C,axis=1)[:,None]; C=C[(C[:,1]>-.72)|(abs(C[:,0])>.6)]; K=d.normal(0,1.6,(14,3)); ph=d.uniform(0,6,14)
    n=170; u=np.linspace(0,TAU,2*n,endpoint=False); w=np.linspace(.001,math.pi-.001,n); D=np.stack([np.outer(np.sin(w),np.cos(u)),np.outer(np.sin(w),np.sin(u)),np.outer(np.cos(w),np.ones(2*n))],-1).reshape(-1,3); h=0*D[:,0]; dk=0*h
    for k,p in zip(K,ph): h+=.022*np.sin(D@k*1.7+p)
    for q0,r in zip(C,d.uniform(.1,.34,len(C))): q=np.arccos(np.clip(D@q0,-1,1))/r; h+=np.where(q<1,(q**2-1)*r*.3,0)+np.exp(-((q-1)/.18)**2)*r*.08; dk+=np.exp(-(q*1.1)**4)*.22
    m=2*n; F=[(i*m+j,(i+1)*m+j,(i+1)*m+(j+1)%m,i*m+(j+1)%m) for i in range(n-1) for j in range(m)]
    mesh(D*(1+h)[:,None]*R*np.array([1.06,1,.94]),F,mat(attr=True,rough=.95,var=.12,varscale=3/R,bump=[('noise',9/R,.5,R*.03),('noise',36/R,.4,R*.012)]),arr(c)*(1-np.clip(dk,0,.5))[:,None])
def meteor(): lumpy(16,4,'#a8674a'); face(0,-15.6,3,.95)
def rock(m): lumpy(44,9); face(0,-44,8,2.3,m)
def land(D):
    v=0*D[:,0]; d=np.random.default_rng(21)
    for i in range(16): k=d.normal(0,1.25*(1+i*.16),3); v+=np.sin(D@k*1.9+d.uniform(0,6))/(1+i*.22)
    return v
def globe(R=46,cut_=False):
    n=300; u=np.linspace(0,TAU,2*n,endpoint=False); w=np.linspace(.001,math.pi-.001,n); D=np.stack([np.outer(np.sin(w),np.cos(u)),np.outer(np.sin(w),np.sin(u)),np.outer(np.cos(w),np.ones(2*n))],-1).reshape(-1,3); v=land(D); l=np.clip((v-.35)*6,0,1); ice=np.clip((np.abs(D[:,2])-.86)*14+v*.4,0,1)
    c=arr('#1c72d8')*(1-l)[:,None]+(arr('#3fae4a')*(1-np.clip(v-1.1,0,1))[:,None]+arr('#c9a85a')*np.clip(v-1.1,0,1)[:,None])*l[:,None]; c=c*(1-ice)[:,None]+arr('#f4faff')*ice[:,None]; m=2*n; F=[(i*m+j,(i+1)*m+j,(i+1)*m+(j+1)%m,i*m+(j+1)%m) for i in range(n-1) for j in range(m)]
    mesh(D*(1+l*.02+ice*.015)[:,None]*R,F,mat(attr=True,rough=.3,coat=.5,emc='#1c50b0',emit=.05,bump=('noise',.2,.2,.6)),c)
def earth(m='happy'):
    globe(); cl=mat('#ffffff',rough=.8,sss=.3); d=np.random.default_rng(6)
    for x,z,s in((-30,26,1),(27,-24,1.1),(-22,-31,.9),(33,14,.8)):
        y=-math.sqrt(max(1,48**2-x*x-z*z)); sculpt(union([(ell((x+q*6*s,y-1,z+(q%2)*2),(6*s,3,4*s)),3) for q in(-1,0,1)],3),.5,mat=cl)
    face(0,-46,6,2.2,m)
def eboom():
    d=np.random.default_rng(12); lava=mat('#ff7a1a',emc='#ff5a10',emit=2.6); ball((0,4,0),25,lava,seg=80); N=11; C=d.normal(0,1,(N,3)); C/=np.linalg.norm(C,axis=1)[:,None]
    n=200; u=np.linspace(0,TAU,2*n,endpoint=False); w=np.linspace(.001,math.pi-.001,n); D=np.stack([np.outer(np.sin(w),np.cos(u)),np.outer(np.sin(w),np.sin(u)),np.outer(np.cos(w),np.ones(2*n))],-1).reshape(-1,3); v=land(D); l=np.clip((v-.35)*6,0,1); col=arr('#1c72d8')*(1-l)[:,None]+arr('#3fae4a')*l[:,None]; own=np.argmax(D@C.T+.05*np.sin(D@np.array([9.,7,8]))[:,None]*C[:,0],1); m=2*n
    crust=mat('#5a2a18',rough=.9,emc='#ff4a10',emit=.35)
    for k in range(N):
        F=[(i*m+j,(i+1)*m+j,(i+1)*m+(j+1)%m,i*m+(j+1)%m) for i in range(n-1) for j in range(m)]; F=np.array(F); F=F[(own[F]==k).all(1)]
        if len(F)<9: continue
        ids,inv=np.unique(F,return_inverse=True); F2=inv.reshape(F.shape); off=C[k]*d.uniform(10,22); P=D[ids]*46+off; o=mesh(P,[tuple(f) for f in F2],mat(attr=True,rough=.4),col[ids]); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=9; s.offset=-1; o.data.materials.append(crust); s.material_offset=1; s.material_offset_rim=1
    for i in range(40): p=d.normal(0,1,3); p/=np.linalg.norm(p); ball(p*d.uniform(56,76)*np.array([1,.5,1]),d.uniform(.8,3),crust if i%3 else lava,seg=10)
def saturn():
    def c(d): z=d[:,2]*30; k=(np.floor(z/4.4)%2)[:,None]; return arr('#ff9ec4')*k+arr('#fff1f7')*(1-k)
    ball((0,0,0),30,mat(attr=True,rough=.35,coat=.6,sss=.2),c,seg=160)
    for r,h,q in((40,4.6,'#d0142e'),(49,3.2,'#ffffff'),(56,2.4,'#22a558')): tube(ring((0,0,0),r,r),1.6,mat(q,rough=.25,coat=.8),12,True); 
    move(list(bpy.data.objects),TR(rx=.32,ry=.3))
def bplanet(): ball((0,0,0),30,mat('#c81024',metal=.55,rough=.16,coat=1.),seg=128); lathe([(.01,38),(7,38),(7.6,29),(.01,29)][::-1],GOLD(),48); tube(ring((0,0,0),2,2),.1,GOLD(),6); tube([(4.2*math.cos(a),0,41+4.2*math.sin(a)) for a in np.linspace(0,TAU,30)],.8,GOLD(),10); [tube(ring((0,0,z),math.sqrt(900-z*z)+.3,math.sqrt(900-z*z)+.3),1.1,GOLD(),10,True) for z in(-9,9)]
def chunk():
    """all that is left of Mom's kitchen"""
    for i in range(7):
        for j in range(4): cube((-48+i*16,-18+j*13,-1.5),(15.6,12.6,3),mat('#ffffff' if (i+j)%2 else '#e23a52',rough=.15,coat=.8),.6)
    sculpt(union([(ell((-26,2,-12),(30,22,13)),8),(ell((14,2,-16),(38,22,17)),8),(ell((0,2,-30),(18,14,16)),8)],8),1.1,mat=mat('#6b4632',rough=.95,bump=[('noise',.3,.9,2),('noise',1.4,.5,.6)]))
    w=mat('#bfe8df',rough=.15,coat=1.); cube((42,8,32),(28,24,64),w,3); cube((42,-4.6,42.6),(26,1.4,41),w,1); cube((42,-4.6,11),(26,1.4,19),w,1); tube([(31,-6,32),(31,-8,34),(31,-8,52),(31,-6,54)],1.1,ST(),12); tube([(31,-6,6),(31,-8,8),(31,-8,16),(31,-6,18)],1.1,ST(),12)
    cube((45,-5.8,50),(9,.4,11),mat('#ffffff',rough=.7),.1); text('F',8,45,-6.2,47.4,mat('#d0142e'),.2); cube((36.4,-5.9,56),(3,.6,3),mat('#ffd23a'),.4)
def mcheese():
    P=[(-14,-7),(15,-10),(15,10),(-14,3)]; d=np.random.default_rng(4); a,b,c=np.array([-17.,0]),np.array([13.,-13]),np.array([13.,13])
    N=[(np.array([p[1]-q[1],q[0]-p[0]])/np.linalg.norm(p-q),p) for p,q in((b,a),(c,b),(a,c))]; H=[(-3,-8,4,3.6),(6,-11.5,-2,4.4),(8,-12,6.6,2.6),(-9,-4,-4,2.8),(2,-10,-7,2.2),(3,-2,9,3.4),(9,5,9,2.6),(-7,0,9,2)]
    def f(p):
        q=np.maximum(np.abs(p[...,2])-8.2,np.max([(p[...,0]-o[0])*n[0]+(p[...,1]-o[1])*n[1] for n,o in N],0))
        for x,y,z,r in H: q=np.maximum(q,-(np.linalg.norm(p-np.array([x,y,z]),axis=-1)-r))
        return q
    f.bb=(np.array([-18.,-14,-10]),np.array([15.,14,10])); sculpt(f,.35,mat=mat('#ffc93a',rough=.35,sss=.3,coat=.3,emc='#ffb020',emit=.12)); scene_rot(-.12)
