# Everything is modelled in game units: x right, z up, camera on the -y side.
import bpy, math, sys, os, numpy as np
from mathutils import Vector, Matrix, Euler
from skimage import measure
TAU=math.tau
rng=np.random.default_rng(3)
def hexc(h,a=1):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return tuple((v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4) for v in c)+(a,)
def arr(h): return np.array(hexc(h)[:3])
def reset(seed=3):
    global rng,_m
    bpy.ops.wm.read_factory_settings(use_empty=True); rng=np.random.default_rng(seed); _m={}
_m={}
# ---------- signed distance sculpting ----------
def ell(c,r,R=None):
    c=np.array(c,float); r=np.array(r,float)*np.ones(3)
    def f(p):
        q=p-c
        if R is not None: q=q@R
        k0=np.linalg.norm(q/r,axis=-1); k1=np.linalg.norm(q/(r*r),axis=-1)+1e-9
        return k0*(k0-1)/k1
    f.bb=(c-r.max(),c+r.max()); return f
def cap(a,b,ra,rb):
    a=np.array(a,float); b=np.array(b,float); d=b-a; L=d@d+1e-9
    def f(p):
        t=np.clip(((p-a)@d)/L,0,1); return np.linalg.norm(p-a-t[...,None]*d,axis=-1)-(ra+(rb-ra)*t)
    m=max(ra,rb); f.bb=(np.minimum(a,b)-m,np.maximum(a,b)+m); return f
def chain(pts,rs): return [cap(pts[i],pts[i+1],rs[i],rs[i+1]) for i in range(len(pts)-1)]
def smin(a,b,k): h=np.clip(.5+.5*(b-a)/k,0,1); return b+(a-b)*h-k*h*(1-h)
def union(parts,k=3):
    """parts: list of f or (f,k)"""
    ps=[p if isinstance(p,tuple) else (p,k) for p in parts]
    def f(p):
        d=ps[0][0](p)
        for g,kk in ps[1:]: d=smin(d,g(p),kk)
        return d
    f.bb=(np.min([g.bb[0] for g,_ in ps],0),np.max([g.bb[1] for g,_ in ps],0)); return f
def sculpt(f,res=.7,name='s',col=None,mat=None,attrs=None,smooth=True):
    lo,hi=f.bb[0]-2,f.bb[1]+2; n=np.maximum(8,((hi-lo)/res).astype(int))
    ax=[np.linspace(lo[i],hi[i],n[i]) for i in range(3)]
    P=np.stack(np.meshgrid(*ax,indexing='ij'),-1); D=np.empty(n)
    for i in range(0,n[0],16): D[i:i+16]=f(P[i:i+16])
    v,fa,_,_=measure.marching_cubes(D,0,spacing=tuple((hi-lo)/(n-1)))
    return mesh(v+lo,fa,mat,col,attrs,name,smooth)
def mesh(v,f,mat=None,col=None,attrs=None,name='m',smooth=True,uv=None):
    v=np.asarray(v,float); me=bpy.data.meshes.new(name); me.from_pydata(v.tolist(),[],[list(map(int,q)) for q in f]); me.update()
    ob=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(ob)
    if smooth: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    def put(n,c):
        c=c(v) if callable(c) else c; a=me.attributes.new(n,'FLOAT_COLOR','POINT'); q=np.ones((len(v),4)); q[:,:3]=c if np.ndim(c)>1 else np.array(c)[...,None]; a.data.foreach_set('color',q.ravel())
    if col is not None: put('Col',col)
    for n,c in (attrs or {}).items(): put(n,c)
    if uv is not None:
        l=me.uv_layers.new(name='UV'); l.data.foreach_set('uv',np.asarray(uv,float).ravel())
    if mat: me.materials.append(mat)
    return ob
def pts(ob):
    n=len(ob.data.vertices); a=np.empty(n*3); ob.data.vertices.foreach_get('co',a); return a.reshape(-1,3)
