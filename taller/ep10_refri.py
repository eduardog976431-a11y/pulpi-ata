# ¡No abras el refri! Lo abre: salen verduras y se le pegan, cada vez lo cierra y se vuelve a abrir. Remate: ya es una ensalada.
# Seguridad: nadie se mete al refri; Pulpiñata siempre esta afuera.
from dib import *;import dib
N='10-refri'
NA=(1,.52,.1);VE=(.25,.68,.32);VC=(.55,.85,.4);TJ=(.96,.24,.2)
F=[('Carrot','The carrot'),('Tomatoes','The tomatoes'),('Broccoli','The broccoli')]
S=(1.75,5.25,8.75);FIN=12.2
def guion():
    from voz import Guion
    g=Guion();g.en(0);g.pon('titulo2');g.en(.1);g.habla('n','¡No abras el refri!')
    for i,(en,d) in enumerate(F):
        s=S[i];g.en(s);g.pon('fin2');g.pon('abre',i=i,son='golpe');g.en(s+.35);g.pon('pega',i=i,son='pop')
        g.canto(en,[s+.6,s+1.75],[0,1],dice=d);g.en(s+2.75);g.pon('limpia');g.pon('cierra2',i=i,son='golpe')
    g.en(FIN);g.pon('ensalada',son='sube');g.en(FIN+.55);g.habla('p','¡Soy una ensalada!',.35);g.mezcla(N,bpm=120,tr_=5,ritmo=True)
def linea(c,g,col=TI):c.set_source_rgb(*col);c.set_line_width(g);c.stroke()
def zanahoria(c):
    for a in(-.55,0,.55):c.save();c.rotate(a);ov(c,0,-105,13,42);tz(c,VE,8);c.restore()
    c.move_to(-46,-62);c.curve_to(-30,-86,30,-86,46,-62);c.curve_to(50,0,22,90,0,128);c.curve_to(-22,90,-50,0,-46,-62);c.close_path();tz(c,NA,12)
    for x,y,l in((-34,-30,26),(10,-2,24),(-24,30,20),(4,60,14)):c.move_to(x,y);c.line_to(x+l,y+3)
    linea(c,7,(.85,.36,.02));ov(c,-20,-52,8,14,.3);tz(c,(1,.8,.55),0)
def tomate(c):
    ov(c,0,6,80,70);tz(c,TJ,12);ov(c,-38,-16,12,19,.5);tz(c,(1,1,1),0)
    for j in range(5):
        a=-pi/2+j*2*pi/5;c.save();c.translate(0,-50);c.rotate(a+pi/2);c.scale(1,.62);c.move_to(-10,0);c.curve_to(-12,-22,-4,-42,0,-50);c.curve_to(4,-42,12,-22,10,0);c.close_path();c.restore();tz(c,VE,6)
def brocoli(c):
    c.move_to(-30,20);c.line_to(-26,104);c.curve_to(-20,120,20,120,26,104);c.line_to(30,20);c.close_path();tz(c,VC,11)
    for x,y,r in((-78,8,46),(78,8,46),(-46,-46,50),(46,-46,50),(0,-72,52),(0,2,58)):ov(c,x,y,r,r*.92);tz(c,VE,11)
    for x,y,r in((-60,-6,30),(56,-6,30),(-26,-40,34),(30,-42,34),(0,-60,34),(0,0,40)):ov(c,x,y,r,r*.9);tz(c,(.33,.76,.38),0)
    for x,y in((-60,-20),(-16,-66),(36,-56),(60,0),(-8,-8),(22,14),(-34,12)):ov(c,x,y,6,6);tz(c,(.62,.92,.55),0)
V=(zanahoria,tomate,brocoli)
#   lugar en el cuerpo: x, y, tamaño, giro
L=([(62,84,1.0,-1.25)],[(-290,-330,1.0,-.2),(290,-330,1.0,.2)],[(0,-372,1.25,0)])
FX,FY,FW,FH=700,500,345,800   # refri
def puerta(t):
    """0 cerrada, 1 abierta"""
    a=ult('abre',t);z=ult('cierra2',t)
    if ult('ensalada',t):return .9*reb((t-FIN)/.4)
    if a and not(z and z['t']>a['t']):return reb((t-a['t'])/.4)
    if z:
        u=cl((t-z['t'])/.15);return max(1-u,.3+.1*sin(t*45) if t-z['t']>.35 else 0)
    return .34+.1*sin(t*40)
def refri(c,t):
    p=cl(puerta(t),0,1.12);tw=sin(t*46)*7 if p<.5 else 0
    c.save();c.translate(FX+tw,FY);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND)
    if p>.05:   # luz que sale
        c.move_to(20,90);c.line_to(-560*min(1,p+.25),-60);c.line_to(-560*min(1,p+.25),900);c.line_to(20,760);c.close_path();g=C.LinearGradient(20,0,-560*min(1,p+.25),0);g.add_color_stop_rgba(0,1,.97,.6,.6);g.add_color_stop_rgba(1,1,.97,.6,0);c.set_source(g);c.fill()
    c.rectangle(0,0,FW,FH);tz(c,(.42,.8,.78),16);c.rectangle(26,28,FW-52,FH-56);tz(c,(1,.96,.72),10)
    for y in(250,460,650):c.rectangle(26,y,FW-52,16);tz(c,(.75,.88,.95),6)
    # curiosos adentro
    for x,y,f,k in((95,190,1,.72),(235,190,0,.72),(110,405,2,.66),(240,398,1,.7),(170,600,0,.7)):
        c.save();c.translate(x,y+6*sin(t*5+x));c.scale(k,k);V[f](c)
        for q in(-1,1):ov(c,q*22,6,17,19);tz(c,(1,1,1),6);ov(c,q*22-6,8,8,9);tz(c,TI,0)
        c.restore()
    an=p*1.32;w=FW*cos(min(an,1.5));k=70*sin(an)
    c.move_to(FW,0);c.line_to(FW-w,-k*.5);c.line_to(FW-w,FH+k*.5);c.line_to(FW,FH);c.close_path();tz(c,(.5,.88,.85),16)
    if w>90:
        c.move_to(FW-w+4,270);c.line_to(FW-4,270);linea(c,12)
        for a,b in((120,215),(330,480)):c.move_to(FW-w+34,a);c.line_to(FW-w+34,b);linea(c,30);c.move_to(FW-w+34,a);c.line_to(FW-w+34,b);linea(c,14,(1,1,1))
        ov(c,FW-w*.4,150,26*w/FW,26);tz(c,AM,8);ov(c,FW-w*.4,560,30*w/FW,30);tz(c,(1,.55,.7),8)
    else:c.move_to(FW-w,120);c.line_to(FW-w,480);linea(c,20)
    c.restore()
