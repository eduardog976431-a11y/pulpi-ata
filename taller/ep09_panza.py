# Adivina: ¿quien esta en mi panza? Silueta en la panza desde el cuadro 1, circulo que se cierra para contestar, y sale.
from dib import *;import dib
N='09-panza'
VE=(.36,.78,.38);VC=(.72,.93,.55);NA=(1,.56,.12)
F=[('Bunny','The bunny'),('Fish','The fish'),('Sock','The sock')]
S=[(0,1.75,2.75),(5.2,6.0,7.2),(9.7,10.5,11.7)]  # entra, empieza el reloj, se revela
def guion():
    from voz import Guion
    g=Guion()
    for i,(a,r,v) in enumerate(S):
        g.en(a);g.pon('entra',i=i,son='boing' if i else None);g.en(a+(.08 if i==0 else .3))
        if i==0:g.pon('titulo2')
        g.habla('p',('¿Quién está en mi panza?','¿Y ahora quién?','¿Y esto qué es?')[i]);g.en(r);g.pon('reloj',i=i,h=v)
        g.en(v-.02);g.pon('revela',i=i,son='pop');g.canto(F[i][0],[v+.35,v+1.45],[0,1],dice=F[i][1])
        if i<2:g.en(S[i+1][0]-.03);g.pon('limpia')
    g.en(14.2);g.pon('limpia');g.pon('remate');g.habla('p','¡Es mi calcetín!',.3);g.mezcla(N,bpm=120,tr_=0,ritmo=True)
def conejo(c,t):
    # antes era una rana: "frog" se oia como groseria en el revisor; no usarla
    w=sin(t*6)*.08;GR=(.93,.9,.98);RS=(1,.68,.78)
    for q in(-1,1):
        c.save();c.translate(q*34,-34);c.rotate(q*(.2+w));ov(c,0,-52,25,58);tz(c,GR,10);ov(c,0,-50,11,38);tz(c,RS,0);c.restore()
    for q in(-1,1):ov(c,q*46,92,36,16);tz(c,GR,9)
    ov(c,0,28,88,74);tz(c,GR,11)
    for q in(-1,1):
        ov(c,q*34,10,14,18);tz(c,TI,0);ov(c,q*34-4,3,5,6);tz(c,(1,1,1),0);ov(c,q*60,40,14,9);tz(c,RS,0)
    c.rectangle(-13,52,26,24);tz(c,(1,1,1),6);c.move_to(0,52);c.line_to(0,76);c.set_source_rgb(*TI);c.set_line_width(5);c.stroke()
    c.move_to(-26,46);c.curve_to(-20,58,-4,58,0,48);c.curve_to(4,58,20,58,26,46);c.set_line_width(8);c.stroke();ov(c,0,36,13,9);tz(c,(1,.45,.55),6)
def pez(c,t):
    w=sin(t*10)*14
    c.move_to(-62,0);c.line_to(-132,-62+w);c.curve_to(-108,-15,-108,15,-132,62+w);c.close_path();tz(c,AM,11)
    c.move_to(-30,-56);c.curve_to(-10,-112,40,-108,48,-54);c.close_path();tz(c,AM,10)
    ov(c,18,0,96,68);tz(c,AM,11)
    c.save();ov(c,18,0,90,62);c.clip()
    for x in(-30,22):ov(c,x,0,13,75);tz(c,AZ,0)
    c.restore();ov(c,68,-16,19,19);tz(c,(1,1,1),6);ov(c,72,-16,9,9);tz(c,TI,0)
    c.move_to(78,24);c.curve_to(88,32,98,30,102,20);c.set_source_rgb(*TI);c.set_line_width(8);c.stroke()
def calcetin(c,t):
    def p():
        c.move_to(-48,-112);c.line_to(38,-112);c.line_to(38,10);c.curve_to(48,36,112,28,116,72);c.curve_to(118,112,80,112,50,110);c.line_to(-10,110);c.curve_to(-52,108,-50,60,-48,20);c.close_path()
    p();c.set_source_rgb(*AZ);c.fill();c.save();p();c.clip()
    for y in(-62,-14,34):c.rectangle(-60,y,130,22);c.set_source_rgb(*BL);c.fill()
    ov(c,104,84,40,52);tz(c,RO,9);ov(c,-44,96,42,46);tz(c,RO,9);c.restore()
    p();c.set_source_rgb(*TI);c.set_line_width(12);c.stroke();c.rectangle(-58,-130,106,36);tz(c,AM,11)
B=(conejo,pez,calcetin)
def animal(c,i,x,y,s,r,t,negro=False):
    if s<.03:return
    c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND)
    if negro:c.push_group();B[i](c,t);g=c.pop_group();c.set_source_rgb(*TI);c.mask(g)
    else:B[i](c,t)
    c.restore()
