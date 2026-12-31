import sys; from props import *; from penguin import penguin
J=[]
def add(n,fn,b,q=4,spp=28,**k): J.append((n,fn,b,q,spp,k))
DB=(-60,-106,60,10); N=8
add('ground',ground,(0,-8,640,328),2.5,24,pitch=38,low=True,expo=-.1)
for i in range(N): add(f'run{i}',lambda i=i:dino(ph=i*TAU/N),DB,5)
add('jump',lambda:dino('jump'),DB,5); add('idle',lambda:dino('idle'),DB,5); add('shut',lambda:dino('idle',look='shut'),DB,5); add('dino_dead',lambda:dino('idle',look='dead',hatted=False),DB,5)
for i in range(N): add(f'duck{i}',lambda i=i:dino(ph=i*TAU/N,duck=True),(-60,-86,66,10),4)
for i in range(N): add(f'beard{i}',lambda i=i:dino(ph=i*TAU/N,beard=True),DB,4)
add('beard_idle',lambda:dino('idle',beard=True),DB,5)
for i in range(N): add(f'deer{i}',lambda i=i:deer(i*TAU/N),(-56,-86,62,38),4)
add('deer_out',lambda:deer(1.6,True),(-56,-86,62,38),4); add('deer_dead',dead,(-50,-68,74,9),4)
SB=(-74,-68,50,30)
add('sleigh',sleigh,SB); add('sleigh_empty',lambda:sleigh(empty=True),SB); add('sleigh_threw',lambda:sleigh(1,True),SB)
for i in range(5): add(f'sleigh_back{i}',lambda i=i:sleigh(i/4),SB)
CB=(-34,-68,34,6)
add('santa_up',lambda:santa(((-14.5,-3,41),(14.5,-3,41))),CB); add('santa',santa,CB); add('santa_bald',lambda:santa(bald=True,mouth=1),CB)
add('santa_dead',lambda:santa(((-20,-3,34),(20,-3,38)),False,True),CB,5); add('santa_baldead',lambda:santa(((-20,-3,34),(20,-3,38)),True,True),CB,6)
for k in range(4):
    for n,w,h in(('a',38,30),('b',52,33),('c',32,24)): add(f'gift_{n}{k}',lambda k=k,w=w,h=h:gift(TR(rz=-.36),w/1.27,h,k),(-w*.62,-h-20,w*.62,6),4)
add('cane',cane,(-14,-60,30,8)); add('snowman',snowman,(-40,-88,40,10))
for i in range(2): add(f'fir_lit{i}',lambda i=i:fir(snow=.4),(-52,-114,52,14),4); add(f'fir{i}',lambda i=i:fir(100,False,('#3f8587','#2c6a70','#5a9fa0'),.6),(-52,-106,52,14),3)
for i in range(6): add(f'penguin{i}',lambda i=i:penguin(i*TAU/6),(-36,-36,38,30),5)
add('bell',bell,(-18,-32,18,16)); add('canopy',canopy,(-50,-98,50,4)); add('silk',silk,(8,-26,98,10)); add('grave',grave,(-34,-64,34,8),5); add('moon',moon,(-34,-34,34,34)); add('garland',garland,(-16,-14,166,40),4)
for i,c in enumerate(('#ff2d3f','#ffb224','#2fd06a','#3fa8ff')): add(f'bulb{i}1',lambda c=c:bulb(c,True),(-7,-4,7,18),6); add(f'bulb{i}0',lambda c=c:bulb(c,False),(-7,-4,7,18),6)
add('hat',hat,(-40,-36,22,10),5)
C=('#d0142e','#22a558','#2a86dc','#f3b01c')
for i,(tr,dc) in enumerate((('#f3f1ef','#a85f26'),('#ffb9cd','#9a5422'),('#f3f1ef','#bb7434'),('#b6ecd0','#8f4c1e'))): add(f'house{i}',lambda i=i,tr=tr,dc=dc:move(house(tr,dc,C[i:]+C[:i],big=False) or list(bpy.data.objects),TR(rz=.12 if i%2 else -.12)),(-150,-216,150,32),2)
add('ginger',lambda:move(house() or list(bpy.data.objects),TR(rz=.12)),(-150,-216,150,32),4.5)
sel=sys.argv[1:]
for n,fn,b,q,spp,k in J:
    if sel and not any(n.startswith(s) for s in sel): continue
    if not sel and os.path.exists(OUT+n+'.json'): continue
    try: reset(sum(map(ord,n)) if n[:3] in('fir','hou') else 3); fn(); render(n,*b,q,spp=spp,**k)
    except Exception as e: print('FAIL',n,repr(e),flush=True)
print('ALL DONE',flush=True)