K=.8;X,Y=355,940
def cuadro(c,t):
    en=ult('ensalada',t);a=ult('abre',t);z=ult('cierra2',t);pg=ult('pega',t);n=pg['i']+1 if pg else 0
    fondo(c,t,2 if en else (4,0,1,3)[n]);refri(c,t);sx,sy=respira(t);b=.03*(1-(t%.5)/.5)**2;sy-=b;sx+=b
    if pg and t-pg['t']<.7:q=.26*math.exp(-(t-pg['t'])*7)*cos((t-pg['t'])*24);sy-=q;sx+=q*.7
    if not pg:sx+=.015*sin(t*40)
    if en:q=.2*math.exp(-(t-en['t'])*6)*cos((t-en['t'])*22);sy+=q;sx-=q*.7
    inc=0 if en or(pg and not(z and z['t']>pg['t'])) else -.05+.02*sin(t*12);SX,SY=K*sx,K*sy
    if en:mi=(sin(t*2)*.25,.05)
    elif pg and t-pg['t']<1.7:mi=((.25,.8),(0,-1),(0,-1))[n-1]
    else:mi=(1,.05)
    bo=max(hablando(t),.75 if pg and t-pg['t']<.35 else(.45 if not a else 0))
    pulpi(c,X,Y,t,SX,SY,bo,0,mi,0,parpadea(t) if t>1 else 0,0,inc,{'nariz':None} if n>0 else {})
    c.save();c.translate(X,Y+280);c.rotate(inc);c.scale(SX,SY);c.translate(0,-280)
    for i in range(n):
        u=t-ult('pega',t,i=i)['t']
        for x,y,s,r in L[i]:
            e=s*(1+.35*math.exp(-u*6)*cos(u*22));c.save();c.translate(x,y);c.rotate(r+.05*sin(t*5+x));c.scale(e*(1+.1*math.exp(-u*5)),e);V[i](c);c.restore()
    c.restore()
    if a and 0<=t-a['t']<.35:   # va volando del refri a Pulpiñata
        i=a['i'];u=(t-a['t'])/.35
        for x,y,s,r in L[i]:
            x1,y1=X+x*K,Y+280+(y-280)*K;x0,y0=FX+170,FY+380;c.save();c.translate(x0+(x1-x0)*u,y0+(y1-y0)*u-260*4*u*(1-u)*.6);c.rotate(r+(1-u)*7);c.scale(s*K*(.7+.3*u),s*K*(.7+.3*u));V[i](c);c.restore()
    if en:   # plato de ensalada
        u=reb((t-en['t'])/.5);yy=1920+(1215-1920)*u
        c.save();c.translate(X+25,yy);c.scale(.9,1)
        for j in range(9):
            x=-330+j*82;ov(c,x,-8+14*(j%2),66,58,.3*(j%3-1));tz(c,(VC,(.42,.78,.36))[j%2],11)
        c.move_to(-400,20);c.curve_to(-370,300,-190,330,0,330);c.curve_to(190,330,370,300,400,20);c.close_path();tz(c,(1,1,1),15)
        c.move_to(-372,110);c.curve_to(-200,150,200,150,372,110);linea(c,22,AZ);c.restore()
    if t<S[0]:txt(c,'¡NO ABRAS',540,170,165,(1,1,1),1,-.03);txt(c,'EL REFRI!',540,330,185,AM,1,-.03)
    palabra(c,t)
    if z and not en and not(a and a['t']>z['t']) and z['i']<2:txt(c,'¡CIÉRRALO!',540,200,160,(1,1,1),reb((t-z['t'])/.35),.03*sin(t*30))
    if en:txt(c,'¡SOY UNA',540,160,140,(1,1,1),reb((t-en['t']-.35)/.4),-.03);txt(c,'ENSALADA!',540,305,175,AM,reb((t-en['t']-.45)/.4),-.03)
def portada():
    dib.EV[:]=[dict(tipo='abre',t=0,i=0),dict(tipo='pega',t=0,i=2),dict(tipo='limpia',t=.1),dict(tipo='pega',t=.01,i=0)];s,c=lienzo();t=1.4
    fondo(c,t,4);c.save();c.translate(0,110);refri(c,t);pulpi(c,X,Y,t,K*1.05,K*1.05,.9,0,(1,.05),0,0,0,-.04);c.restore()
    txt(c,'¡NO ABRAS',540,250,175,(1,1,1),1,-.04);txt(c,'EL REFRI!',540,435,215,AM,1,-.04);s.write_to_png('../portadas/10-refri.png')
if __name__=='__main__':
    if sys.argv[1]=='portada':portada()
    else:principal(N,guion,cuadro)
