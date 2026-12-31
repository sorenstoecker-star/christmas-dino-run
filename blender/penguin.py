from props import *
def penguin(ph=0):
    """belly down in the air, heading to -x, flippers going flat out"""
    fl=math.sin(ph); bk,wh=['#171c28','#232b3c','#0f131c'],['#ffffff','#f1f4f8','#dfe5ee']
    b=union([(ell((3,0,0),(15,10.4,10.4)),4),(cap((-4,0,1),(-12,0,4),9,8),5),(ell((-13,0,5),(8.8,8.6,8.6)),4),(cap((14,0,0),(19,0,1.5),5,2),4)])
    def white(p): 
        body=(p[:,0]>-9)&(p[:,2]<-1.2-(p[:,0]-2)**2*.006+np.abs(p[:,1])*0); face=(p[:,0]<-9)&(np.minimum(((p[:,0]+16.5)/6.2)**2+((p[:,2]-3.2)/5.2)**2,9)<1); return body|face|((p[:,0]<=-9)&(p[:,2]<.2))
    def cl(p): 
        c=np.array([arr(h) for h in bk])[rng.integers(0,3,len(p))]; m=white(p); c[m]=np.array([arr(h) for h in wh])[rng.integers(0,3,m.sum())]; ck=m&(p[:,0]>-10.5)&(p[:,0]<-6)&(p[:,2]>-7); c[ck]=c[ck]*.35+arr('#ffc23d')*.65; return c
    o=sculpt(b,.4,'b',cl,mat(attr=True,rough=.8)); fur(o,30000,1.35,cl,(1,0,-.05),.2,.15,curl=0,k=4,jit=.12)
    org=mat('#f58a1c',rough=.3,coat=.5,sss=.2,bump=('noise',1.5,.3,.2))
    sculpt(union([cap((-20.5,0,4.4),(-27,0,2.8),2.6,.6)]),.25,mat=org); sculpt(union([cap((-20.5,0,2.6),(-25,0,1.6),1.9,.5)]),.25,mat=org)
    for s in(-1,1):
        # goggles
        c=(-17,s*5.4,8); eye(c,2.5,(-.72,s*.69,-.02),iris=('#1a0c05','#3a1c0c')); d=np.array([-.62,s*.76,.12]); d/=np.linalg.norm(d); u=np.cross(d,[0,0,1]); u/=np.linalg.norm(u); v=np.cross(u,d); a=np.linspace(0,TAU,40,endpoint=False)
        tube(np.array(c)+d*1.0+np.cos(a)[:,None]*u*3.5+np.sin(a)[:,None]*v*3.5,.85,mat('#c98a2b',metal=1.,rough=.22),12,True)
        # flippers
        f=lambda p:ell((0,0,0),(4.1,9.6,1.15))(p); f.bb=(np.array([-5,-10,-2.]),np.array([5,10,2.])); w=sculpt(f,.4,mat=mat('#1a2030',rough=.7)); h=fur(w,5000,1.0,bk,(0,s,0),.2,.13,curl=0,k=4,jit=.1)
        M=TR(0,s*9,2.5)@Matrix.Rotation(s*(fl*.95+.12),4,'X')@Matrix.Rotation(-s*.35,4,'Z')@TR(0,s*8,0); move([w,h],M)
        # feet trailing behind, paddling
        K=set(bpy.data.objects); 
        for i in(-1,0,1): sculpt(union([cap((0,0,0),(6.5-abs(i),i*2.4,-.3),1.5,1)]),.3,mat=org)
        sculpt(ell((2.4,0,-.1),(3.2,2.8,.7)),.3,mat=org); move([o for o in bpy.data.objects if o not in K],TR(16.5,s*4.6,-4.2,ry=.25+s*fl*.4))
    tube(smoothpath([(-17,8.6*math.cos(q)*1.0,8+math.sin(q)*0) for q in (0,1)],4),.1,mat('#5a3a1c'),6)
    st=ring((-13,0,5.3),9.3,9.2,math.pi/2-.28); tube(st,.95,mat('#6b3f1d',rough=.55,bump=('noise',1.5,.4,.2)),12,True)
    knit(ring((-5,0,2),10.6,10.6,math.pi/2-.45),2.2,RED,True); T=smoothpath([(-1,-10,6),(6,-13,8.5+fl),(14,-13.5,9.5-fl*1.6),(23,-13,11+fl*2)],50); knit(T,2,RED); dr=T[-1]-T[-4]; dr/=np.linalg.norm(dr); strands(T[-1]+rng.normal(0,1,(160,3))*np.array([.2,1,1.1]),np.tile(dr,(160,1)),3.5,.11,hairm(),(0,0,-.3),5,arr(RED)*rng.uniform(.7,1.2,(160,1)),.16)
    for o in list(bpy.data.objects): move(o,TR(rz=.32))
if __name__=='__main__':
    import sys
    for i in range(6): reset(); penguin(i*TAU/6); render(f'penguin{i}',-36,-36,38,30,5,spp=40)
