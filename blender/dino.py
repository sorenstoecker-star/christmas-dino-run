from lib import *
SK=mat
def skin():
    m,t,b=nodes('skin'); L=t.links; setp(b,rough=.36,coat=.7,coatr=.2,spec=.6,sss=.06,film=0.)
    b.inputs['Subsurface Scale'].default_value=1.5
    co=t.nodes.new('ShaderNodeTexCoord').outputs['Object']; at=t.nodes.new('ShaderNodeAttribute'); at.attribute_name='Col'; mk=t.nodes.new('ShaderNodeAttribute'); mk.attribute_name='belly'
    def vor(s,f):
        v=t.nodes.new('ShaderNodeTexVoronoi'); v.feature=f; v.inputs['Scale'].default_value=s; v.inputs['Randomness'].default_value=.55; L.new(co,v.inputs['Vector']); return v
    e=vor(.42,'DISTANCE_TO_EDGE'); c=vor(.42,'F1')
    mr=t.nodes.new('ShaderNodeMapRange'); mr.inputs['From Max'].default_value=.16; L.new(e.outputs[0],mr.inputs['Value'])
    # domed scales: high in the middle, creased at the edges
    dm=t.nodes.new('ShaderNodeMapRange'); dm.interpolation_type='SMOOTHSTEP'; dm.inputs['From Max'].default_value=.42; L.new(e.outputs[0],dm.inputs['Value'])
    inv=t.nodes.new('ShaderNodeMath'); inv.operation='SUBTRACT'; inv.inputs[0].default_value=1; L.new(mk.outputs['Fac'],inv.inputs[1]); st=t.nodes.new('ShaderNodeMath'); st.operation='MULTIPLY'; st.inputs[1].default_value=.95; L.new(inv.outputs[0],st.inputs[0])
    bp=t.nodes.new('ShaderNodeBump'); bp.inputs['Distance'].default_value=.5; L.new(st.outputs[0],bp.inputs['Strength']); L.new(dm.outputs[0],bp.inputs['Height'])
    sv=t.nodes.new('ShaderNodeSeparateColor'); L.new(c.outputs['Color'],sv.inputs[0]); vv=t.nodes.new('ShaderNodeMapRange'); vv.inputs['To Min'].default_value=.72; vv.inputs['To Max'].default_value=1.25; L.new(sv.outputs[0],vv.inputs['Value'])
    hs=t.nodes.new('ShaderNodeHueSaturation'); L.new(at.outputs['Color'],hs.inputs['Color']); L.new(vv.outputs[0],hs.inputs['Value'])
    cr=t.nodes.new('ShaderNodeMix'); cr.data_type='RGBA'; cr.inputs['B'].default_value=(1,1,1,1) if False else (0,0,0,1)
    dk=t.nodes.new('ShaderNodeMix'); dk.data_type='RGBA'; dk.blend_type='MULTIPLY'; dk.inputs[0].default_value=1; ra=t.nodes.new('ShaderNodeMapRange'); ra.inputs['To Min'].default_value=.38; L.new(mr.outputs[0],ra.inputs['Value'])
    cc=t.nodes.new('ShaderNodeCombineColor'); [L.new(ra.outputs[0],cc.inputs[i]) for i in range(3)]; L.new(hs.outputs[0],dk.inputs[6]); L.new(cc.outputs[0],dk.inputs[7])
    fx=t.nodes.new('ShaderNodeMix'); fx.data_type='RGBA'; L.new(mk.outputs['Fac'],fx.inputs[0]); L.new(dk.outputs[2],fx.inputs[6]); L.new(at.outputs['Color'],fx.inputs[7]); L.new(fx.outputs[2],b.inputs['Base Color'])
    t.nodes.remove(cr); L.new(bp.outputs[0],b.inputs['Normal']); L.new(bp.outputs[0],b.inputs['Coat Normal']); return m
