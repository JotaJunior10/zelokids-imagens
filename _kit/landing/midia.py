"""Mídia da landing Protetor de Quina em Rolo (ZeloKids) — fotos WebP q90 e animações WebP q78 720x900 20fps."""
from PIL import Image, ImageFilter, ImageEnhance
import os
U='/mnt/user-data/uploads/ZeloKids_Geral/Artes/'
G=U+'_anuncios-google/2026-11/protetor-quina/'
L=U+'protetor-quina-rolo/landing/pro/'
OUT='/home/claude/lp/landing/final/'
P='protetor-de-quina-landing-'
def load(p): return Image.open(p).convert('RGB')
def crop_ratio(im,r=0.8,cy=0.5,cx=0.5):
    w,h=im.size
    if w/h>r: nw=int(h*r); x=int((w-nw)*cx); return im.crop((x,0,x+nw,h))
    nh=int(w/r); y=int((h-nh)*cy); return im.crop((0,y,w,y+nh))
def foto(im,nome,size=(1200,1500)):
    im=im.resize(size,Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.2,40,2))
    im.save(OUT+P+nome+'.webp','WEBP',quality=90,method=6); return nome
def zoom_frame(im,z,fx,fy,size=(720,900)):
    w,h=im.size; cw,ch=w/z,h/z
    x=max(0,min(w-cw,fx*w-cw/2)); y=max(0,min(h-ch,fy*h-ch/2))
    return im.crop((int(x),int(y),int(x+cw),int(y+ch))).resize(size,Image.LANCZOS)
def ease(t): return t*t*(3-2*t)
def save_anim(frames,durs,nome):
    frames[0].save(OUT+P+nome+'.webp','WEBP',save_all=True,append_images=frames[1:],duration=durs,loop=0,quality=78,method=6)
    return nome
FPS=20; D=1000//FPS
# 1 abertura (foto)
foto(load(G+'uso/zelokids-google-uso-engatinha-protetor-quina-4x5-960.jpg'),'01-abertura-bebe-engatinhando',(960,1200))
# 2 sem -> com (fusão lenta, loop)
sem=crop_ratio(load(L+'sem-protetor-v1.png')); com=crop_ratio(load(U+'_anuncios-google/2026-11/pro/vendidos/v2/v2-qui-quina-v.png'))
sem=sem.resize((720,900),Image.LANCZOS); com=com.resize((720,900),Image.LANCZOS)
fr=[];du=[]
fr.append(sem);du.append(1600)
for i in range(1,31): fr.append(Image.blend(sem,com,ease(i/30)));du.append(D)
fr.append(com);du.append(2600)
for i in range(1,21): fr.append(Image.blend(com,sem,ease(i/20)));du.append(D)
save_anim(fr,du,'02-quina-dura-vira-macia')
# 3 detalhe borda: zoom lento até a quina
im=load(G+'detalhe/zelokids-google-detalhe-borda-protetor-quina-4x5-960.jpg')
fr=[zoom_frame(im,1+0.22*ease(i/100),0.42,0.55) for i in range(101)]; du=[D]*100+[1500]
save_anim(fr,du,'03-espuma-na-quina-zoom')
foto(load(G+'oferta/zelokids-google-v2-rolos-cores-protetor-quina-4x5-960.jpg'),'04-cinco-cores',(960,1200))
# 5 instalar: corte -> colar -> pronto
seq=[crop_ratio(load(G+'detalhe/zelokids-google-detalhe-corte-protetor-quina-4x5-960.jpg')),
     crop_ratio(load(G+'uso/zelokids-google-v2-mae-protetor-quina-4x5-960.jpg')),
     crop_ratio(load(G+'detalhe/zelokids-google-v2-comoda-rosa-protetor-quina-1x1-1200.jpg'),cx=0.45)]
foc=[(0.45,0.55),(0.5,0.6),(0.45,0.5)]
fr=[];du=[]
HOLD=38;FADE=12
for k,im in enumerate(seq):
    for i in range(HOLD):
        fr.append(zoom_frame(im,1+0.06*i/HOLD,*foc[k]));du.append(D)
    if k<2:
        a=fr[-1]
        for i in range(1,FADE+1):
            fr.append(Image.blend(a,zoom_frame(seq[k+1],1.0,*foc[k+1]),ease(i/FADE)));du.append(D)
du[-1]=1800
save_anim(fr,du,'05-instalar-cortar-colar-pronto')
foto(crop_ratio(load(L+'onde-usar-v1.png')),'06-onde-usar-estante',(960,1200))
foto(load(G+'uso/zelokids-google-uso-mesa-protetor-quina-4x5-960.jpg'),'07-crianca-brincando-mesa',(960,1200))
foto(load(G+'oferta/zelokids-google-branco-bege-protetor-quina-hd-1x1-1200.jpg'),'08-rolo-bege',(1000,1000))
for f in sorted(os.listdir(OUT)): print(f, os.path.getsize(OUT+f)//1024,'KB')