def move(ob,M):
    for o in (ob if isinstance(ob,(list,tuple)) else [ob]): o.matrix_world=M@o.matrix_world
    return ob
def TR(x=0,y=0,z=0,rz=0,ry=0,rx=0,s=1): return Matrix.Translation((x,y,z))@Euler((rx,ry,rz)).to_matrix().to_4x4()@Matrix.Scale(s,4)
def surf(f,x,z,y0=-40,sgn=1):
    """march in +y until the surface"""
    y=y0
    for _ in range(200):
        d=float(f(np.array([[x,y*sgn,z]]))[0])
        if d<.02: break
        y+=max(d*.8,.02)
        if y>40: break
    return y*sgn
# ---------- primitives ----------
def ball(c,r,mat,col=None,seg=40):
    r=np.array(r,float)*np.ones(3); u=np.linspace(0,TAU,seg,endpoint=False); w=np.linspace(0,math.pi,seg//2+1)
    d=np.array([[math.sin(b)*math.cos(a),math.sin(b)*math.sin(a),math.cos(b)] for b in w for a in u]); m=len(u)
    F=[(i*m+j,(i+1)*m+j,(i+1)*m+(j+1)%m,i*m+(j+1)%m) for i in range(len(w)-1) for j in range(m)]
    return mesh(d*r+np.array(c),F,mat,col(d) if callable(col) else col)
def smoothpath(P,n=60,closed=False):
    """Catmull-Rom through P"""
    P=np.array(P,float); m=len(P); out=[]
    segs=m if closed else m-1
    g=(lambda i:P[i%m]) if closed else (lambda i:P[min(max(i,0),m-1)])
    for t in np.linspace(0,segs,n,endpoint=not closed):
        i=min(int(t),segs-1); u=t-i; a,b,c,d=g(i-1),g(i),g(i+1),g(i+2)
        out.append(.5*((2*b)+(-a+c)*u+(2*a-5*b+4*c-d)*u*u+(-a+3*b-3*c+d)*u**3))
    return np.array(out)
def tube(P,r,mat,seg=16,closed=False,col=None,bump=None,capd=True):
    """r: number or array; bump(u_len,angle)->dr; col(len,ang)->Nx3"""
    P=np.asarray(P,float); n=len(P); r=np.ones(n)*r
    T=(np.roll(P,-1,0)-np.roll(P,1,0)) if closed else np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]+1e-9
    L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))])
    N=np.zeros_like(P); a=np.array([0,-1,0.]); 
    if abs(T[0]@a)>.9: a=np.array([0,0,1.])
    N[0]=a-T[0]*(a@T[0]); N[0]/=np.linalg.norm(N[0])
    for i in range(1,n): v=N[i-1]-T[i]*(N[i-1]@T[i]); N[i]=v/np.linalg.norm(v)
    Bn=np.cross(T,N); A=np.linspace(0,TAU,seg,endpoint=False); LL,AA=np.meshgrid(L,A,indexing='ij')
    R=r[:,None]+(bump(LL,AA) if bump else 0)*np.ones_like(LL)
    V=(P[:,None]+N[:,None]*(np.cos(AA)*R)[...,None]+Bn[:,None]*(np.sin(AA)*R)[...,None]).reshape(-1,3)
    F=[(i*seg+j,((i+1)%n)*seg+j,((i+1)%n)*seg+(j+1)%seg,i*seg+(j+1)%seg) for i in range(n if closed else n-1) for j in range(seg)]
    C=col(LL,AA).reshape(-1,3) if col else None
    if not closed and capd:
        V=np.vstack([V,P[0]-T[0]*r[0]*.5,P[-1]+T[-1]*r[-1]*.5]); k=n*seg
        F+=[(k,j,(j+1)%seg) for j in range(seg)]+[(k+1,(n-1)*seg+(j+1)%seg,(n-1)*seg+j) for j in range(seg)]
        if C is not None: C=np.vstack([C,C[0],C[-1]])
    F=[tuple(reversed(f)) for f in F]
    return mesh(V,F,mat,C)
