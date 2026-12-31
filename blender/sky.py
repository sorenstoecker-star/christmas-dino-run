from future import *
# ---------- level 4: Christmas 3029, and the portals ----------
STR=lambda:mat('#c81024',metal=.35,rough=.18,coat=1.,coatr=.03)
WH=lambda:mat('#eef3f8',metal=.45,rough=.2,coat=.8)
def spike(b,d,l,r,m):
    b=np.array(b,float); d=np.array(d,float); d/=np.linalg.norm(d); tube([b,b+d*l*.6,b+d*l],np.array([r,r*.45,.12]),m,20)
def portal():
    """about 150 tall, a neon candy cane ring; the game draws the swirl inside"""
    n=20
    for i in range(n):
        a=np.linspace(i/n*TAU,(i+1)/n*TAU,10); P=np.stack([np.cos(a)*42,np.sin(a)*0,74+np.sin(a)*62],1); tube(P,6.4,STR() if i%2 else WH(),28,capd=False)
    for y in(-5.8,): 
        a=np.linspace(0,TAU,120,endpoint=False); tube(np.stack([np.cos(a)*35.6,a*0+y+2,74+np.sin(a)*55.6],1),1.1,NE(CY,4),10,True); tube(np.stack([np.cos(a)*48.6,a*0+y+3,74+np.sin(a)*68.6],1),.9,NE(PK,4),10,True)
    for i in range(10):
        a=i/10*TAU+.2; c=(np.cos(a)*42,-6.6,74+np.sin(a)*62); ball(c,2.2,ST()); ball((c[0],c[1]-1.6,c[2]),1.3,NE((GR,AM,CY)[i%3],4))
    cube((0,0,5),(78,26,10),DK(),2); cube((0,-13.4,5),(66,1.4,4),NE(CY,2.6),.5); bolts(-35,35,3,7.4,-13.2)
    for s in(-1,1): tube(smoothpath([(s*36,0,8),(s*46,0,22),(s*44,0,40)],20),np.linspace(6,4,20),ST(),20)
    snowblob((-2,2,143),(17,7,2.4),.5)
def wallp():
    cube((80,6,-80),(180,4,180),DK(),.1)
    for i in range(-1,3):
        for j in range(-1,3):
            x,z=40+i*80,-40-j*80; cube((x,0,z),(76,6,76),mat('#46536b',metal=.8,rough=.3,bump=('noise',.35,.1,.3)) if (i+j)%2 else mat('#384359',metal=.85,rough=.26,bump=('noise',.35,.1,.3)),2)
            bolts(x-32,x+32,z-32,z+32,-3.4,1.5)
            if (i+j)%2: cube((x,-3.2,z),(44,1.2,3),NE(CY if (i%2) else PK,2.2),.6)
            else:
                for q in range(4): cube((x,-3,z-12+q*8),(40,1.4,3),mat('#141a26',metal=.6,rough=.4),.8)
def pil():
    """a candy cane column that repeats every 64"""
    lathe([(29,-100),(29,40)],WH(),96,(0,0,0))
    for k,(m,r,ph) in enumerate(((STR(),7.4,0),(STR(),7.4,math.pi),(NE(PK,3.4),1.2,math.pi/2),(NE(CY,3.4),1.2,-math.pi/2))):
        a=np.linspace(-3*TAU/2,1.6*TAU/2,260); z=a/TAU*128; R=28.4 if k<2 else 29.4; P=np.stack([np.cos(a+ph)*(R-(4.6 if k<2 else 0)),np.sin(a+ph)*(R-(4.6 if k<2 else 0)),z],1); tube(P,r,m,16,capd=False)
def cap4():
    """top of a column, spikes up; origin where the column ends"""
    lathe([(.01,-16),(34,-16),(37,-13),(37,-3),(34,0),(.01,0)],ST(),96); tube(ring((0,0,-8),37.4,37.4),1.7,NE('#ff3355',3.6),12,True)
    for i in range(12): a=i/12*TAU; ball((37.2*math.cos(a),37.2*math.sin(a),-3.4),1.1,GOLD(),seg=12)
    sm=mat('#dfe8f2',metal=1.,rough=.12)
    for x,y in((-26,-6),(-13,-12),(0,-14),(13,-12),(26,-6),(-19,10),(-6,6),(7,6),(20,10)): spike((x,y,-1),(x*.006,0,1),17,5,sm)
def mine():
    o=ball((0,0,0),15.5,STR(),seg=64); tube(ring((0,0,-1.5),15.7,15.7),1.3,NE(CY,3),10,True); sm=mat('#dfe8f2',metal=1.,rough=.12)
    for i in range(12):
        a=i/12*TAU+.26; spike((math.cos(a)*14,0,math.sin(a)*14),(math.cos(a),0,math.sin(a)),9.5,3.6,sm)
    lathe([(.01,19),(4,19),(4.6,15),(.01,15)][::-1],GOLD(),32); from food import face
    face(0,-14.6,3.6,.95)
def soda():
    c=mat('#19b84a',metal=.6,rough=.18,coat=1.); lathe([(.01,-15),(7.6,-15),(8.8,-13),(8.8,12),(7,14.6),(7,15.4),(.01,15)],c,72); lathe([(6,15),(7.2,14.6),(7.4,16),(6.4,16.2)],ST(),64); lathe([(7.4,-15.6),(8.4,-13.6),(7.6,-13.4)],ST(),64); tube(ring((0,0,9.6),8.9,8.9),.6,NE('#eaffd0',2),8,True); tube(ring((0,0,-10),8.9,8.9),.6,NE('#eaffd0',2),8,True); ball((0,-8.2,-.2),(7,2.4,6.4),mat('#ffffff',rough=.3,coat=.8)); text('BURP',5,0,-10.8,-.2,mat('#d0142e',rough=.3),.4); tube(ring((0,-2,16.4),2.6,1.8),.5,ST(),8,True); scene_rot(.12)
