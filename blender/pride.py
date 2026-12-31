from space import *
from food import face, SPR, CREAM, blobring
# ---------- level 6: the pride parade ----------
PR=['#e8202c','#ff8a14','#ffd91f','#1fa84a','#2360e0','#8a2ac0']
G_=lambda:mat('#7d838c',rough=.55,bump=('noise',.5,.15,.3))
def rroad():
    for i,c in enumerate(PR): tube([(-60,0,-7-i*13),(130,0,-7-i*13)],7.4,mat(c,rough=.16,coat=1.,coatr=.05,sss=.15),40)
def puffs(w=640):
    d=np.random.default_rng(4); m=mat('#ffffff',rough=.9,sss=.4,sssr=6,bump=[('noise',.12,.5,2)])
    for row in range(5):
        n=17
        for i in range(n):
            x=(i+.5*(row%2)+d.uniform(-.2,.2))*w/n; z=-row*44-20+d.uniform(-6,6); r=d.uniform(27,38)
            for o in(-w,0,w):
                if -50<x+o<w+50: ball((x+o,20-row*16,z),(r*1.12,r*.8,r*.9),m,seg=48)
    cube((w/2,60,-330),(w*2,20,400),m,1)
def cloudy(happy):
    m=mat('#ffffff',rough=.8,sss=.4,sssr=4,bump=('noise',.25,.35,1)) if happy else mat('#666d78',rough=.9,bump=('noise',.25,.5,1.2))
    sculpt(union([(ell((-13,0,15),(13,11,12)),5),(ell((13,0,14),(13,11,11)),5),(ell((0,0,22),(16,13,15)),5),(ell((0,0,10),(20,11,8)),5)],5),.6,mat=m)
    if happy:
        for i,c in enumerate(PR): R=27.5-i*2; a=np.linspace(.12,math.pi-.12,40); tube(np.stack([np.cos(a)*R,0*a+7,14+np.sin(a)*R],1),1.25,mat(c,rough=.2,coat=1.),12)
    else:
        for x in(-9,9): slab([(x-1,5),(x+4,5),(x+1.4,0),(x+4.4,0),(x-2.6,-8),(x-.4,-2),(x-3.4,-2)],-9,-6,NE('#ffe03a',1.4),.3)
    face(0,-13.4,22,1.05,'happy' if happy else 'mad')
def boxy(happy):
    if happy:
        for i,c in enumerate(PR): cube((0,0,37-i*6.6),(39,32,6.5),mat(c,rough=.18,coat=1.,sss=.15),1.4)
    else:
        cube((0,0,20.5),(39,32,40),G_(),2)
        for z in(9,): cube((0,-16.4,z),(33,1,13),mat('#6b717a',rough=.5),.8); cube((0,-17.6,z+1),(9,1.6,2.2),ST(),.5)
    face(0,-17,29,1.1,'happy' if happy else 'mad')
def cone(happy):
    m=mat('#6b717a',rough=.7); cube((0,0,2),(34,28,4),mat('#ffffff',rough=.3,coat=.8) if happy else m,1.4)
    z=np.linspace(4,56,14); R=lambda q:14-(q-4)*.205
    if happy:
        for i,c in enumerate(PR[::-1]): a,b=4+i*8.7,4+(i+1)*8.7; lathe([(R(b)*.9,b),(R(b)+.4,b-.8),(R(a)+.4,a+.4),(R(a)*.9,a)],mat(c,rough=.2,coat=1.),72)
        ball((0,0,57),3.4,mat('#ffffff',rough=.3))
    else: lathe([(.01,57),(2.6,56.4),(R(4),4),(.01,4)],G_(),72); lathe([(R(38)+.5,38),(R(28)+.5,28),(R(28)-1,28)],mat('#9aa0a8',rough=.6),72)
    face(0,-12.2,22,.85,'happy' if happy else 'mad')
def heartf(s):
    def f(p):
        X,Y,Z=p[...,0]/s,p[...,1]/s*1.7,p[...,2]/s; q=X*X+Y*Y*1.1+Z*Z-1; v=q**3-X*X*Z**3-.1*Y*Y*Z**3; return np.cbrt(v)*s*.42
    f.bb=(np.array([-1.35,-1.,-1.3])*s,np.array([1.35,1.,1.4])*s); return f
def heart(s=12.5):
    o=sculpt(heartf(s),.35,mat=mat(attr=True,rough=.1,coat=1.,sss=.2)); 
    me=o.data; n=len(me.vertices); co=np.zeros(n*3); me.vertices.foreach_get('co',co); z=co.reshape(-1,3)[:,2]; k=np.clip(((s*1.25-z)/(s*2.3)*6).astype(int),0,5); c=np.array([arr(h) for h in PR])[k]
    md=o.modifiers.new('sm','SMOOTH'); md.iterations=30; md.factor=.6
    at=me.color_attributes.get('Col') or me.color_attributes.new('Col','FLOAT_COLOR','POINT'); at.data.foreach_set('color',np.hstack([c,np.ones((n,1))]).ravel()) if at.domain=='POINT' else None; me.update()
def balloon(happy):
    if happy: heart(17)
    else: sculpt(union([(ell((0,0,2),(16,15,18)),2)],2),.5,mat=mat('#7d838c',rough=.2,coat=.9))
    lathe([(2.4,-19.6 if happy else -19),(1,-17),(.01,-16)],G_() if not happy else mat(PR[5],rough=.2),20); tube(smoothpath([(0,0,-19),(2,0,-27),(-2,0,-35),(1,0,-42)],30),.45,mat('#ffffff',rough=.6),8)
    face(0,-16 if not happy else -9.5,5,1.05,'happy' if happy else 'mad')
def rcake():
    z=0
    for i,c in enumerate(PR[::-1]):
        r=39-i*4.4; h=10.5; lathe([(.01,z),(r,z),(r+.6,z+1.2),(r+.4,z+h-1.6),(r-1.4,z+h),(.01,z+h)],mat(c,rough=.3,coat=.6,sss=.3),100); blobring(z+1.2,r+1.2,.1,2.1,int(r*1.1),CREAM(),k=1,res=.7); z+=h
    M=set(bpy.data.objects); heart(9); move([o for o in bpy.data.objects if o not in M],TR(0,0,z+10)); lathe([(.01,-2),(44,-2),(47,0),(45,.8),(.01,.6)],mat('#dfe6ee',metal=1.,rough=.12),90)
def barch():
    d=np.random.default_rng(3)
    for k in range(3):
        n=40
        for i in range(n):
            a=(i+.5*(k%2))/n*math.pi; R=92+(k-1)*11; c=PR[int(min(5,(i+.5*(k%2))/n*6))]; r=d.uniform(8.4,10.4); ball((math.cos(math.pi-a)*R,-8 if k==1 else d.uniform(0,8),20+math.sin(a)*R*1.2),(r,r,r*1.1),mat(c,rough=.12,coat=1.,sss=.25),seg=28)
    for s in(-1,1):
        for j in range(3): ball((s*(82+j*11),-6,8),(9,9,10),mat(PR[0 if s<0 else 5],rough=.12,coat=1.),seg=28)
