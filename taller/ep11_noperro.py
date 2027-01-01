# ¡Esto NO es un perro! Animales disfrazados de perro: la mascara se va resbalando y cae. El tercero SI es un perro.
# Invitacion como remate: el perro ladra y la narradora traduce. RED=tiktok cambia el texto.
from dib import *;import dib,os
from ep04_caja import animal as _an
RED=os.environ.get('RED','youtube');TK=RED=='tiktok';N='11-noperro'+('-tiktok' if TK else '')
LETRA=('¡SÍGUENOS!','Dice que nos sigas.') if TK else ('¡SUSCRÍBETE!','Dice que te suscribas.')
CA=(.72,.48,.3);CO=(.45,.28,.17);RS=(1,.68,.76);ME=(.86,.42,.12);LE=(1,.78,.3)
F=[('Pig',"It's a pig"),('Lion',"It's a lion"),('Dog',"It's a dog")]
E0=(0,4.75,8.95);R=(1.95,6.15,11.75)
def guion():
    from voz import Guion
    g=Guion();g.en(0);g.pon('entra',i=0);g.en(.1);g.habla('n','¡Esto no es un perro!')
    for i in range(3):
        if i:
            g.en(E0[i]);g.pon('limpia');g.pon('entra',i=i,son='boing');g.en(E0[i]+.35);g.habla('n',('','¿Y este?','¡Este tampoco es un perro!')[i])
        if i==2:g.en(10.75);g.pon('guau',son=None);g.habla('a','¡Guau, guau!',.05,libre=True,tono=.95)
        g.en(R[i]);g.pon('cae',i=i,son='pop' if i<2 else 'ding');g.canto(F[i][0],[R[i]+.4,R[i]+1.5],[0,1],dice=F[i][1])
    g.en(14.25);g.pon('limpia');g.pon('final');g.habla('n',LETRA[1],.35);g.mezcla(N,bpm=120,tr_=2,ritmo=True)
def ojos(c,y=-145,s=58,cer=0):
    for q in(-1,1):
        ov(c,q*s,y,34,38);tz(c,(1,1,1),8);ov(c,q*s-4,y+5,17,20);tz(c,TI,0);ov(c,q*s+2,y-3,6,6);tz(c,(1,1,1),0)
def puerco(c,t):
    c.move_to(112,60);c.curve_to(160,50,170,100,140,104);c.curve_to(120,104,130,70,172,76);c.set_source_rgb(*TI);c.set_line_width(13);c.stroke()
    ov(c,0,60,125,150);tz(c,RS,12)
    for q in(-1,1):c.move_to(q*130,-190);c.curve_to(q*150,-290,q*110,-285,q*40,-235);c.close_path();tz(c,(1,.55,.66),12)
    ov(c,0,-120,152,130);tz(c,RS,13);ojos(c);ov(c,0,-70,62,46);tz(c,(1,.52,.64),12)
    for q in(-1,1):ov(c,q*22,-70,10,16);tz(c,TI,0);ov(c,q*112,-80,24,16);tz(c,(1,.5,.6),0)
    c.move_to(-38,-14);c.curve_to(-20,8,20,8,38,-14);c.set_source_rgb(*TI);c.set_line_width(10);c.stroke()
def leon(c,t):
    c.move_to(110,90);c.curve_to(190,90,170,0,205,-10);c.set_source_rgb(*TI);c.set_line_width(30);c.stroke();c.move_to(110,90);c.curve_to(190,90,170,0,205,-10);c.set_source_rgb(*LE);c.set_line_width(14);c.stroke();ov(c,208,-18,26,30);tz(c,ME,9)
    ov(c,0,60,118,150);tz(c,LE,12)
    for k in range(14):a=k*2*pi/14+.04*sin(t*5);ov(c,cos(a)*158,-120+sin(a)*146,50,50);tz(c,ME,11)
    ov(c,0,-120,160,146);tz(c,ME,0)
    for q in(-1,1):ov(c,q*92,-222,34,34);tz(c,LE,11);ov(c,q*92,-220,15,15);tz(c,RS,0)
    ov(c,0,-116,124,112);tz(c,LE,12);ojos(c,-142,50)
    c.move_to(-26,-98);c.line_to(26,-98);c.line_to(0,-70);c.close_path();tz(c,TI,8)
    c.move_to(0,-70);c.curve_to(-5,-38,-45,-38,-50,-58);c.move_to(0,-70);c.curve_to(5,-38,45,-38,50,-58);c.set_source_rgb(*TI);c.set_line_width(10);c.stroke()
    for q in(-1,1):
        for z in(0,1):ov(c,q*(62+z*20),-72+z*12,5,5);tz(c,TI,0)
def mascara(c,t):
    # diadema con orejas y hocico de carton
    c.new_sub_path();c.arc(0,-120,152,pi*1.08,pi*1.92);c.set_source_rgb(*TI);c.set_line_width(32);c.stroke();c.new_sub_path();c.arc(0,-120,152,pi*1.08,pi*1.92);c.set_source_rgb(*CA);c.set_line_width(14);c.stroke()
    for q in(-1,1):ov(c,q*160,-120,46,104,-q*.15+sin(t*9)*.1);tz(c,CO,12)
    c.move_to(-150,-95);c.line_to(-60,-70);c.move_to(150,-95);c.line_to(60,-70);c.set_source_rgb(*TI);c.set_line_width(7);c.stroke()
    ov(c,0,-52,92,66);tz(c,(.93,.78,.62),12);ov(c,0,-88,32,23);tz(c,TI,0);ov(c,-10,-95,9,6);tz(c,(1,1,1),0)
    c.move_to(0,-66);c.curve_to(-5,-30,-45,-30,-52,-50);c.move_to(0,-66);c.curve_to(5,-30,45,-30,52,-50);c.set_source_rgb(*TI);c.set_line_width(9);c.stroke()
