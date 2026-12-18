#!/usr/bin/env python3
"""B-12: ubah urutan render Blender jadi WebP siap web.
Pakai:  python3 scripts/optimize-3d.py [--test N] [--variant navy]
--variant navy: masukan render/seq-navy, keluaran seq-navy/ dan seq-navy-m/ (tanpa stills)
Masukan : assets/3d/render/seq/box_0001.png ... box_0150.png, assets/3d/render/stills/*.png
Keluaran: assets/3d/seq/box_001.webp (1200 px), assets/3d/seq-m/box_001.webp (720 px),
          assets/3d/stills/*.webp, assets/3d/seq/manifest.json
"""
import json, sys, os, glob
from PIL import Image
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets','3d')
VAR=sys.argv[sys.argv.index('--variant')+1] if '--variant' in sys.argv else ''
B='seq'+(f'-{VAR}' if VAR else '')
SRC=os.path.join(ROOT,'render',B); STL=os.path.join(ROOT,'render','stills')
OUT=os.path.join(ROOT,B); OUTM=os.path.join(ROOT,B+'-m'); OUTS=os.path.join(ROOT,'stills')
LIM=int(sys.argv[sys.argv.index('--test')+1]) if '--test' in sys.argv else None
AQ=65
TARGET={'seq':7*1024*1024,'seq-m':int(2.5*1024*1024)}
files=sorted(glob.glob(os.path.join(SRC,'box_*.png')))
if LIM: files=files[:LIM]
n=len(files); assert n>0,'tidak ada frame'
for d in (OUT,OUTM,OUTS): os.makedirs(d,exist_ok=True)

def save(im,path,size,q):
    r=im.resize((size,size),Image.LANCZOS)
    r.save(path,'WEBP',quality=q,alpha_quality=AQ,method=6)
    return os.path.getsize(path)

def run(dirp,size,q):
    total=0
    for i,f in enumerate(files,1):
        im=Image.open(f).convert('RGBA')
        total+=save(im,os.path.join(dirp,f'box_{i:03d}.webp'),size,q)
    return total
res={}
for key,dirp,size,q0 in (('seq',OUT,1200,88),('seq-m',OUTM,720,82)):
    q=q0
    while True:
        tot=run(dirp,size,q)
        scaled=tot*150/n   # perkiraan untuk 150 frame
        print(f'{key}: kualitas {q} -> {tot/1e6:.2f} MB untuk {n} frame (perkiraan 150 frame: {scaled/1e6:.2f} MB)',flush=True)
        if scaled<=TARGET[key] or q<=40: break
        q-=4
    res[key]=(tot,q)
# stills
stills={}
for f in ([] if VAR else sorted(glob.glob(os.path.join(STL,'*.png')))):
    nm=os.path.splitext(os.path.basename(f))[0]; im=Image.open(f).convert('RGBA')
    for s in (1600,2400):
        p=os.path.join(OUTS,f'{nm}-{s}.webp'); stills[os.path.basename(p)]=save(im,p,s,82)
w=Image.open(files[0]).size
man={'frames':n,'width':1200,'height':1200,'widthMobile':720,'heightMobile':720,
 'pattern':B+'/box_{###}.webp','patternMobile':B+'-m/box_{###}.webp',
 'totalBytesDesktop':res['seq'][0],'totalBytesMobile':res['seq-m'][0],
 'qualityDesktop':res['seq'][1],'qualityMobile':res['seq-m'][1],
 'segments':{'closed':[1,50],'open':[50,100],'flat':[100,150]},
 'stills':stills}
json.dump(man,open(os.path.join(OUT,'manifest.json'),'w'),indent=1)
if VAR:  # daftarkan varian di manifest utama supaya mockup menampilkan tombol warna
    mp=os.path.join(ROOT,'seq','manifest.json'); mm=json.load(open(mp))
    mm['variants']=sorted(set(mm.get('variants',[]))|{VAR});mm['mobileVariants']=sorted(set(mm.get('mobileVariants',[]))|{VAR}); json.dump(mm,open(mp,'w'),indent=1)
print('manifest ditulis:',os.path.join(OUT,'manifest.json'))
