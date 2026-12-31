import sys; from space import *
J=[]
def add(n,fn,b,q=4,spp=26,**k): J.append((n,fn,b,q,spp,k))
FB=(-66,-126,66,12)
add('rockwall',rockwall,(0,-6,640,396),2.2,20,pitch=0,low=True)
for i in range(8): add(f'roll{i}',lambda i=i:dino('run',ph=i*TAU/8,outfit='duck',yaw=-.75,fat=1),FB,4)
add('alien',alien,(-24,-52,24,6)); add('crystal',crystal,(-28,-52,28,8)); add('flag',flag,(-14,-70,38,8)); add('loo',loo,(-22,-52,24,8)); add('ufo',ufo,(-36,-28,36,16)); add('bowl',bowl,(-38,-37,38,37),4,pitch=4)
add('meteor',meteor,(-20,-20,20,20),pitch=0); add('rock',lambda:rock('happy'),(-52,-50,52,50),4,pitch=0); add('rock_sad',lambda:rock('sad'),(-52,-50,52,50),4,pitch=0)
add('earth',earth,(-52,-52,52,52),4.5,pitch=0); add('earth_sad',lambda:earth('sad'),(-52,-52,52,52),4.5,pitch=0); add('eboom',eboom,(-82,-82,82,82),4,pitch=0)
add('saturn',saturn,(-64,-46,64,46),3); add('bplanet',bplanet,(-34,-50,34,34),3); add('chunk',chunk,(-62,-72,62,56),4.5)
add('mcheese',mcheese,(-20,-14,20,14),5,pitch=24)
sel=sys.argv[1:]
if __name__=='__main__':
    import json; json.dump({n:list(b) for n,_,b,*_ in J},open('names5.json','w'))
    for n,fn,b,q,spp,k in J:
        if sel and n not in sel: continue
        if not sel and os.path.exists(OUT+n+'.json'): continue
        try: reset(3); fn(); render(n,*b,q,spp=spp,**k)
        except Exception as e: import traceback; print('FAIL',n,repr(e),traceback.format_exc()[-400:],flush=True)
    print('ALL DONE',flush=True)
