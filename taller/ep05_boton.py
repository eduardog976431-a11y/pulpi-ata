from dib import *;import dib
N='05-boton'
BT=[('big',RO,'Big'),('small',AZ,'Small'),('up',(.25,.75,.45),'Up'),('down',AM,'Down'),('fast',(1,.5,.15),'Fast'),('slow',(.63,.3,.9),'Slow')]
def guion():
    from voz import Guion
    g=Guion();g.en(0);g.pon('titulo',txt='¡NO TOQUES|ESE BOTÓN!');g.pon('boton',i=0);g.en(.15);g.habla('n','¡No toques ese botón!')
    for i,(k,_,en) in enumerate(BT):
        s=2.5+3*i;g.en(s-.35);g.pon('boton',i=i);g.en(s);g.pon('aprieta',i=i,son='golpe');g.pon('fin_titulo')
        g.pon('modo',k=k,son={'big':'sube','small':'baja','up':'sube','down':'baja boing','fast':'sube','slow':'baja'}[k])
        g.canto(en,[s+.5,s+1.5],[0,1],dice={'Up':'Up','Down':'Down'}.get(en,'So '+en.lower()));g.en(s+2.3);g.pon('limpia')
        if k in('small','down','slow'):g.pon('modo',k='normal',son='pop')
    g.en(20.4);g.pon('boton',i=0);g.habla('p','Uno más.');g.en(21.5);g.pon('aprieta',i=0,son='golpe');g.pon('modo',k='enorme',son='sube sube')
    g.en(22);g.habla('n','¡Muy, muy big!',.9)
    g.mezcla(N,bpm=120,tr_=5,ritmo=True)
ES={'normal':(1,0),'big':(1.32,0),'small':(.38,0),'up':(.9,-330),'down':(1,0),'fast':(.9,0),'slow':(.9,0),'enorme':(2.9,350)}
def cuadro(c,t):
    m=[e for e in dib.EV if e['tipo']=='modo' and e['t']<=t];k=m[-1]['k'] if m else 'normal';k0=m[-2]['k'] if len(m)>1 else 'normal';dt=t-m[-1]['t'] if m else 9
    b=ult('boton',t) or dict(t=0,i=0);i=b['i'];fondo(c,t,(0,3,2,4,1,5)[i])
    u=reb(dt/.8) if k not in('down',) else min(1,(dt/.3)**2);A,B=ES[k0],ES[k];s=A[0]+(B[0]-A[0])*u;y=A[1]+(B[1]-A[1])*u
    sx,sy=respira(t);bt=.035*(1-(t%.5)/.5)**2;sy-=bt;sx+=bt;x=540;inc=0
    if k=='down' and dt>.3:z=.35*math.exp(-(dt-.3)*6)*cos((dt-.3)*20);sy-=z;sx+=z
    if k=='up':y+=22*sin(t*3)
    if k=='fast':x=540+190*sin(dt*11)*cl(dt*3);inc=.16*cos(dt*11)
    if k=='slow':x=540+190*sin(dt*.9);inc=.1*cos(dt*.9)
    if k=='fast':
        for j in range(9):
            yy=560+j*85;xx=(t*2600+j*417)%1600-300;c.move_to(xx,yy);c.line_to(xx+190,yy);c.set_line_width(12);c.set_line_cap(C.LINE_CAP_ROUND);c.set_source_rgba(1,1,1,.75);c.stroke()
    ap=ult('aprieta',t);v=ult('voz',t);bo=hablando(t)
    if dt<.5 and k!='normal':bo=max(bo,.9)
    mi=(.1,.95) if t-b['t']<.6 or not ap else (.35*sin(t*2),-.6 if k=='up' else .2)
    if k=='up':ov(c,540,1300,200,26);c.set_source_rgba(*TI,.18);c.fill()
    def pl():pulpi(c,x,875+y,t*(3 if k=='fast' else .4 if k=='slow' else 1),s*sx,s*sy,bo,0,mi,0,0 if k!='slow' else (1 if t%2<.5 else 0),incl=inc)
    if k!='enorme':pl()
    X,Y=540,1560;p=22 if ap and t-ap['t']<.28 else 0;co=BT[i][1]
    ov(c,X,Y+40,235,62);tz(c,(.35,.33,.45),13);ov(c,X,Y+12,215,55);tz(c,(.78,.78,.86),12)
    pu=1+.05*sin(t*10) if t-b['t']<.5 else 1
    os=tuple(q*.72 for q in co);ov(c,X,Y-12+p,150*pu,42);tz(c,os,12);c.rectangle(X-150*pu,Y-58+p,300*pu,46);tz(c,os,0);ov(c,X,Y-58+p,150*pu,46);tz(c,co,12);ov(c,X-60,Y-74+p,36,11,-.15);tz(c,(1,1,1),0)
    if k=='enorme':pl()
    titulo(c,t);palabra(c,t)
if __name__=='__main__':principal(N,guion,cuadro)
