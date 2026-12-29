# Se desarmo: le faltan brazos, piernas y boca. Cada parte cae primero en el lugar equivocado y luego en el bueno.
# La cuarta pieza que falta eres TU (la invitacion es el remate). RED=tiktok cambia "Suscribete" por "Siguenos"
from dib import *;import dib,os
RED=os.environ.get('RED','youtube');TK=RED=='tiktok';N='08-desarmo'+('-tiktok' if TK else '')
LETRA=('¡SÍGUENOS!','¡Tú! ¡Síguenos!') if TK else ('¡SUSCRÍBETE!','¡Tú! ¡Suscríbete!')
F=[('2 Arms','Two arms'),('6 Legs','Six legs'),('1 Mouth','One mouth')]
K=('brazos','piernas','boca')
def guion():
    from voz import Guion
    g=Guion();g.en(0);g.pon('titulo',txt='¡SE DESARMÓ!',son='pop boing');g.en(.2);g.habla('n','¡Se desarmó!')
    for i,(en,d) in enumerate(F):
        s=1.5+3*i;g.en(s);g.pon('fin_titulo');g.pon('mal',i=i,son='golpe');g.canto(en,[s+.5,s+2.0],[0,1],dice=d)
        g.en(s+1.55);g.pon('bien',i=i,son='pop');g.en(s+2.9);g.pon('limpia')
    g.en(10.55);g.pon('falta');g.habla('p','¿Quién falta?',.3);g.pon('tu',son='ding');g.habla('p',LETRA[1],.3)
    g.mezcla(N,bpm=120,tr_=4,ritmo=True)
mz=lambda a,b,u:tuple(p+(q-p)*u for p,q in zip(a,b))
MAL={'brazos':(-125,395,-1),'piernas':(0,-10,-1),'boca':(0,-245,0)}  # brazos de patas, piernas de peinado, boca en el ojo
LEJ={'brazos':(620,395,-1),'piernas':(0,-900,-1),'boca':(700,-700,6)}
def lugar(k,t):
    i=K.index(k);m=ult('mal',t,i=i);b=ult('bien',t,i=i);ok=(0,0,1) if k!='boca' else (0,0,0)
    if b:
        u=cl((t-b['t'])/.3);p=mz(MAL[k],ok,u);return p[:1]+(p[1]-170*sin(pi*u) if k!='piernas' else p[1],)+p[2:]
    if m:
        u=cl((t-m['t'])/.22);return mz(LEJ[k],MAL[k],u*u)
    if t<.5:  # sale volando en el primer cuadro: se entiende sin sonido
        u=cl(.12+t/.5);return {'brazos':(900*u,-500*u,1),'piernas':(700*u,260*u,1),'boca':(0,900*u,5*u)}[k]
    return None
def cuadro(c,t):
    n=sum(1 for i in range(3) if ult('bien',t,i=i));tu=ult('tu',t);fa=ult('falta',t);m=ult('mal',t);b=ult('bien',t)
    fondo(c,t,(3,0,4,1)[n] if not tu else 2);sx,sy=respira(t);z=.035*(1-(t%.5)/.5)**2;sy-=z;sx+=z;inc=0
    for e,f in((m,.22),(b,.2)):
        if e and 0<t-e['t']-f<.6:q=.2*math.exp(-(t-e['t']-f)*7)*cos((t-e['t']-f)*24);sy-=q;sx+=q*.7
    if t<.6:q=.26*math.exp(-t*6)*cos(t*24);sy-=q;sx+=q*.7
    if n<3 and t>.5:inc=.05*sin(t*pi*2)
    bp=ult('bien',t,i=1);baja=118*(1-(reb((t-bp['t']-.15)/.45) if bp else 0))
    L={k:lugar(k,t) for k in K};bc=L.pop('boca');pz={'boca':None if bc is None else(bc[0],bc[1],bc[2],1)}
    X,Y=540,870+baja;mi=(sin(t*2.4)*.5,.1)
    if m and (not b or b['t']<m['t']):mi=(0,-1)
    elif b and t-b['t']<1:mi=(0,(.6,1,.7)[b['i']])
    if fa and not tu:mi=(sin(t*7),-.1)
    if tu:mi=(0,.12)
    bo=max(hablando(t),.7 if tu else(.75 if m and m['i']==2 and n<3 else 0))
    pulpi(c,X,Y,t,sx,sy,bo,0,mi,0,0 if tu or t<1 else parpadea(t),0,inc,pz,mb=L,so=-baja*.99)
    titulo(c,t);palabra(c,t)
    if fa and not tu:txt(c,'¿QUIÉN FALTA?',540,190,150,(1,1,1),reb((t-fa['t'])/.4))
    if tu:u=t-tu['t'];txt(c,'¡TÚ!',540,215,330,AM,reb(u/.4),.03*sin(t*8))
    # contador: siempre se ve cuanto falta
    q=4-n-(1 if tu else 0)
    if q:txt(c,f"FALTA{'N' if q>1 else ''} {q}",540,1425,100,(1,1,1),1+.25*math.exp(-6*(t-b['t'])) if b else 1)
    else:txt(c,LETRA[0],540,1405,135,AM,reb((t-tu['t']-.35)/.4),-.03)
    for i in range(4):
        x=300+i*160;l=i<n or(i==3 and tu);ov(c,x,1575,56,56);tz(c,(.3,.8,.42) if l else (1,1,1),11)
        if l:
            e0=ult('bien',t,i=i) if i<3 else tu;e=reb((t-e0['t'])/.4)
            if e>.03:c.save();c.translate(x,1575);c.scale(e,e);c.move_to(-26,2);c.line_to(-7,22);c.line_to(28,-20);c.set_line_width(15);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND);c.set_source_rgb(1,1,1);c.stroke();c.restore()
        else:txt(c,'?',x,1575,70,AM)
PORT=C.ImageSurface.create_from_png('../portadas/08-desarmo.png') if TK and len(sys.argv)>1 and sys.argv[1]=='video' else None
def cuadro_(c,t):
    if PORT and t<.099:c.set_source_surface(PORT,0,0);c.paint();return
    cuadro(c,t)
def portada():
    s,c=lienzo();fondo(c,.6,3);c.save();c.translate(540,1120);c.scale(1.08,1.08);c.translate(-540,-900)
    pulpi(c,540,900,.7,1,1,0,0,(0,-1),0,0,0,.05,{'boca':None},mb={'brazos':None,'piernas':MAL['piernas']},so=-118);c.restore()
    txt(c,'¡SE',540,215,170,(1,1,1),1,-.04);txt(c,'DESARMÓ!',540,395,215,AM,1,-.04);s.write_to_png('../portadas/08-desarmo.png')
if __name__=='__main__':
    if sys.argv[1]=='portada':portada()
    else:principal(N,guion,cuadro_)