def ring(c,rx,ry,tilt=0,n=120,wob=0):
    a=np.linspace(0,TAU,n,endpoint=False); p=np.stack([np.cos(a)*rx,np.sin(a)*ry,np.sin(a*2)*wob],1)
    R=np.array(Euler((0,tilt,0)).to_matrix()); return p@R.T+np.array(c)
def lathe(prof,mat,seg=96,c=(0,0,0),col=None):
    prof=np.array(prof,float); A=np.linspace(0,TAU,seg,endpoint=False); n=len(prof)
    V=np.array([[r*math.cos(a),r*math.sin(a),z] for r,z in prof for a in A])+np.array(c)
    F=[(i*seg+j,i*seg+(j+1)%seg,(i+1)*seg+(j+1)%seg,(i+1)*seg+j) for i in range(n-1) for j in range(seg)]
    return mesh(V,F,mat,col)
def slab(poly,y0,y1,mat,bev=.6,seg=3,col=None):
    """extrude an x,z polygon between two depths, with bevelled edges"""
    n=len(poly); V=[(a,y0,b) for a,b in poly]+[(a,y1,b) for a,b in poly]
    ar=sum(poly[i][0]*poly[(i+1)%n][1]-poly[(i+1)%n][0]*poly[i][1] for i in range(n))
    F=[list(range(n)),list(range(2*n-1,n-1,-1))]+[[i,i+n,(i+1)%n+n,(i+1)%n] for i in range(n)]
    if ar<0: F=[f[::-1] for f in F]
    ob=mesh(V,F,mat,None,smooth=True)
    if bev: m=ob.modifiers.new('b','BEVEL'); m.width=bev; m.segments=seg; m.limit_method='ANGLE'; m.angle_limit=.6; m.harden_normals=True
    return ob
def cube(c,s,mat,bev=.5): 
    x,y,z=c; a,b,h=[v/2 for v in s]; return slab([(x-a,z-h),(x+a,z-h),(x+a,z+h),(x-a,z+h)],y-b,y+b,mat,bev)
# ---------- hair, needles, fuzz ----------
def strands(roots,dirs,length,rad,mat,bend=None,k=5,cols=None,jit=.25,curl=0):
    n=len(roots); 
    if not n: return
    length=np.ones(n)*length*rng.uniform(.6,1.15,n); d=dirs+rng.normal(0,jit,(n,3)); d/=np.linalg.norm(d,axis=1)[:,None]+1e-9
    t=np.linspace(0,1,k); b=np.zeros((n,3)) if bend is None else np.broadcast_to(bend,(n,3))
    ph=rng.uniform(0,TAU,n); cv=rng.normal(0,1,(n,3))
    P=roots[:,None]+d[:,None]*(length[:,None]*t)[...,None]+b[:,None]*(length[:,None]*t*t)[...,None]
    if curl: P=P+cv[:,None]*(np.sin(t[None]*7+ph[:,None])*t*curl*length[:,None])[...,None]
    h=bpy.data.hair_curves.new('h'); h.add_curves([k]*n)
    h.attributes['position'].data.foreach_set('vector',P.astype(np.float32).ravel())
    ra=h.attributes.get('radius') or h.attributes.new('radius','FLOAT','POINT')
    ra.data.foreach_set('value',(np.ones((n,1))*rad*(1-.82*t**1.6)[None]).astype(np.float32).ravel())
    if cols is not None:
        c=np.ones((n,4),np.float32); c[:,:3]=cols; a=h.attributes.new('Col','FLOAT_COLOR','CURVE'); a.data.foreach_set('color',c.ravel())
    h.materials.append(mat); ob=bpy.data.objects.new('hair',h); bpy.context.scene.collection.objects.link(ob); return ob
