import sys; from future import *
J=[]
def add(n,fn,b,q=4,spp=30,**k): J.append((n,fn,b,q,spp,k))
DB=(-60,-106,60,10); N=8
for n,f,b in(('booth',booth,(-28,-74,28,8)),('atm',atm,(-32,-66,32,10)),('vend',vend,(-33,-76,33,8)),('server',server,(-30,-72,30,8)),('tvs',tvs,(-34,-78,34,8)),('dish',dish,(-34,-62,34,8)),('vac',vac,(-30,-30,30,8))): add(n,f,b,4.5)
for i in range(3): add(f'drone{i}',lambda i=i:drone(i),(-32,-24,32,20),5)
for k in range(4): add(f'mgift{k}',lambda k=k:mgift(k),(-26,-42,26,8))
MB=(-72,-92,72,76)
def H(p,thr=False):
    gx,gy=(-14-44*p,-32-16*math.sin(p*math.pi)+4*p) if not thr else (-58,-28); return [(gx+12,-8,-gy-(6 if not thr else -8)),(40,-10,-20)]
add('mfly',lambda:mech(yaw=-.25),MB)
for i in range(3): add(f'mup{i}',lambda i=i:mech(hands=H((i+1)/3),yaw=-.12),MB)
add('mthrew',lambda:mech(hands=H(1,True),yaw=-.12),MB)
add('mfly2',lambda:mech(1,yaw=-.25),MB); add('mfly1',lambda:mech(0,yaw=-.25),MB); add('mfly0',lambda:mech(0,False,yaw=-.25),MB); add('mtorso',lambda:mech(0,False,False,yaw=-.25),MB)
add('marm',marm,(-52,-30,46,8)); add('mleg',mleg,(-48,-32,46,8)); add('mwreck',mwreck,(-50,-54,50,14))
add('mstand',lambda:mech(stand=True,yaw=-.42),(-64,-84,64,78),5); add('mbody',lambda:mech(stand=True,head=False,yaw=-.42),(-64,-84,64,78),5)
add('mhead',lambda:mhead(),(-30,-46,22,18),5); add('mhead_off',lambda:(mhead(False),scene_rot(-.42)),(-30,-46,26,18),5)
def d(**k): return lambda:dino(outfit='suit',**k)
for i in range(N): add(f's_run{i}',d(ph=i*TAU/N),DB,5)
for i in range(N): add(f's_duck{i}',d(ph=i*TAU/N,duck=True),(-60,-86,66,10),4)
add('s_jump',d(pose='jump'),DB,5); add('s_idle',d(pose='idle'),DB,5); add('s_dead',d(pose='idle',look='dead',hatted=False),DB,5); add('s_strain',d(pose='idle',flex='in',look='shut',yaw=-.75),DB,5)
add('r_flex',lambda:dino('idle',outfit='duck',flex='up',yaw=-1.12),DB,7,40); add('r_wink',lambda:dino('idle',outfit='duck',flex='up',yaw=-1.12,look='shut'),DB,7,40); add('r_idle',lambda:dino('idle',outfit='duck',yaw=-1.0),DB,6)
for i in range(N): add(f'r_run{i}',lambda i=i:dino(ph=i*TAU/N,outfit='duck',yaw=-.45),DB,4)
for k in range(3): add(f'scrap{k}',lambda k=k:scrap(k),(-19,-16,19,16),5)
for k in range(4): add(f'tower{k}',lambda k=k:tower(k),(-46,-256,46,14),2.4,22)
for k in range(2): add(f'mtree{k}',lambda k=k:mtree(k),(-42,-122,42,12),3); add(f'pod{k}',lambda k=k:pod(k),(-58,-78,58,16),3); add(f'car{k}',lambda k=k:car(k),(-40,-22,40,16),3)
add('floor',floor,(0,-2,640,328),2.2,22,pitch=38,expo=-.35)
sel=sys.argv[1:]
for n,fn,b,q,spp,k in J:
    if sel and not any(n.startswith(s) for s in sel): continue
    if not sel and os.path.exists(OUT+n+'.json'): continue
    try: reset(sum(map(ord,n)) if n[:3] in('tow','ser') else 3); fn(); render(n,*b,q if not sel else min(q,4),spp=spp,**k)
    except Exception as e: import traceback; print('FAIL',n,repr(e),traceback.format_exc()[-400:],flush=True)
print('ALL DONE',flush=True)
