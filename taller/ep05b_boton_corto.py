# Version corta del boton: 4 palabras, primer golpe antes de 2 s y el chiste final ES la invitacion
# python3 ep05b_boton_corto.py voz|hoja|video   (variable RED=tiktok cambia "SUSCRÍBETE" por "SÍGUENOS")
import os
from ep05_boton import *;import ep05_boton as e5,dib
RED=os.environ.get('RED','youtube');N='05b-boton-corto'+('-tiktok' if RED=='tiktok' else '')
LETRA,DICE=('SÍGUENOS','¡Este botón sí! ¡Síguenos!') if RED=='tiktok' else ('SUSCRÍBETE','¡Este botón sí! ¡Suscríbete!')
OR=[0,1,2,4]
def guion():
    from voz import Guion
    g=Guion();g.en(0);g.pon('titulo',txt='¡NO TOQUES|ESE BOTÓN!');g.pon('boton',i=0);g.en(.05);g.habla('n','¡No toques ese botón!')
    for j,i in enumerate(OR):
        k,_,en=BT[i];s=1.6+2.5*j
        if j:g.en(s-.3);g.pon('boton',i=i)
        g.en(s);g.pon('aprieta',i=i,son='golpe');g.pon('fin_titulo')
        g.pon('modo',k=k,son={'big':'sube','small':'baja','up':'sube','fast':'sube'}[k])
        g.canto(en,[s+.4,s+1.4],[0,1],dice='Up' if en=='Up' else 'So '+en.lower());g.en(s+2.2);g.pon('limpia')
        if k in('small','fast'):g.pon('modo',k='normal',son='pop')
    g.en(11.6);g.pon('final',son='boing');g.en(11.75);g.habla('n',DICE,.55);g.pon('aprieta',i=0,son='golpe');g.pon('fiesta',.75,son='ding sube')
    g.mezcla(N,bpm=120,tr_=5,ritmo=True)
def pulgar(c,x,y,s,r):
    c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);c.set_line_join(C.LINE_JOIN_ROUND)
    c.move_to(-30,60);c.line_to(-30,-10);c.curve_to(-5,-30,0,-60,0,-85);c.curve_to(25,-95,42,-70,30,-28);c.line_to(72,-28);c.curve_to(92,-20,88,60,58,60);c.close_path();tz(c,AM,11)
    c.rectangle(-72,-18,36,84);tz(c,AZ,11);c.restore()
PORT=C.ImageSurface.create_from_png('../portadas/05-boton.png') if RED=='tiktok' else None
def cuadro_(c,t):
    if PORT and t<.099:c.set_source_surface(PORT,0,0);c.paint();return  # TikTok usa el inicio como portada
    f=ult('final',t)
    if not f:return cuadro(c,t)
    u=t-f['t'];a=ult('aprieta',t);p=18 if a and a['t']>f['t'] and t-a['t']<.25 else 0;z=ult('fiesta',t)
    fondo(c,t,1);sx,sy=respira(t);bt=.035*(1-(t%.5)/.5)**2
    pulpi(c,540,790,t,.92*(sx+bt),.92*(sy-bt),max(hablando(t),.75 if z else .45),1 if z else 0,(.1,.95))
    e=reb(u/.6);X,Y=540,1400
    c.save();c.translate(X,Y);c.scale(max(.01,e),max(.01,e)*(1+(0 if z else .03*sin(t*12))))
    def caja(y,h,col):
        c.new_sub_path();w=430;r=70
        for q,s,b in((w-r,-h+r,-pi/2),(w-r,h-r,0),(-w+r,h-r,pi/2),(-w+r,-h+r,pi)):c.arc(q,y+s,r,b,b+pi/2)
        c.close_path();tz(c,col,14)
    caja(32,100,(.62,.12,.1));caja(p,100,RO);txt(c,LETRA,0,p,135,(1,1,1));c.restore()
    if z:
        w=t-z['t']
        for j in range(8):
            an=-pi/2+(j-3.5)*.38;d=1-math.exp(-4*w);pulgar(c,X+cos(an)*640*d,Y-60+sin(an)*560*d+260*w*w,.7*reb(w/.3),(j-3.5)*.18+sin(t*9+j)*.15)
    txt(c,'¡ESTE BOTÓN SÍ!',540,215,128,AM,reb(u/.5),-.03)
if __name__=='__main__':dib.principal(N,guion,cuadro_)