def eye(c,r,look=(.75,-.66,.05),state='open',mt=None,iris=('#7a3d08','#f2a92c')):
    d=np.array(look,float); d/=np.linalg.norm(d); i0,i1=arr(iris[0]),arr(iris[1])
    def col(v):
        a=np.arccos(np.clip(v@d,-1,1)); o=np.ones((len(v),3))*arr('#fbfaf4'); up=np.array([0,0,1.])-d*d[2]; sd=np.cross(d,up); th=np.arctan2(v@up,v@sd)
        k=np.clip((a-.32)/.36,0,1)[:,None]*(.8+.2*np.sin(th*23))[:,None]; m=a<.72; o[m]=(i1+(i0-i1)*k**1.6)[m]; o[(a>.66)&(a<.74)]=i0*.35; o[a<.36]=.004; return o
    if state=='shut': ball(c,r*1.07,mt[0],lambda v:np.ones((len(v),3))*mt[1]); return
    ball(c,r,mat(attr=True,rough=.05,coat=1.,coatr=.02,spec=.8),col,seg=160)
    if state=='dead':
        s=np.array([.97,-.24,0]); 
        p=np.array(c)+np.array([.25,-.97,.1])*r*1.02
        for q in(-1,1): tube(smoothpath([p+(s*-.62+np.array([0,0,-q*.62]))*r,p+np.array([0,-.5,0]),p+(s*.62+np.array([0,0,q*.62]))*r],16),.95,mat('#15242c',rough=.3,coat=.6))