def sample(ob,n):
    """random points and normals on a mesh object (in its own space)"""
    me=ob.data; me.calc_loop_triangles(); m=len(me.loop_triangles); T=np.empty(m*3,int); me.loop_triangles.foreach_get('vertices',T); T=T.reshape(-1,3); V=pts(ob)
    a,b,c=V[T[:,0]],V[T[:,1]],V[T[:,2]]; N=np.cross(b-a,c-a); A=np.linalg.norm(N,axis=1); i=rng.choice(m,n,p=A/A.sum())
    u,w=rng.random(n),rng.random(n); s=u+w>1; u[s],w[s]=1-u[s],1-w[s]
    return a[i]+(b-a)[i]*u[:,None]+(c-a)[i]*w[:,None], N[i]/(A[i][:,None]+1e-9)
def fur(ob,n,length,cols,flow=None,lift=.45,rad=.13,keep=None,bend=(0,0,-.25),mat=None,jit=.18,curl=.03,k=5):
    """flow(p)->direction hairs are combed. cols: list of hex, or function p->Nx3"""
    p,nn=sample(ob,n)
    if keep is not None: m=keep(p,nn); p,nn=p[m],nn[m]
    if flow is None: d=nn
    else:
        g=np.broadcast_to(np.array(flow(p) if callable(flow) else flow,float),p.shape).copy(); g-=nn*(g*nn).sum(1)[:,None]; g/=np.linalg.norm(g,axis=1)[:,None]+1e-6; d=g*(1-lift)+nn*lift
    c=cols(p) if callable(cols) else np.array([arr(h) for h in cols])[rng.integers(0,len(cols),len(p))]
    c=c*rng.uniform(.82,1.15,(len(p),1)); L=length(p) if callable(length) else length
    o=strands(p-nn*.1,d,L,rad,mat or hairm(),np.array(bend),k,c,jit,curl)
    if o: o.matrix_world=ob.matrix_world.copy()
    return o
# ---------- materials ----------
def nodes(name):
    m=bpy.data.materials.new(name); m.use_nodes=True; t=m.node_tree; b=next(n for n in t.nodes if n.type=='BSDF_PRINCIPLED'); return m,t,b
def setp(b,**k):
    N=dict(rough='Roughness',metal='Metallic',coat='Coat Weight',coatr='Coat Roughness',sss='Subsurface Weight',sheen='Sheen Weight',spec='Specular IOR Level',trans='Transmission Weight',ior='IOR',emit='Emission Strength',film='Thin Film Thickness')
    for a,v in k.items():
        if N[a] in b.inputs: b.inputs[N[a]].default_value=v
