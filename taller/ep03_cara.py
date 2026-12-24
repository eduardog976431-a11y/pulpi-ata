from dib import *;import dib
N='03-cara'
P={'ojo':(-300,555),'nariz':(0,470),'boca':(300,400)}   # donde caen, relativo a su lugar
MAL={'ojo':(0,0),'nariz':(225,-430),'boca':(0,-245)}
def guion():
    from voz import Guion
    g=Guion();g.pon('titulo',txt='¡SE LE CAYÓ|LA CARA!')
    g.habla('n','¡Pulpiñata va a estornudar!',.35)
    g.pon('estornudo',.15,son='achu');g.pon('cae',.75,son='boing');g.pon('fin_titulo')
    g.habla('n','¡Ay! ¡Se le cayó la cara!',.3)
    for k,es,en,mal in(('ojo','Este es el ojo','Eye',None),('nariz','Esta es la nariz','Nose','¡No, en el cuerno no va!'),('boca','Y esta es la boca','Mouth','¡Ahí tampoco!')):
        g.pon('salta',k=k,son='pop');g.habla('n',es,.1);g.palabra(en,.3)
        if mal:g.pon('mal',.5,k=k,son='sube');g.habla('n',mal,.15)
        g.pon('bien',.75,k=k,son='ding');g.pon('limpia')
    g.habla('p','¡Ya puedo hablar!',.35)
    for k,es,en in(('ojo','¡Toca tu ojo!','Eye'),('nariz','¡Toca tu nariz!','Nose'),('boca','¡Toca tu boca!','Mouth')):
        g.pon('toca',k=k);g.habla('n',es,.1);g.palabra(en,.1);g.turno();g.pon('limpia')
    g.habla('n','¡Muy bien!',.3)
    g.pon('estornudo',.15,son='achu');g.pon('cae',.7,son='boing');g.habla('n','¡Otra vez no!',.9)
    g.mezcla(N,bpm=104,tr_=2)
def cuadro(c,t):
    fondo(c,t,3 if not ult('toca',t) else 2);sx,sy=respira(t);e=ult('estornudo',t);cae=ult('cae',t);pz={}
    pre=next((q for q in dib.EV if q['tipo']=='estornudo' and 0<q['t']-t<.9),None)
    if pre:k=1-(pre['t']-t)/.9;sy=1+.12*k;sx=1-.1*k
    if e and t-e['t']<.6:k=t-e['t'];z=.3*math.exp(-k*7)*cos(k*24);sy=1-z;sx=1+z
    for k in P:
        if not cae:break
        b=ult('bien',t,k=k)
        if b and b['t']<cae['t']:b=None
        m=ult('mal',t,k=k);m=m if m and m['t']>cae['t'] else None
        s=ult('salta',t,k=k);s=s if s and s['t']>cae['t'] else None
        u=cl((t-cae['t'])/.65);x,y=P[k][0]*u,P[k][1]*u-420*4*u*(1-u)*.5;r=(1-u)*7
        if s and not m and not b:y-=90*abs(sin((t-s['t'])*5))
        o=(P[k][0],P[k][1])
        if m:u=cl((t-m['t'])/.45);x=o[0]+(MAL[k][0]-o[0])*u;y=o[1]+(MAL[k][1]-o[1])*u-150*4*u*(1-u);r=u*.4*sin(t*9);o=MAL[k]
        if b:u=cl((t-b['t'])/.5);x=o[0]*(1-u);y=o[1]*(1-u)-170*4*u*(1-u);r=(1-u)*6
        pz[k]=(x/sx,y/sy,r,1)
    ta=ult('toca',t)
    if ta and not pz.get(ta['k'],(0,))[0]:
        l=ult('limpia',t)
        if not l or l['t']<ta['t']:pz=dict(pz);pz[ta['k']]=(0,0,0,1.12+.1*sin(t*12))
    bo=.9 if (e and t-e['t']<.25) or pre else hablando(t)
    if pz.get('boca',(0,0))[1]:bo=.75
    pulpi(c,540,875,t,sx,sy,bo,0,(sin(t*1.5)*.5,.2),0,1 if pre and pre['t']-t<.35 else parpadea(t),pz=pz)
    if e and t-e['t']<.6:
        k=t-e['t']
        for i in range(12):a=i*pi/6;ov(c,540+cos(a)*k*900,940+sin(a)*k*900,18*(1-k),18*(1-k));tz(c,(.75,.92,1),6)
    titulo(c,t);palabra(c,t)
if __name__=='__main__':principal(N,guion,cuadro)
