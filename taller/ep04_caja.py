from dib import *;import dib
N='04-caja'
AN=[('gato','¡Miau! ¡Miau!','Cat','Es un gato',1.35),('perro','¡Guau! ¡Guau!','Dog','Es un perro',.95),('vaca','¡Muuuu!','Cow','Es una vaca',.75),('pato','¡Cuac! ¡Cuac! ¡Cuac!','Duck','Es un pato',1.45)]
def guion():
    from voz import Guion
    g=Guion();g.pon('titulo',txt='¿QUIÉN ESTÁ|EN LA CAJA?')
    g.habla('n','¡Alguien se metió en la caja de Pulpiñata!',.2);g.habla('p','¿Quién será?',.2)
    for i,(k,s,en,es,to) in enumerate(AN):
        g.pon('tiembla',i=i,son='golpe');g.pon('fin_titulo');g.habla('a',s,.2,libre=True,tono=to)
        g.habla('n','¿Quién hace así?' if i%2==0 else '¿Ya sabes quién es?',.15);g.turno()
        g.pon('abre',.45,i=i,k=k,son='sube pop');g.habla('n',es,.1);g.palabra(en,.5)
        g.pon('cierra',.45,i=i,son='baja');g.pon('limpia')
    g.pon('tiembla',i=4,son='golpe');g.habla('n','¡Todavía hay alguien más!',.2);g.habla('a','¡Ja ja ja ja!',.2,tono=1.9)
    g.pon('abre',.5,i=4,k='bebe',son='sube pop');g.habla('n','¡Es un bebé Pulpiñata!',.1);g.palabra('Baby',.3);g.habla('p','¡Se parece a mí!',1)
    g.mezcla(N,bpm=120,tr_=-3)
def animal(c,k,x,y,t):
    c.save();c.translate(x,y);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND)
    if k=='bebe':
        c.translate(0,-120);pulpi(c,0,-60,t,.42,.42,.5,0,(sin(t*3)*.4,0),0,parpadea(t+1));c.restore();return
    co={'gato':(1,.62,.25),'perro':(.72,.48,.3),'vaca':(1,1,1),'pato':(1,.84,.2)}[k]
    ov(c,0,60,120,150);tz(c,co,12)
    if k=='gato':
        for q in(-1,1):c.move_to(q*125,-150);c.line_to(q*120,-290);c.line_to(q*30,-230);c.close_path();tz(c,co,12)
    if k=='vaca':
        for q in(-1,1):c.move_to(q*70,-225);c.curve_to(q*80,-300,q*130,-300,q*125,-320);c.curve_to(q*170,-270,q*150,-220,q*110,-195);tz(c,(.95,.88,.7),11);ov(c,q*165,-170,52,30,q*.4);tz(c,(1,.75,.8),11)
    ov(c,0,-120,150,130);tz(c,co,13)
    if k=='perro':
        for q in(-1,1):ov(c,q*148,-105,42,95,-q*.15+sin(t*9)*.08);tz(c,(.45,.28,.17),12)
    if k=='vaca':ov(c,-75,-175,52,46);tz(c,TI,0);ov(c,95,-60,30,34);tz(c,TI,0)
    for q in(-1,1):
        ov(c,q*58,-145,34,38);tz(c,(1,1,1),8);ov(c,q*58+6,-140,17,20);tz(c,TI,0);ov(c,q*58+12,-148,6,6);tz(c,(1,1,1),0)
    if k=='pato':
        o=10+10*abs(sin(t*9));ov(c,0,-72+o,62,20);tz(c,(.95,.42,.12),10);ov(c,0,-85,78,26);tz(c,(1,.55,.15),11);c.move_to(0,-250);c.curve_to(-10,-290,-40,-300,-50,-290);c.move_to(0,-250);c.curve_to(8,-300,30,-305,40,-300);c.set_line_width(13);c.set_source_rgb(*TI);c.stroke()
    elif k=='vaca':
        ov(c,0,-55,92,52);tz(c,(1,.7,.76),11)
        for q in(-1,1):ov(c,q*36,-58,11,15);tz(c,TI,0)
    else:
        if k=='perro':ov(c,0,-62,66,48);tz(c,(.93,.78,.62),0)
        c.move_to(0,-65);c.curve_to(-5,-35,-45,-35,-50,-55);c.move_to(0,-65);c.curve_to(5,-35,45,-35,50,-55);c.set_line_width(10);c.set_source_rgb(*TI);c.stroke()
        ov(c,0,-85,24,17);tz(c,TI if k=='perro' else (1,.5,.6),0 if k=='perro' else 8)
        if k=='gato':
            for q in(-1,1):
                for z in(-18,8):c.move_to(q*80,-70+z);c.line_to(q*165,-78+z*1.8)
            c.set_line_width(7);c.stroke()
        else:ov(c,0,-22,22,28);tz(c,(1,.5,.55),8)
    c.restore()
def cuadro(c,t):
    ab=ult('abre',t);ci=ult('cierra',t);ti=ult('tiembla',t);i=ti['i'] if ti else 0
    fondo(c,t,(1,2,0,3,4)[i]);sx,sy=respira(t);b=ab if ab and not(ci and ci['t']>ab['t']) else None
    su=.12*math.exp(-(t-b['t'])*4)*cos((t-b['t'])*20) if b else 0
    pulpi(c,540,745,t,sx*.86*(1-su),sy*.86*(1+su),max(hablando(t),.8 if b and t-b['t']<.6 else 0),0,(.15*sin(t*2),.95 if not b else .55),0,parpadea(t))
    X,Y=540,1560;w,h=250,330
    u=0;k=None
    if b:u=reb((t-b['t'])/.8);k=b['k']
    elif ci and t-ci['t']<.35:u=1-cl((t-ci['t'])/.35);k=ult('abre',t)['k']
    r=0
    if ti and not b and t-ti['t']<1.6 and t>ti['t']:r=.05*sin(t*45)*(1-(t-ti['t'])/1.6)
    if not b and ult('turno',t) and t-ult('turno',t)['t']<1.3:r=.03*sin(t*38)
    ov(c,X,Y+15,340,38);c.set_source_rgba(*TI,.2);c.fill()
    c.save();c.translate(X,Y);c.rotate(r)
    c.rectangle(-w,-h,2*w,60);tz(c,(.5,.3,.18),12)
    if k:c.save();c.rectangle(-900,-2000,1800,2000-60);c.clip();animal(c,k,0,-150-190*u+(1-u)*260,t);c.restore()
    c.rectangle(-w,-h+45,2*w,h-45);tz(c,(.86,.6,.34),13);c.rectangle(-45,-h+52,90,h-58);tz(c,(.95,.75,.48),0)
    if not k:
        c.rectangle(-w-22,-h-25,2*w+44,72);tz(c,(.93,.68,.4),13);txt(c,'?',0,-120,210,AM)
    else:
        for q in(-1,1):c.move_to(q*w,-h+45);c.line_to(q*(w+130),-h+45+70*(1-u)+60);c.line_to(q*(w+100),-h+140);c.line_to(q*w,-h+90);c.close_path();tz(c,(.93,.68,.4),12)
        txt(c,'?',0,-120,150,AM)
    c.restore();titulo(c,t);palabra(c,t)
if __name__=='__main__':principal(N,guion,cuadro)