def mat(c='#ffffff',name=None,bump=None,attr=False,emc=None,sssr=2.,var=0,varscale=.3,**k):
    """bump: (kind, scale, strength, distance)"""
    key=(c,str(bump),attr,emc,var,varscale,str(sorted(k.items())))
    if key in _m: return _m[key]
    m,t,b=nodes(name or 'm'); L=t.links; k.setdefault('rough',.5); setp(b,**k)
    src=None
    if attr: a=t.nodes.new('ShaderNodeAttribute'); a.attribute_name='Col'; src=a.outputs['Color']
    else: b.inputs['Base Color'].default_value=hexc(c)
    co=t.nodes.new('ShaderNodeTexCoord').outputs['Object']
    if var:
        nz=t.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=varscale; nz.inputs['Detail'].default_value=6; L.new(co,nz.inputs['Vector'])
        hs=t.nodes.new('ShaderNodeHueSaturation'); mr=t.nodes.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value=.3; mr.inputs['From Max'].default_value=.7; mr.inputs['To Min'].default_value=1-var; mr.inputs['To Max'].default_value=1+var
        L.new(nz.outputs[0],mr.inputs['Value']); L.new(mr.outputs[0],hs.inputs['Value'])
        if src: L.new(src,hs.inputs['Color'])
        else: hs.inputs['Color'].default_value=hexc(c)
        src=hs.outputs[0]
    if src: L.new(src,b.inputs['Base Color'])
    if emc=='self': L.new(src,b.inputs['Emission Color'])
    elif emc: b.inputs['Emission Color'].default_value=hexc(emc)
    if k.get('sss'): b.inputs['Subsurface Radius'].default_value=(1,.55,.4); b.inputs['Subsurface Scale'].default_value=sssr
    if k.get('film'): b.inputs['Thin Film IOR'].default_value=1.4
    if bump:
        h=None
        for kind,sc,st,di in (bump if isinstance(bump,list) else [bump]):
            if kind=='noise': n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Detail'].default_value=8; n.inputs['Scale'].default_value=sc; out=n.outputs[0]
            elif kind=='cells': n=t.nodes.new('ShaderNodeTexVoronoi'); n.inputs['Scale'].default_value=sc; out=n.outputs['Distance']
            elif kind=='weave':
                w=[]
                for ax in 'XZ': q=t.nodes.new('ShaderNodeTexWave'); q.bands_direction=ax; q.inputs['Scale'].default_value=sc; q.inputs['Distortion'].default_value=.8; L.new(co,q.inputs['Vector']); w.append(q)
                n=t.nodes.new('ShaderNodeMath'); n.operation='MAXIMUM'; L.new(w[0].outputs[1],n.inputs[0]); L.new(w[1].outputs[1],n.inputs[1]); out=n.outputs[0]
            elif kind=='wood': n=t.nodes.new('ShaderNodeTexWave'); n.bands_direction='X'; n.inputs['Scale'].default_value=sc; n.inputs['Distortion'].default_value=6; n.inputs['Detail'].default_value=4; out=n.outputs[1]
            if kind!='weave': L.new(co,n.inputs['Vector'])
            bp=t.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=st; bp.inputs['Distance'].default_value=di; L.new(out,bp.inputs['Height'])
            if h: L.new(h,bp.inputs['Normal'])
            h=bp.outputs[0]
        L.new(h,b.inputs['Normal'])
    _m[key]=m; return m
def hairm(rough=.5,spec=.4,sheen=.05):
    return mat(attr=True,rough=rough,spec=spec,sheen=sheen)
WHAIR=lambda:mat(attr=True,rough=.55,spec=.3,emc='self',emit=.2)
GOLD=lambda:mat('#f3b43a',metal=1.,rough=.2,bump=('noise',.9,.08,.2))
def imgmat(img,**k):
    m,t,b=nodes('img'); setp(b,**k); n=t.nodes.new('ShaderNodeTexImage'); n.image=img; t.links.new(n.outputs[0],b.inputs['Base Color']); return m
# ---------- lighting and rendering ----------
def world(low=False):
    """painted sky: warm soft key upper left, cool fill, bright rim behind"""
    w=bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; t=w.node_tree; L=t.links; bg=next(n for n in t.nodes if n.type=='BACKGROUND')
    g=t.nodes.new('ShaderNodeNewGeometry').outputs['Incoming']; tot=None
    def blob(d,size,col,st):
        nonlocal tot
        d=-Vector(d).normalized(); dp=t.nodes.new('ShaderNodeVectorMath'); dp.operation='DOT_PRODUCT'; L.new(g,dp.inputs[0]); dp.inputs[1].default_value=d
        mr=t.nodes.new('ShaderNodeMapRange'); mr.interpolation_type='SMOOTHSTEP'; mr.inputs['From Min'].default_value=math.cos(size); mr.inputs['From Max'].default_value=math.cos(size*.55); L.new(dp.outputs['Value'],mr.inputs['Value'])
        mx=t.nodes.new('ShaderNodeVectorMath'); mx.operation='SCALE'; mx.inputs[0].default_value=[c*st for c in hexc(col)[:3]]; L.new(mr.outputs[0],mx.inputs['Scale'])
        if tot: a=t.nodes.new('ShaderNodeVectorMath'); a.operation='ADD'; L.new(tot,a.inputs[0]); L.new(mx.outputs[0],a.inputs[1]); tot=a.outputs[0]
        else: tot=mx.outputs[0]
    blob((0,0,1),3.2,'#8fbbe6',.27); blob((0,0,-1),1.9,'#bcd2ea',.2)
    blob((-.75,-.75,.8),.55,'#fff1dc',4.2 if not low else .8); blob((.95,-.6,.35),.42,'#bfe0ff',2.2); blob((.6,.9,.7),.6,'#e8f3ff',4.2); blob((-.9,.6,.4),.35,'#ffd9b0',3)
    L.new(tot,bg.inputs['Color'])
    s=bpy.data.lights.new('sun','SUN'); s.energy=1.75 if not low else 2.5; s.angle=.16; s.color=(1,.93,.82); o=bpy.data.objects.new('sun',s); o.rotation_euler=(math.radians(42 if not low else 71),0,math.radians(-38 if not low else -64)); bpy.context.scene.collection.objects.link(o)
