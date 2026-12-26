from dib import *;import dib
N='01-colores'
VE,MO=(.2,.72,.36),(.6,.3,.92)
K=[('Red',RO),('Yellow',AM),('Blue',AZ),('Green',VE),('Purple',MO)]
def guion():
    from voz import Guion
    g=Guion();g.en(0);g.pon('titulo',txt='¡SIN COLORES!');g.en(.05);g.habla('n','¡Se quedó sin colores!')
    for i,(en,_) in enumerate(K):
        s=1.75+2.5*i;g.en(s-.58);g.pon('gota',i=i);g.en(s-.26);g.pon('fin_titulo');g.pon('mancha',i=i,son='pop')
        g.canto(en,[s,s+1],[0,1],i=i,dice='So blue' if en=='Blue' else en);g.en(s+1.9);g.pon('limpia')
    g.en(14.2);g.habla('n','¿Cuál es tu color favorito?');g.en(16.2);g.pon('estornudo',son='achu boing');g.en(17.2)
    g.mezcla(N,bpm=120,tr_=2,ritmo=True)
def mez(a,b,u):return tuple(p+(q-p)*u for p,q in zip(a,b))
def cuadro(c,t):
    e=ult('estornudo',t);fuera=cl((t-e['t'])/.25) if e else 0
    u=[cl((t-ult('mancha',t,i=i)['t'])/.35) if ult('mancha',t,i=i) else 0 for i in range(5)]
    if fuera:u=[v*(1-fuera) for v in u]
    G1,G2,G3=(.84,.86,.9),(.77,.8,.85),(.6,.63,.69)
    c.set_source_rgb(*mez(G1,(.84,.76,1),u[4]));c.paint()
    for k in range(14):
        a=k*2*pi/14+t*.08;c.move_to(540,890)
        for z in(a,a+.22):c.line_to(540+1900*cos(z),890+1900*sin(z))
        c.close_path();c.set_source_rgb(*mez(G2,(.74,.65,.98),u[4]));c.fill()
    ov(c,540,2030,1150,760);tz(c,mez(G3,(.28,.72,.42),u[3]),0)
    sx,sy=respira(t);b=(t%.5)/.5;z=.03*(1-b)**2;sy-=z;sx+=z
    m=ult('mancha',t)
    if m and t-m['t']<.5 and m['i']<3:k=t-m['t'];z=.2*math.exp(-k*8)*cos(k*26);sy-=z;sx+=z
    pre=next((q for q in dib.EV if q['tipo']=='estornudo' and 0<q['t']-t<.5),None)
    if pre:k=1-(pre['t']-t)/.5;sy=1+.12*k;sx=1-.1*k
    if e and t-e['t']<.6:k=t-e['t'];z=.3*math.exp(-k*7)*cos(k*24);sy=1-z;sx=1+z
    falta=[q for i,q in enumerate((RO,AM,AZ)) if u[i]<.5]
    go=ult('gota',t);mi=(sin(t*2)*.4,.1)
    if go and t-go['t']<.35:mi=(0,-1)
    triste=1 if len(falta)==3 else 0;bo=.9 if pre or (e and t-e['t']<.3) else (.7 if m and t-m['t']<.35 else 0)
    pulpi(c,540,900,t,sx,sy,bo,0,mi,triste,1 if pre and pre['t']-t<.25 else parpadea(t),0,0,{},falta)
    for i,(en,co) in enumerate(K):
        g=ult('gota',t,i=i);p=ult('mancha',t,i=i)
        X,Y=((540,640),(540,640),(540,640),(540,1420),(860,330))[i]
        if g and not p:
            k=cl((t-g['t'])/.32);y=-150+(Y+150)*k*k;c.move_to(X,y-120);c.curve_to(X+25,y-50,X+75,y-10,X+75,y+35);c.curve_to(X+75,y+130,X-75,y+130,X-75,y+35);c.curve_to(X-75,y-10,X-25,y-50,X,y-120);tz(c,co,12);ov(c,X-28,y+45,14,24,.3);tz(c,(1,1,1),0)
        if p and t-p['t']<.5:
            k=(t-p['t'])/.5
            for j in range(11):a=j*2*pi/11+i;r=60+470*k*(1+.3*sin(j*5));q=46*(1-k)*(1+.4*sin(j*3));ov(c,X+cos(a)*r,Y+sin(a)*r+260*k*k,q,q);tz(c,co,8)
    if e and t-e['t']<.7:
        k=(t-e['t'])/.7
        for j in range(20):a=j*2*pi/20;r=1150*k;q=60*(1-k*.6);ov(c,540+cos(a)*r,960+sin(a)*r,q,q);tz(c,K[j%5][1],9)
    titulo(c,t);w=ult('palabra',t);l=ult('limpia',t)
    if w and not(l and l['t']>w['t']):txt(c,w['txt'],540,190,205,K[w['i']][1],reb((t-w['t'])/.6),.02*sin(t*5))
    if t>14.1 and not e:
        for i,(en,co) in enumerate(K):
            s=reb((t-14.1-i*.12)/.5)
            if s>.02:r=62*s*(1+.12*abs(sin(t*6+i)));ov(c,220+i*160,215,r,r);tz(c,co,10)
if __name__=='__main__':principal(N,guion,cuadro)