def dino(pose='run',ph=0,duck=False,look='open',beard=False,hatted=True,yaw=-.3,outfit=None,flex=None,fat=False,cheeks=False):
    """same proportions as the drawn one: hips at 27, head at 53, faces +x"""
    s1,s2=math.sin(ph)*9,math.sin(ph+math.pi)*9
    if pose=='jump': s1,s2=-7,9
    if pose=='idle': s1,s2=0,0
    dz=-13 if duck else 0; hx,hz=(27,34) if duck else (9,53); w=math.sin(ph/1)*2.5 if pose=='run' else 1
    # fat: 1 is round as a ball, in between is in between, -1 is skin and bones
    F=float(fat); thin=F<0; F=max(F,0.); fat=F>0; L=lambda a,b:a+(b-a)*F
    if fat: hz=L(53,71)
    P=[(ell((-2,0,27+dz*.55),(19,14.5,16.5)),4)]
    if fat: P=[(ell((L(-2,0),0,L(27,34)),(L(19,31),L(14.5,30),L(16.5,29))),4)]
    if thin: P=[(ell((-3,0,25),(10.5,8.6,11)),4)]
    nk=(16,0,30) if duck else (6,0,L(43,60))
    P+=[(cap((3,0,31+dz*.55),nk,13 if not thin else 7,9.3 if not thin else 5.6),6),(cap(nk,(hx,0,hz-2),9.3 if not thin else 5.6,10.5 if not thin else 8),5),(ell((hx,0,hz+.5),(14.2,12.6,12.6)),3),(cap((hx+5,0,hz-3.4),(hx+16.5,0,hz-4.2),9.2,7.7),4.5),(ell((hx+20,3.2,hz+1),2.3),2.5),(ell((hx+20,-3.2,hz+1),2.3),2.5)]
    for s in(-1,1): P.append((ell((hx+4.5,s*9.3,hz+6),(6.3,3.6,6.3)),2.5))
    P+=[(g,6) for g in chain([(-10,0,25+dz*.5),(-24,0,21+dz*.4),(-37,w,24+dz*.3),(-48,w*2,33+dz*.3)],[12,8.4,4.6,1.4])]
    if cheeks: P+=[(ell((hx+11,s*9.5,hz-5.5),(8.6,7.6,7.4)),3) for s in(-1,1)]
    legs=[]
    for a,o,y in((-8,s1,8),(5,s2,-8)):
        up=max(0,o)*.62; top=(a,y*.9,19+dz*.55); kn=(a+o*.62+2,y,10.5+up+dz*.2); an=(a+o-1.5,y,4.8+up)
        legs+=[(cap(top,kn,8.3,5.8),4),(cap(kn,an,5.8,4.3),2.5),(cap(an,(a+o+6,y,3.6+up),4.3,4),2.5)]
    P+=legs
    arms=[]
    for y in(-1,1):
        sh=(15,y*11,24) if duck else (9,y*12,32); el_=(sh[0]+5,y*14,sh[2]-6); ha=(sh[0]+11.5,y*13,sh[2]-4+(math.sin(ph*1+y)*1.2 if pose=='run' else 0))
        if fat: sh=(L(9,8),y*L(12,25),L(32,42)); el_=(L(14,12),y*L(17,35),L(28,45)); ha=(L(20,14),y*L(19,43),L(30,49))
        if thin: sh=(5,y*8,32); el_=(9,y*10,24); ha=(16,y*9,25)
        if flex=='hold': el_=(sh[0]+8,y*15,sh[2]-3); ha=(sh[0]+20,y*11,sh[2]+1)
        if flex=='up': el_=(sh[0]+1,y*20,sh[2]+1); ha=(sh[0]+3,y*19,sh[2]+11)
        if flex=='in': el_=(sh[0]+7,y*13,sh[2]-5); ha=(sh[0]+11,y*4,sh[2]+1)
        arms.append((sh,el_,ha)); P+=[(cap(sh,el_,4.6,3.5),2.5),(cap(el_,ha,3.5,2.9),2)]
    body=union(P)
    def mz(p): return hz-8.2+((p[...,0]-hx-15)/9)**2*2.4
    def f(p):
        d=body(p); g=np.maximum(np.maximum(np.abs(p[...,2]-mz(p))-.5,-(d+2.2)),hx+5.5-p[...,0]); return np.maximum(d,-g)
    f.bb=body.bb
    G1,G2,BL,BD=arr('#2fae4c'),arr('#0f6a34'),arr('#e6f3b4'),arr('#a9c777')
    bc=np.array([14 if duck else 11.5,0,23+dz*.4]); br=np.array([14,15,16 if not duck else 11])
    def belly(v):
        k=1-np.linalg.norm((v-bc)/br,axis=1); a=np.clip(k*5,0,1); a=a*(v[:,2]<(30 if duck else 41))
        tl=np.clip((-(v[:,2]-np.interp(-v[:,0],[0,10,24,37,48],[14,15,15,20.5,32.4])-dz*.4)-.3)*.9,0,1)*(v[:,0]<-8)*(v[:,0]>-46)*(np.abs(v[:,1])<6)*(v[:,2]>12.5)
        ft=0
        return np.clip(a+tl,0,1)
    def col(v):
        h=np.clip((v[:,2]-10)/50,0,1)[:,None]; c=G2+(G1-G2)*(.45+.55*h); st=np.clip(np.sin(v[:,0]*.33+np.abs(v[:,1])*.12)*2-1,0,1)[:,None]*(v[:,2]>30+dz*.5)[:,None]*(np.abs(v[:,1])<13)[:,None]; c=c*(1-st*.38)
        b=belly(v)[:,None]; band=(np.abs(((v[:,2]+v[:,0]*.22)/3.4)%1-.5)>.4)[:,None]; c=c*(1-b)+(np.where(band,BD,BL))*b
        d=body(v); gr=(d<-.35)&(v[:,0]>hx+5)&(np.abs(v[:,2]-mz(v))<1.1); c[gr]=arr('#3a0f14'); return c
    sk=skin(); ob=sculpt(f,.55,'body',col,sk,{'belly':lambda v:np.clip(belly(v)+((body(v)<-.35)&(v[:,0]>hx+5)),0,1)})
    ivory=mat('#fff3d6',rough=.22,coat=.6,sss=.2); 
    # teeth, claws, spikes
    for tx in(hx+13,hx+18.5):
        for s in(-1,1):
            z=float(mz(np.array([[tx,0,0.]]))[0]); y=surf(body,tx,z-.2,sgn=-s if False else 1) if s==-1 else -surf(body,tx,z-.2); y=y*.93
            sculpt(cap((tx,y,z+.2),(tx+.2,y,z-2.7),1.05,.12),.22,mat=ivory)
    for a,o,y in((-8,s1,8),(5,s2,-8)):
        up=max(0,o)*.62
        for i in(-1,0,1): sculpt(cap((a+o+8.2-abs(i),y+i*2.6,3.3+up),(a+o+12-abs(i)*1.3,y+i*3.3,2+up),1.35,.25),.3,mat=ivory)
    for sh,e,h in arms:
        for i in(-1,0,1): sculpt(cap((h[0]+1.6,h[1]+i*1.2,h[2]+i*.8),(h[0]+4.8,h[1]+i*1.6,h[2]-.8+i*1),.8,.15),.25,mat=ivory)
    sp=mat('#ff9d1f',rough=.25,coat=.9,sss=.25,sssr=1.5,bump=('noise',.8,.3,.4))
    line=[(-3,46,1.15),(-10,41.5,1.25),(-17.5,35.5,1.15),(-25,30.6,.95),(-32.5,28.6,.75),(-39.5,30.5,.52)]
    if duck: line=[(4,31.5,1),(-5,34,1.2),(-13,31,1.15),(-21,26,1),(-29,23,.8),(-37,24,.6)]
    if fat: line=[(L(-10,-24),L(41.5,60),1.2),(L(-17.5,-31),L(35.5,48),1.1)]
    if thin: line=[(-1,44,.9),(-7,38.5,1),(-13,33,.95),(-22,28.6,.85),(-32.5,28.6,.7),(-39.5,30.5,.5)]
    for a,z,k in line: 
        g=union([cap((a,0,z-3*k),(a-2.6*k,0,z+5.2*k),3.7*k,.35)]); gf=lambda p,g=g:g(p*np.array([1,1.9,1])); gf.bb=g.bb; sculpt(gf,.35,mat=sp)
    # face
    for s in(-1,1):
        y=s*10.2
        if look!='shut' or s: eye((hx+6.4,y,hz+6.6),5.5,(.62,-.74 if s<0 else .74,.02),look,(sk,G1*.95))
        ys=surf(body,hx+22.2,hz+1.4)
    for s in(-1,1): ball((hx+22.3,s*3.4,hz+1.5),(.9,.95,1.05),mat('#0b2a17',rough=.3))
    if look=='open':
        for s in(-1,1): pass
    # scarf
    if outfit: OUTFITS[outfit](body,hx,hz,duck,dz,F if not thin else -1)
    if outfit not in('duck','mom'):
        if duck: P0=ring((17,0,28.5),11.6,11.4,.75); tl=[(8,-8,30),(0,-12,29),(-10,-13,31),(-20,-12,33+w)]
        else: P0=ring((5.6,0,41.4),12.2,12.2,.12,wob=.4); tl=[(0,-11,40),(-8,-13,39.5),(-17,-13.5,41+w*.8),(-26,-13,43+w*1.6)]
        knit(P0,3.5,RED,True); T=smoothpath(tl,60); knit(T,np.interp(np.arange(60),[0,59],[2.7,3.1])[0],RED)
        e=T[-1]; dr=T[-1]-T[-4]; dr/=np.linalg.norm(dr); R0=e+rng.normal(0,1,(260,3))*np.array([.3,1.7,1.9]); strands(R0,np.tile(dr,(260,1)),5,.13,hairm(),(0,0,-.3),5,arr(RED)*rng.uniform(.7,1.2,(260,1)),.16)
    if beard:
        bd=union([ell((hx+11,0,hz-15),(8.5,9.5,9)),ell((hx+10,0,hz-24),(5.5,6,8))],5); o=sculpt(bd,.8,mat=mat('#eef2f8',rough=.9)); fur(o,16000,9,['#ffffff','#f4f7fc','#dfe6f1'],(0,0,-1),.35,.12,mat=WHAIR(),curl=.05,k=8,bend=(0,0,-.2))
        for s in(-1,1):
            m=union(chain([(hx+22,s*1.5,hz-5.5),(hx+17,s*7,hz-6),(hx+9,s*11,hz-5)],[2.6,2.8,1.2]),1); o=sculpt(m,.6,mat=mat('#eef2f8')); fur(o,3000,4.5,['#ffffff','#eef3fb'],(-1,0,-.5),.4,.11,mat=WHAIR(),curl=.05)
    if hatted: hat(TR(hx-3,0,hz+11.3,ry=-.14))
    for o in list(bpy.data.objects): 
        if o.type!='LIGHT': move(o,TR(rz=yaw))
if __name__=='__main__':
    import time
    for nm,k in (('t_run',dict(ph=1.2)),('t_duck',dict(ph=1.2,duck=True))):
        t0=time.time(); reset(); dino(**k); print('build',time.time()-t0); render(nm,-54,-100,46,8,5,spp=48); print(time.time()-t0)