OUT="out/"
def render(name,l,t,r,b,q=4,spp=40,pitch=9,out=OUT,expo=-.22,low=False):
    """l,t,r,b are the same y-down bounds the game uses"""
    sc=bpy.context.scene; world(low)
    cam=bpy.data.cameras.new('c'); cam.type='ORTHO'; co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); sc.camera=co
    p=math.radians(pitch); R=Euler((math.pi/2-p,0,0)).to_matrix(); d=R@Vector((0,0,1)); up=R@Vector((0,1,0))
    w,h=r-l,b-t; co.rotation_euler=(math.pi/2-p,0,0); co.location=d*600+Vector(((l+r)/2,0,0))+up*(-(t+b)/2); cam.clip_end=3000; cam.clip_start=1; cam.ortho_scale=max(w,h); cam.sensor_fit='AUTO'
    rd=sc.render; rd.engine='CYCLES'; rd.resolution_x=round(w*q); rd.resolution_y=round(h*q); rd.resolution_percentage=100; rd.film_transparent=True
    rd.image_settings.file_format='PNG'; rd.image_settings.color_mode='RGBA'; rd.filepath=out+name+'.png'
    c=sc.cycles; c.samples=spp; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=6; c.transparent_max_bounces=8; c.use_adaptive_sampling=True; c.adaptive_threshold=.03; c.pixel_filter_type='BLACKMAN_HARRIS'
    try: sc.cycles_curves.shape='RIBBONS'
    except Exception: pass
    sc.view_settings.view_transform='AgX' if False else 'Standard'; sc.view_settings.exposure=expo
    bpy.ops.render.render(write_still=True); print('done',name,flush=True)
    import json; f=out+name+'.json'; json.dump([l,t,r,b,q],open(f,'w'))
# ---------- shared pieces ----------
RED='#c9142b'
def knit(P,r,c,closed=False,flat=1):
    a,b=arr(c),arr(c)*.55
    n=int(r*9)
    def bp(L,A): return r*.13*np.abs(np.sin(L*2.6/ max(r,1.5)*1.6+np.abs(((A*n/TAU)%1)-.5)*3.2))-r*.1*(np.abs(((A*n/TAU)%1)-.5)>.42)
    def cl(L,A): k=np.clip((bp(L,A)/r+.1)/.23,0,1)[...,None]; return b+(a-b)*k
    o=tube(P,r,mat(attr=True,rough=.85,sheen=.12),seg=48,closed=closed,col=cl,bump=bp); fur(o,int(300*r),r*.3,[c],None,1,.03,curl=.2); return o
def fluff(f,n,length,res=.8,col=('#ffffff','#f3f7ff','#e4ebf6'),rad=.11):
    o=sculpt(f,res,mat=mat('#eef3fb',rough=.9,sss=.3)); h=fur(o,n,length,list(col),None,1,rad,mat=WHAIR(),jit=.45,curl=.13,bend=(0,0,-.1),k=6); return [o,h]
