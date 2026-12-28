# Figuras: cada parpadeo le cambia la forma del ojo. Empieza SIN introduccion: el ojo ya esta raro en el cuadro 1
from dib import *;import dib
N='07-ojo'
F=[('Square','A square'),('Triangle','A triangle'),('Star','A star'),('Heart','A heart'),('Circle','A circle')]
FN=[4,1,5,3,2]
def guion():
    from voz import Guion
    g=Guion()
    for i,(en,d) in enumerate(F):
        s=2.5*i;g.en(s);g.pon('ojo',i=i,son='pop' if i<4 else 'pop ding');g.canto(en,[s+.5,s+1.5],[0,1],dice=d);g.en(s+2.25);g.pon('limpia');g.pon('cierra')
    g.en(12.5);g.pon('ojo',i=0,son='boing');g.pon('otra');g.en(12.75);g.habla('p','¡Otra vez!');g.en(14.4)
    g.mezcla(N,bpm=120,tr_=2,ritmo=True)
def forma(c,k,r):
    c.new_sub_path()
    if k==0:
        q=r*.93;e=r*.2
        for a,b,an in((q-e,-q+e,-pi/2),(q-e,q-e,0),(-q+e,q-e,pi/2),(-q+e,-q+e,pi)):c.arc(a,b,e,an,an+pi/2)
    elif k==1:
        for a in(-pi/2,pi/6,5*pi/6):c.line_to(cos(a)*r*1.28,sin(a)*r*1.28+r*.2)
    elif k==2:
        for j in range(10):a=-pi/2+j*pi/5;q=r*(1.28 if j%2==0 else .66);c.line_to(cos(a)*q,sin(a)*q)
    elif k==3:
        c.move_to(0,r*1.12);c.curve_to(-r*2.05,-r*.1,-r*1.0,-r*1.6,0,-r*.62);c.curve_to(r*1.0,-r*1.6,r*2.05,-r*.1,0,r*1.12)
    else:c.arc(0,0,r,0,2*pi)
    c.close_path()
def ojo(c,k,x,y,sx,sy,mi,e,rot=0):
    if e<.03:return
    c.save();c.translate(x,y);c.scale(sx*e,sy*e);c.rotate(rot);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND)
    for a in(-.4,0,.4):c.move_to(sin(a)*150,-cos(a)*(135 if k!=3 else 95));c.line_to(sin(a)*200,-cos(a)*205);c.set_source_rgb(*TI);c.set_line_width(12);c.stroke()
    forma(c,k,150);tz(c,(1,1,1),14);c.translate(mi[0]*22,mi[1]*22)
    forma(c,k,86);tz(c,(.1,.68,.85) if k!=3 else (.97,.3,.45),12);forma(c,k,46);tz(c,TI,0)
    ov(c,-24,-26,20,20);tz(c,(1,1,1),0);ov(c,24,22,9,9);tz(c,(1,1,1),0);c.restore()
def adorno(c,k,t,u):
    # figuras iguales flotando a los lados: refuerza la palabra
    col=((.62,.5,.95),(.98,.55,.2),AM,(.97,.3,.45),AZ)[k]
    for j,(x,y) in enumerate(((130,560),(955,610),(105,1330),(975,1290),(300,1560),(780,1575))):
        e=reb((u-.12*j)/.5)
        if e<.03 or u<.12*j or(t<2.2 and j>3):continue
        c.save();c.translate(x,y+sin(t*3+j)*14);c.rotate(sin(t*2+j)*.2);c.scale(e,e);forma(c,k,52+8*(j%2));tz(c,col,10);c.restore()
def cuadro(c,t):
    h=ult('ojo',t) or dict(i=0,t=0);k=h['i'];u=t-h['t'];ini=t<1;ot=ult('otra',t)
    fondo(c,t,FN[k]);sx,sy=respira(t);z=.03*(1-(t%.5)/.5)**2;sy-=z;sx+=z;dx=dy=inc=0
    if u<.6 and not ini:q=.2*math.exp(-u*7)*cos(u*24);sy+=q;sx-=q*.7
    if k==0:dx=round(sin(t*pi*2))*16;inc=round(sin(t*pi*2))*.035          # tieso, como robot
    elif k==1:dy=-60*abs(sin(u*pi*2))*(u<2)
    elif k==2:inc=.07*sin(u*pi*2)
    elif k==3:q=.045*abs(sin(u*pi*2));sx+=q;sy+=q
    ce=ult('cierra',t);cer=ce and ce['t']>h['t'];X,Y=540+dx,900+dy
    bo=max(hablando(t),.6 if k==3 or(k==4 and u<2.2) else(.35 if u<.4 else 0))
    adorno(c,k,t,u if not ini else u+.9)
    pulpi(c,X,Y,t,sx,sy,bo,0,(0,0),0,0,0,inc,{'ojo':None})
    c.save();c.translate(X,Y+280);c.rotate(inc);c.scale(sx,sy);c.translate(0,-280)
    if cer:
        ov(c,0,-95,142,142);tz(c,AM,13);c.new_sub_path();c.arc(0,-50,88,pi*1.15,pi*1.85);c.set_line_width(16);c.set_source_rgb(*TI);c.stroke()
    else:
        e=1 if ini else reb(u/.5);ojo(c,k,0,-100,1,1,(sin(t*2.2),.35*cos(t*1.7)),1.08*e,.12*sin(u*6) if k==2 else 0)
    ov(c,0,62,60,46);tz(c,(.98,.42,.3),12)
    for q in(-1,1):ov(c,q*22,66,9,13);tz(c,TI,0)
    c.restore();palabra(c,t)
    if t<2.2:txt(c,'¿QUÉ LE PASÓ',540,1450,120,(1,1,1),1,-.02);txt(c,'A SU OJO?',540,1580,140,AM,1,-.02)
    if ot:txt(c,'¡OTRA VEZ!',540,190,160,AM,reb((t-ot['t'])/.4))
def portada():
    s,c=lienzo();fondo(c,.6,4);c.save();c.translate(540,1010);c.scale(1.1,1.1);c.translate(-540,-900)
    pulpi(c,540,900,.7,1,1,.7,0,(0,0),0,0,0,0,{'ojo':None});ojo(c,0,540,800,1,1,(0,.2),1.2);ov(c,540,962,60,46);tz(c,(.98,.42,.3),12)
    for q in(-1,1):ov(c,540+q*22,966,9,13);tz(c,TI,0)
    c.restore()
    for k,x,y in((3,165,1590),(2,540,1640),(1,915,1590)):
        c.save();c.translate(x,y);forma(c,k,88);tz(c,((.97,.3,.45),AM,(.98,.55,.2))[3-k],13);c.restore()
    txt(c,'¿QUÉ LE PASÓ',540,240,160,(1,1,1),1,-.04);txt(c,'A SU OJO?',540,415,200,AM,1,-.04);s.write_to_png('../portadas/07-ojo.png')
if __name__=='__main__':
    if sys.argv[1]=='portada':portada()
    else:principal(N,guion,cuadro)