PZ={'ojo':(0,-103,0,.57),'nariz':(0,-163,0,.52),'boca':(0,-236,0,.6)}
VY,VR=128,146
def panza(c,X,Y,sx,sy,inc,i,t,vista,reloj):
    c.save();c.translate(X,Y+280);c.rotate(inc);c.scale(sx,sy);c.translate(0,VY-280)
    ov(c,0,0,VR,VR);tz(c,(1,.93,.8),16);c.save();ov(c,0,0,VR-8,VR-8);c.clip()
    w=t*7
    if i is not None:
        if not vista:animal(c,i,sin(w)*16,abs(sin(w*.5))*-16+6,.98,sin(w)*.14,t,True)
        else:ov(c,0,0,VR,VR);tz(c,(.72,.9,1),0)
    c.restore()
    if i is not None and not vista:txt(c,'?',8,14,130,(1,1,1),1+.12*sin(t*8))
    if reloj is not None:
        c.set_line_width(26);c.set_line_cap(C.LINE_CAP_ROUND);c.arc(0,0,VR+4,-pi/2,1.5*pi);c.set_source_rgb(*TI);c.stroke()
        if reloj<.99:c.set_line_width(16);c.arc(0,0,VR+4,-pi/2+2*pi*reloj,1.5*pi);c.set_source_rgb(*AM);c.stroke()
    c.restore()
def cuadro(c,t):
    en=ult('entra',t) or dict(i=0,t=0);i=en['i'];re=ult('revela',t,i=i);rl=ult('reloj',t,i=i);rm=ult('remate',t)
    fondo(c,t,(4,0,1)[i] if not re else (2,1,3)[i]);sx,sy=respira(t);z=.03*(1-(t%.5)/.5)**2;sy-=z;sx+=z;inc=.03*sin(t*7) if not re else 0
    for e in(en if i else None,re):
        if e and t-e['t']<.7:q=.24*math.exp(-(t-e['t'])*7)*cos((t-e['t'])*24);sy+=q;sx-=q*.7
    X,Y=540,930;SX,SY=1.12*sx,1.12*sy
    if re:mi=(0,.2)
    else:mi=(sin(t*3)*.3,1)
    pulpi(c,X,Y,t,SX,SY,max(hablando(t),.6 if re and t-re['t']<.5 else 0),0,mi,0,0 if t<1 else parpadea(t),0,inc,PZ)
    u=t-re['t'] if re else 0;fu=re and u>1.95
    panza(c,X,Y,SX,SY,inc,None if re else i,t,False,cl((t-rl['t'])/(rl['h']-rl['t'])) if rl and not re else None)
    # los que ya salieron se quedan con el
    if i>0 or fu:
        s=cl((t-S[0][2]-1.95)/.4);x=540+(215-540)*s;y=1050+(1445-1050)*s-300*4*s*(1-s)*.6;animal(c,0,x,y-12*abs(sin(t*pi*2)),1.75-.65*s,0,t)
    if i>1 or(i==1 and fu):
        s=cl((t-S[1][2]-1.95)/.4);x=540+(870-540)*s;y=1050+(1450-1050)*s-300*4*s*(1-s)*.6
        ov(c,x,y,190,165);c.set_source_rgba(.55,.85,1,.55*s);c.fill();animal(c,1,x,y+8*sin(t*5),1.75-.68*s,0,t)
    if re and not(fu and i<2):
        e=reb(u/.45);v=reb((t-rm['t'])/.45) if rm else 0;animal(c,i,540+20*v,1055-120*e-435*v,1.75*e-.75*v,.08*sin(t*9),t)  # al final se lo pone de gorro
    palabra(c,t)
    if t<2.65:txt(c,'¿QUIÉN ESTÁ',540,170,140,(1,1,1),1,-.03);txt(c,'EN MI PANZA?',540,310,155,AM,1,-.03)
    elif not re and i:txt(c,('','¿Y AHORA QUIÉN?','¿Y ESTO?')[i],540,200,140 if i==1 else 190,(1,1,1),reb((t-en['t'])/.4),-.03)
    if rm:txt(c,'¡MI CALCETÍN!',540,200,132,AM,reb((t-rm['t'])/.4),-.03)
def portada():
    s,c=lienzo();fondo(c,.6,4);c.save();c.translate(540,1110);c.scale(1.02,1.02);c.translate(-540,-930)
    pulpi(c,540,930,.7,1.12,1.12,.5,0,(0,1),0,0,0,0,PZ);panza(c,540,930,1.12,1.12,0,0,.1,False,None);c.restore()
    txt(c,'¿QUIÉN ESTÁ',540,240,165,(1,1,1),1,-.04);txt(c,'EN MI PANZA?',540,415,190,AM,1,-.04);s.write_to_png('../portadas/09-panza.png')
if __name__=='__main__':
    if sys.argv[1]=='portada':portada()
    else:principal(N,guion,cuadro)