def hat(M=None):
    """trim centred on the origin, tail falls to -x"""
    b=set(bpy.data.objects)
    cone=union([cap((0,0,1),(1,0,12),13.6,10)]+chain([(1,0,12),(0,0,20),(-6,0,25),(-15,-1,22.5),(-23,-2,12),(-26,-3,4)],[10,7.4,6.2,5.4,3.9,2.8]),2.5)
    w=lambda p:cone(p)+.45*np.sin(p[...,0]*.55+p[...,2]*.9)*np.clip((p[...,2]-6)/8,0,1)*.8
    w.bb=cone.bb; o=sculpt(w,.6,mat=mat(RED,rough=.85,sheen=.12,bump=('noise',2.2,.35,.25))); fur(o,7000,.8,[RED,'#d42a3d','#8f0c1d'],(-.3,0,-1),.5,.05)
    a=np.linspace(0,TAU,25); tr=union([cap((14.4*math.cos(p),12.6*math.sin(p),.6+.5*math.sin(p*5)),(14.4*math.cos(q),12.6*math.sin(q),.6+.5*math.sin(q*5)),4.1,4.1) for p,q in zip(a,a[1:])],1.5); fluff(tr,15000,3.0)
    fluff(ell((-26,-3,1.5),5.2),5000,3.1)
    new=[x for x in bpy.data.objects if x not in b]
    move(new,(M or Matrix())@Matrix.Diagonal((1,1,.84,1)))
    return new
def bow(M,c,k=1,loops=((.35,1),(math.pi-.35,1),(1.25,.8),(math.pi-1.25,.8)),tails=True,w=3.4):
    """satin ribbon bow standing up from the origin; loops=(angle in the picture plane, size)"""
    ob=[]; mt=mat(c,rough=.28,coat=.4,coatr=.2,sheen=.3,spec=.6)
    def strip(P,W,wd=(0,1,0)):
        wd=np.array(wd,float)
        V=[];n=len(P)
        for i,p in enumerate(P):
            for s in np.linspace(-1,1,7): V.append(p+wd*W[i]*s+np.array([0,0,-.35*s*s*W[i]*.5]))
        F=[(i*7+j,i*7+j+1,(i+1)*7+j+1,(i+1)*7+j) for i in range(n-1) for j in range(6)]
        o=mesh(V,F,mt); so=o.modifiers.new('s','SOLIDIFY'); so.thickness=.28; return o
    for an,s in loops:
        t=np.linspace(0,1,40); L=13*s*np.sin(t*math.pi)**.75; H=4.2*s*np.sin(t*TAU)
        d=np.array([math.cos(an),0,math.sin(an)]); u=np.array([-math.sin(an),0,math.cos(an)]); P=d*L[:,None]+u*H[:,None]
        o=strip(P,.9+(w-.9)*np.sin(t*math.pi)**.6,np.array([0,-.62,0])+u*.78*(1 if s==1 else 1)); o.matrix_world=Matrix.Rotation(rng.uniform(-.35,.35),4,'Z'); ob.append(o)
    if tails:
        for s in(-1,1): t=np.linspace(0,1,20)[:,None]; ob.append(strip(np.array([s*12,-1.5,-9.5])*t+np.array([0,-3*1,2.2])*np.sin(t*math.pi)*1.2,np.linspace(1,w*.8,20),(.85,0,s*-.3)))
    ob.append(ball((0,-.6,.4),(2.6,3,2.4),mt)); return move(ob,M@Matrix.Scale(k,4))
def snowblob(c,r,res=.5,n=6):
    c=np.array(c,float); r=np.array(r,float)*np.ones(3)
    f=union([ell(c+rng.uniform(-.55,.55,3)*r*np.array([1,1,.3]),r*rng.uniform(.5,.85)) for _ in range(n)],r.min()*.6)
    return sculpt(f,res,mat=SNOW())
SNOW=lambda:mat('#dfe8f5',rough=.55,sss=.3,sssr=2,spec=.35,bump=[('noise',1.1,.35,.5),('noise',5,.4,.18)])
