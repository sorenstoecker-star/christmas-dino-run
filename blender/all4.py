import sys; from sky import *
J=[]
def add(n,fn,b,q=4,spp=28,**k): J.append((n,fn,b,q,spp,k))
FB=(-66,-126,66,12)
add('portal',portal,(-58,-156,58,10),5)
for i,f in enumerate((-1,.36,.68,1)):
    add(f'fly{i}',lambda f=f:dino('jump',outfit='duck',yaw=-.75,fat=f),FB,4); add(f'burp{i}',lambda f=f:dino('jump',outfit='duck',yaw=-.75,fat=f,cheeks=True),FB,4)
add('wallp',wallp,(0,0,160,160),3.2,pitch=0); add('pil',pil,(-31,0,31,64),4,pitch=0); add('cap4',cap4,(-40,-20,40,18),4,pitch=0); add('mine',mine,(-26,-26,26,26),4.5,pitch=0); add('soda',soda,(-13,-22,13,20),5)
add('thin',lambda:dino('idle',outfit='duck',yaw=-.8,fat=-1),FB,6); add('thin_shut',lambda:dino('idle',outfit='duck',yaw=-.8,fat=-1,look='shut'),FB,6)
sel=sys.argv[1:]
if __name__=='__main__':
    import json; json.dump({n:list(b) for n,_,b,*_ in J if n!='portal'},open('names4.json','w'))
    for n,fn,b,q,spp,k in J:
        if sel and n not in sel: continue
        if not sel and os.path.exists(OUT+n+'.json'): continue
        try: reset(3); fn(); render(n,*b,q,spp=spp,**k)
        except Exception as e: import traceback; print('FAIL',n,repr(e),traceback.format_exc()[-400:],flush=True)
    print('ALL DONE',flush=True)
