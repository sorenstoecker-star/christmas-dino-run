import sys; from food import *
J=[]
def add(n,fn,b,q=4,spp=28,**k): J.append((n,fn,b,q,spp,k))
DB=(-60,-106,60,10); N=8
for n,f,b in(('burger',burger,(-26,-50,26,6)),('pizza',pizza,(-30,-58,30,8)),('ketchup',ketchup,(-20,-68,30,8)),('shake',shake,(-20,-76,20,6)),('pine',pine,(-22,-70,22,6)),('toaster',toaster,(-30,-64,30,8)),('donut',donut,(-23,-23,23,23)),('cookie',cookie,(-14,-14,14,14))): add(n,f,b,4.5)
for i in range(6): add(f'turkey{i}',lambda i=i:turkey(i*TAU/6),(-34,-36,34,32),4)
for k in range(4): add(f'grub{k}',lambda k=k:grub(k),(-24,-40,24,8))
for i in range(N): add(f'hot{i}',lambda i=i:hotdog(i*TAU/N),(-56,-86,62,38))
add('hot_out',lambda:hotdog(1.6,True),(-56,-86,62,38)); add('hot_dead',lambda:hotdog(0,True,True,-.2),(-56,-90,64,9))
SB=(-74,-86,50,30)
add('boat',boat,SB); add('boat_empty',lambda:boat(empty=True),SB); add('boat_threw',lambda:boat(1,True),SB)
for i in range(5): add(f'boat_back{i}',lambda i=i:boat(i/4),SB)
CB=(-38,-86,38,8)
add('ss_up',lambda:ssanta(((-15,-3,46),(15,-3,46))),CB); add('ss',ssanta,CB,6); add('ss_shock',lambda:ssanta(((-22,-6,40),(22,-6,40)),True),CB,6); add('conehat',conehat,(-18,-36,18,8),5)
add('egg',egg,(-54,-96,54,4)); add('eggflat',lambda:egg(True),(6,-20,98,8))
Y=-.45
for i in range(N): add(f'f_duck{i}',lambda i=i:dino(ph=i*TAU/N,duck=True,outfit='duck',yaw=Y),(-60,-86,66,10))
add('f_jump',lambda:dino('jump',outfit='duck',yaw=Y),DB,4.5); add('f_dead',lambda:dino('idle',look='dead',hatted=False,outfit='duck',yaw=Y),DB,4.5); add('f_stand',lambda:dino('idle',outfit='duck',yaw=-.62),DB,6)
add('f_stuffed',lambda:dino('idle',outfit='duck',yaw=-.62,cheeks=True),DB,6); add('f_chew',lambda:dino('idle',outfit='duck',yaw=-.62,cheeks=True,look='shut'),DB,6)
add('f_fat',lambda:dino('idle',outfit='duck',yaw=-1.0,fat=True),(-66,-126,66,12),6)
add('f_fatfull',lambda:dino('idle',outfit='duck',yaw=-1.0,fat=True,cheeks=True),(-66,-126,66,12),6); add('f_fatchew',lambda:dino('idle',outfit='duck',yaw=-1.0,fat=True,cheeks=True,look='shut'),(-66,-126,66,12),6)
add('mom',lambda:dino('idle',outfit='mom',hatted=False,flex='hold',yaw=-2.25),DB,6); add('mom_shut',lambda:dino('idle',outfit='mom',hatted=False,flex='hold',yaw=-2.25,look='shut'),DB,6)
add('bcake',bcake,(-46,-92,46,10),5); add('candle',candle,(-4,-22,4,2),7)
for k in range(2): add(f'bhouse{k}',lambda k=k:bhouse(k),(-54,-124,54,12),3); add(f'broc{k}',lambda k=k:broc(k),(-48,-116,48,8),3); add(f'sundae{k}',lambda k=k:sundae(k),(-106,-170,106,22),1.8,20)
add('candy',candy,(-28,-104,28,6),3); add('cheesemoon',cheesemoon,(-34,-34,34,34))
add('cake',cakefloor,(0,-12,640,392),2.2,22)
sel=sys.argv[1:]
for n,fn,b,q,spp,k in J:
    if sel and not any(n==s for s in sel): continue
    if not sel and os.path.exists(OUT+n+'.json'): continue
    try: reset(3); fn(); render(n,*b,q if not sel else min(q,3.5),spp=spp,**k)
    except Exception as e: import traceback; print('FAIL',n,repr(e),traceback.format_exc()[-300:],flush=True)
print('ALL DONE',flush=True)