AX,AY,AS=715,945,1.75
def dibuja(c,i,t,dx=0,sx=1,sy=1,r=0):
    c.save();c.translate(AX+dx,AY+370);c.rotate(r);c.scale(AS*sx,AS*sy);c.translate(0,-370/AS);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND)
    ov(c,0,212,150,20);c.set_source_rgba(*TI,.2);c.fill()
    if i==2:_an(c,'perro',0,0,t)
    else:(puerco,leon)[i](c,t)
def letrero(c,i,listo,t):
    c.save();c.translate(0,112);c.rotate(.04*sin(t*4));c.rectangle(-92,-40,184,80);tz(c,(1,1,1) if not listo else (.72,.95,.66),10)
    if not listo:txt(c,'PERRO',0,2,54,AM);
    elif i<2:
        txt(c,'PERRO',0,2,54,AM);c.move_to(-88,30);c.line_to(88,-30);c.set_source_rgb(*RO);c.set_line_width(16);c.stroke()
    else:
        c.move_to(-34,4);c.line_to(-8,26);c.line_to(38,-24);c.set_source_rgb(.15,.6,.25);c.set_line_width(18);c.stroke()
    c.restore()
def cuadro(c,t):
    e=ult('entra',t) or dict(i=0,t=0);i=e['i'];u=t-e['t'];ca=ult('cae',t,i=i);v=t-ca['t'] if ca else 0;fi=ult('final',t);gu=ult('guau',t)
    fondo(c,t,((1,3),(4,1),(0,2))[i][1 if ca else 0]);b=.03*(1-(t%.5)/.5)**2;sx,sy=1+b,1-b
    if ca and v<.7:q=.2*math.exp(-v*7)*cos(v*24);sy+=q;sx-=q*.7
    dx=0 if i==0 else 760*(1-reb(cl(u/.45)));r=0
    jala=i==2 and not ca and 1.7<u<2.75   # le jala las orejas y no salen
    if jala:sx+=.09*abs(sin(t*18));r=-.04
    for g in(gu,fi):
        if g and i==2 and 0<t-g['t']<.55:sy+=.1*abs(sin((t-g['t'])*12))
    # el que se va
    if i and u<.3:dibuja(c,i-1,t,-1100*u/.3*0+900*(u/.3)**2);c.restore()
    dibuja(c,i,t,dx,sx,sy,r)
    letrero(c,i,ca,t)
    if i<2:
        if not ca:
            k=cl(u/(R[i]-E0[i]));c.save();c.translate(6*sin(t*16)*k,46*k*k);c.rotate((.05+.26*k*k)*(1 if i==0 else -1)+.03*sin(t*16));mascara(c,t);c.restore()
        elif v<.9:
            c.save();c.translate((1 if i==0 else -1)*-150*v,46-260*v+900*v*v);c.rotate((1 if i==0 else -1)*(.31+5*v));mascara(c,t);c.restore()
    c.restore()
    # Pulpiñata, a la izquierda
    X,Y=235,965;K=.56;p,s=respira(t);bo=.8 if ca and v<.7 else 0
    if fi:mi=(.3,0)
    elif i==2 and ca:mi=(.9,-.1)
    else:mi=(1,-.05)
    if jala:X+=34*abs(sin(t*18))*-1+60
    pulpi(c,X,Y+(-70*abs(sin(v*9)) if ca and v<.7 else 0),t,K*(p+b),K*(s-b),bo,0,mi,0,parpadea(t) if t>1 else 0,0,-.05 if jala else .05)
    palabra(c,t)
    if i==0 and not ca:txt(c,'¡ESTO NO ES',540,170,150,(1,1,1),1,-.03);txt(c,'UN PERRO!',540,325,185,AM,1,-.03)
    elif i==1 and not ca:txt(c,'¿Y ESTE?',540,210,200,(1,1,1),reb((u-.1)/.4),-.03)
    elif i==2 and gu and not ca:txt(c,'¡GUAU, GUAU!',540,210,170,AM,reb((t-gu['t'])/.3),.03*sin(t*20))
    elif i==2 and not ca:txt(c,'¡TAMPOCO!',540,210,190,(1,1,1),reb((u-.3)/.4),-.03)
    if fi:w=t-fi['t'];txt(c,'GUAU =',540,160,130,(1,1,1),reb(w/.35),-.03);txt(c,LETRA[0],540,310,165,AM,reb((w-.35)/.4),-.03)
PORT=C.ImageSurface.create_from_png('../portadas/11-noperro.png') if TK and len(sys.argv)>1 and sys.argv[1]=='video' else None
def cuadro_(c,t):
    if PORT and t<.099:c.set_source_surface(PORT,0,0);c.paint();return
    cuadro(c,t)
def portada():
    s,c=lienzo();fondo(c,.6,1);c.save();c.translate(0,130);dibuja(c,0,.3);letrero(c,0,None,.3);c.translate(0,14);c.rotate(.14);mascara(c,.3);c.restore()
    pulpi(c,235,965,.7,.56,.56,.7,0,(1,-.05),0,0,0,.05);c.restore()
    txt(c,'¡ESTO NO ES',540,245,165,(1,1,1),1,-.04);txt(c,'UN PERRO!',540,420,210,AM,1,-.04);s.write_to_png('../portadas/11-noperro.png')
if __name__=='__main__':
    if sys.argv[1]=='portada':portada()
    else:principal(N,guion,cuadro_)
