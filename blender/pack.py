import json,glob,base64,io,os
from PIL import Image
out={}; tot=0
for f in sorted(glob.glob('out/*.json')):
    n=os.path.basename(f)[:-5]; l,t,r,b,q=json.load(open(f)); m=Image.open(f'out/{n}.png').convert('RGBA'); sx=(r-l)/m.width; sy=(b-t)/m.height
    if n in('ground','floor') and n=='ground':
        # hide the join: near the side edges, fade to the same picture shifted by half a tile
        import numpy as np
        a=np.asarray(m).astype(float); w=a.shape[1]; e=np.minimum(np.arange(w)+.5,w-np.arange(w)-.5)/w; k=np.clip(1-e/.16,0,1); k=(k*k*(3-2*k))[None,:,None]; m=Image.fromarray((a*(1-k)+np.roll(a,w//2,1)*k).round().astype('uint8'))
    bb=m.getchannel('A').point(lambda v:255 if v>3 else 0).getbbox(); m=m.crop(bb); B=io.BytesIO(); m.save(B,'WEBP',quality=80 if n!='ground' else 76,alpha_quality=85,method=6); d=B.getvalue(); tot+=len(d)
    out[n]=[round(l+bb[0]*sx,2),round(t+bb[1]*sy,2),round(m.width*sx,2),round(m.height*sy,2),'data:image/webp;base64,'+base64.b64encode(d).decode()]
two=set(json.load(open('names2.json'))); three=set(json.load(open('names3.json'))); four=set(json.load(open('names4.json'))); five=set(json.load(open('names5.json'))); six=set(json.load(open('names6.json')))
def dump(d): return '{\n'+',\n'.join(f'{json.dumps(k)}:{json.dumps(v)}' for k,v in d.items())+'\n}'
a={k:v for k,v in out.items() if k not in two|three|four|five|six}; c={k:v for k,v in out.items() if k in three}; b={k:v for k,v in out.items() if k in two}
open('../art.js','w').write('/* Rendered in Blender. name: [left, top, width, height, picture] */\nconst PICS='+dump(a)+';\n')
open('../art2.js','w').write('/* Level 2, rendered in Blender */\nloadMore('+dump(b)+');\n')
open('../art3.js','w').write('/* Level 3, rendered in Blender */\nloadMore('+dump(c)+',3);\n')
open('../art6.js','w').write('/* Level 6, rendered in Blender */\nloadMore('+dump({k:v for k,v in out.items() if k in six})+',6);\n')
open('../art5.js','w').write('/* Level 5, rendered in Blender */\nloadMore('+dump({k:v for k,v in out.items() if k in five})+',5);\n')
open('../art4.js','w').write('/* Level 4, rendered in Blender */\nloadMore('+dump({k:v for k,v in out.items() if k in four})+',4);\n'); print(len(a),len(b),len(c),'pictures',tot//1024,'KB')
