import sys; from pride import *
J=[]
def add(n,fn,b,q=4,spp=26,**k): J.append((n,fn,b,q,spp,k))
add('rroad',rroad,(0,-1,64,82),4,pitch=0); add('puffs',puffs,(0,-22,640,240),2,18,pitch=0)
for h in(0,1):
    p='gh'[h]; add(p+'cloud',lambda h=h:cloudy(h),(-32,-48,32,10)); add(p+'box',lambda h=h:boxy(h),(-26,-50,26,8)); add(p+'cone',lambda h=h:cone(h),(-22,-66,22,8)); add(p+'ball',lambda h=h:balloon(h),(-24,-28,24,46))
add('heart',heart,(-18,-20,18,18),5); add('rcake',rcake,(-50,-90,50,12),5); add('barch',barch,(-120,-160,120,8),3)
sel=sys.argv[1:]
if __name__=='__main__':
    import json; json.dump({n:list(b) for n,_,b,*_ in J},open('names6.json','w'))
    for n,fn,b,q,spp,k in J:
        if sel and n not in sel: continue
        if not sel and os.path.exists(OUT+n+'.json'): continue
        try: reset(3); fn(); render(n,*b,q,spp=spp,**k)
        except Exception as e: import traceback; print('FAIL',n,repr(e),traceback.format_exc()[-400:],flush=True)
    print('ALL DONE',flush=True)
