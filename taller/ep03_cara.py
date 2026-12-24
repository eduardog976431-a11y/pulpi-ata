from dib import *;import dib
N='03-cara'
P={'ojo':(-300,555),'nariz':(0,470),'boca':(300,400)}
S=[('ojo','¿Y el ojo?','Eye'),('nariz','¿Y la nariz?','Nose'),('boca','¿Y la boca?','Mouth')]
def guion():
    from voz import Guion
    g=Guion();g.en(0);g.pon('titulo',txt='¡SE LE CAYÓ|LA CARA!')
    g.en(.3);g.pon('estornudo',.12,son='achu');g.pon('cae',son='boing');g.en(.8);g.habla('n','¡Se le cayó la cara!')
    for i,(k,es,en) in enumerate(S):
        s=2.5+4*i;g.en(s);g.pon('fin_titulo');g.pon('parte',i=i);g.pon('salta',k=k,son='pop');g.habla('n',es)
        g.canto(en,[s+1,s+2],[0,1]);g.en(s+2.9);g.pon('bien',k=k,son='sube');g.en(s+3.4);g.pon('limpia',son='ding')
    for j,(k,_,en) in enumerate(S):
        g.en(14.5+j);g.pon('toca',k=k);g.canto(en,[14.5+j],[j])
    g.en(17.5);g.pon('limpia');g.pon('parte',i=3);g.habla('p','¡Ya quedé!')
    g.en(18.6);g.pon('estornudo',.12,son='achu');g.pon('cae',son='boing');g.en(19);g.habla('n','¡Otra vez no!');g.en(20.2)
    g.mezcla(N,bpm=120,ritmo=True)
def cuadro(c,t):
    pa=ult('parte',t);fondo(c,t,(3,1,2,0)[pa['i']] if pa else 3)
    sx,sy=respira(t);b=(t%.5)/.5;z=.035*(1-b)**2;sy-=z;sx+=z;e=ult('estornudo',t);cae=ult('cae',t);pz={}
    pre=next((q for q in dib.EV if q['tipo']=='estornudo' and 0<q['t']-t<.6),None)
    if pre:k=1-(pre['t']-t)/.6;sy=1+.12*k;sx=1-.1*k
    if e and t-e['t']<.6:k=t-e['t'];z=.3*math.exp(-k*7)*cos(k*24);sy=1-z;sx=1+z
    for k in P:
        if not cae:break
        b=ult('bien',t,k=k);b=b if b and b['t']>cae['t'] else None
        s=ult('salta',t,k=k);s=s if s and s['t']>cae['t'] else None
        u=cl((t-cae['t'])/.55);x,y=P[k][0]*u,P[k][1]*u-420*4*u*(1-u)*.5;r=(1-u)*7;es=1
        if s and not b:y-=80*abs(sin((t-s['t'])*2*pi));es=1.15
        if b:u=cl((t-b['t'])/.42);x=P[k][0]*(1-u);y=P[k][1]*(1-u)-200*4*u*(1-u);r=(1-u)*6
        pz[k]=(x/sx,y/sy,r,es)
    ta=ult('toca',t)
    if ta and t-ta['t']<.5:pz[ta['k']]=(0,0,0,1+.4*math.exp(-(t-ta['t'])*5))
    bo=.9 if (e and t-e['t']<.25) or pre else hablando(t)
    if pz.get('boca',(0,0))[1]>200:bo=.75
    pulpi(c,540,875,t,sx,sy,bo,0,(sin(t*1.5)*.5,.2),0,1 if pre and pre['t']-t<.3 else parpadea(t),pz=pz)
    if e and t-e['t']<.6:
        k=t-e['t']
        for i in range(12):a=i*pi/6;ov(c,540+cos(a)*k*900,940+sin(a)*k*900,18*(1-k),18*(1-k));tz(c,(.75,.92,1),6)
    titulo(c,t);palabra(c,t)
if __name__=='__main__':principal(N,guion,cuadro)
