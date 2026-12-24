# Portadas verticales 1080x1920. En TikTok van como primeros 3 cuadros del video (NN-tiktok.mp4)
import dib,ep03_cara as e3,ep04_caja as e4,ep05_boton as e5
from dib import *
def base(c,i,w,h,cx,cy):
    f=FO[i];c.set_source_rgb(*f[0]);c.paint()
    for k in range(16):
        a=k*pi/8+.1;c.move_to(cx,cy);c.line_to(cx+2600*cos(a),cy+2600*sin(a));c.line_to(cx+2600*cos(a+.19),cy+2600*sin(a+.19));c.close_path();c.set_source_rgb(*f[1]);c.fill()
    ov(c,w/2,h+(330 if w>h else 60),w*.95,560);tz(c,SU[i],0)
def colores(c):pulpi(c,0,0,1,1,1,0,0,(.2,.9),1,0,.95);ov(c,150,95,22,34);tz(c,(.45,.8,1),8)
def cosq(c):
    pulpi(c,0,0,1.02,1,1,.9,1,(0,0),0,1);bicho(c,'pluma',-330,60,1)
    for k,x,y,r in((1,-430,-250,-.4),(3,420,-270,.3),(4,455,120,.2)):dulce(c,k,x,y,1.35,r)
def cara(c):pulpi(c,0,0,1,1,1,.8,0,(.3,.1),pz={'ojo':(-395,150,-.25,1),'nariz':(400,-180,.4,1.25),'boca':(385,180,.2,1.15)})
def caja(c):
    pulpi(c,0,-130,1,.8,.8,.7,0,(.1,.95));c.save();c.translate(0,470);w,h=235,300
    c.rectangle(-w,-h,2*w,60);tz(c,(.5,.3,.18),12);c.save();c.rectangle(-900,-2000,1800,1940);c.clip();e4.animal(c,'gato',0,-215,1);c.restore()
    c.rectangle(-w,-h+45,2*w,h-45);tz(c,(.86,.6,.34),13);txt(c,'?',0,-115,190,AM);c.restore()
def boton(c):
    pulpi(c,0,-110,1,.92,.92,.9,0,(.1,.95));X,Y=0,420
    ov(c,X,Y+30,255,66);tz(c,(.35,.33,.45),13);ov(c,X,Y,235,60);tz(c,(.78,.78,.86),12);ov(c,X,Y-25,170,48);tz(c,(.68,.14,.12),12);ov(c,X,Y-72,170,52);tz(c,RO,13);ov(c,X-65,Y-90,40,12,-.15);tz(c,(1,1,1),0)
L=[('01-colores',colores,['¡SIN','COLORES!'],0),('02-cosquillas',cosq,['¡NO LE HAGAS','COSQUILLAS!'],1),('03-cara',cara,['¡SE LE CAYÓ','LA CARA!'],3),('04-caja',caja,['¿QUIÉN ESTÁ','EN LA CAJA?'],4),('05-boton',boton,['¡NO TOQUES','ESE BOTÓN!'],2)]
for n,f,l,i in L:
    s=C.ImageSurface(C.FORMAT_RGB24,1080,1920);c=C.Context(s);base(c,i,1080,1920,540,1000)
    c.save();c.translate(540,1080);k=1.0 if n in('02-cosquillas','03-cara') else 1.12;c.scale(k,k);f(c);c.restore()
    for j,q in enumerate(l):txt(c,q,540,330+j*170,175 if j else 140,((1,1,1),AM)[j],1,-.04)
    s.write_to_png(f'../portadas/{n}.png')
