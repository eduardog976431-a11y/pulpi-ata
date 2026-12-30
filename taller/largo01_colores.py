# Primer video largo, horizontal 1920x1080: "Los colores en ingles". Cinco juegos distintos, el mundo se va pintando.
# python3 largo01_colores.py voz | hoja | video | portada
import dib;dib.W,dib.H=1920,1080
from dib import *
N='L01-colores-largo'
VE,MO,NAR=(.2,.72,.36),(.6,.3,.92),(1,.55,.12)
K=[('Red',RO),('Yellow',AM),('Blue',AZ),('Green',VE),('Purple',MO)]
def guion():
    from voz import Guion
    g=Guion();h=g.habla;pon=g.pon
    def reloj(d):
        pon('reloj',dur=d);a=g.t
        for k in range(int(d/.7)):g.en(a+k*.7);pon('_',son='tic')
        g.en(a+d)
    def di_(i,frase,ac=''):   # la palabra: se dice, el niño la repite, se confirma
        en=K[i][0];pon('palabra',txt=en.upper(),i=i,son='ding');h('n',('Rojo se dice','Amarillo se dice','Azul se dice','Verde se dice','Morado se dice')[i],.12);h('e','So '+en.lower() if False else frase,.3)
        pon('turno');reloj(2.1);pon('fin_turno');g.t+=.15;g.palabra(en,.75,dice=frase,i=i);pon('limpia')
    def pinta(i,son='pop boing'):pon('pinta',i=i,son=son)
    # inicio: estornuda en el primer segundo
    g.en(.3);pon('estornudo',son='achu boing');g.en(.75);h('n','¡Se le volaron los colores!',.3);h('p','¡Ay! ¡Ahora soy gris!',.35)
    pon('frascos',son='pop');h('n','Son cinco colores. ¿Nos ayudas a encontrarlos?',.3);h('p','¡Vamos!',.4)
    # 1 rojo: escoger
    pon('cap',i=0);pon('let',txt='¿CUÁL ES ROJO?')
    for j in range(3):pon('sale',j=j,son='pop',adelante=.3)
    h('n','El primero es el rojo. ¿Cuál de estos es rojo?',.2);reloj(2.8);pon('elige',j=1);h('p','¡El plátano!',.2);pon('mal',son='baja');h('n','¡No! El plátano no es rojo.',.3)
    h('p','Entonces... ¡la manzana!',.15);pon('fin_let');pinta(0);g.t+=.5;h('e','The apple is red.',.5);di_(0,'Red.');pon('muerde',son='golpe');h('p','¡Qué rica!',.6)
    # 2 amarillo: soplar la nube, sorpresa
    pon('cap',i=1,son='sube');pon('let',txt='¿QUÉ SE ASOMA?');h('n','Ahora falta el amarillo. ¿Qué se asoma en la nube?',.4);h('p','¡Es el sol!',.3)
    h('n','Sopla fuerte para quitar la nube.',.15);pon('fin_let');pon('let',txt='¡SOPLA!');pon('sopla');reloj(2.8);pon('fuera',son='achu');g.t+=.25;pon('fin_let');pinta(1);g.t+=.5
    h('p','¡No es el sol! ¡Es un pato!',.35);h('e','The duck is yellow.',.5);di_(1,'Yellow.');g.t+=.2
    # 3 azul: contar solo los azules
    pon('cap',i=2,son='sube');h('n','Vamos a buscar el azul en el agua.',.3);h('p','¡Está muy fría!',.3);pon('let',txt='CUENTA LOS AZULES');h('n','Cuenta solo los peces azules.',.4);pon('fin_let')
    n=0
    for j,az in enumerate((1,0,1,0,1)):
        pon('pez',j=j,az=az,n=n,son='sube');g.t+=.75
        if az:pon('cuenta',txt=('ONE','TWO','THREE')[n],son='ding');h('e',('One.','Two.','Three.')[n],.45);n+=1
        elif j==1:h('p','¡Ese no!',.35)
        else:h('p','¡Ese tampoco!',.35)
    pon('fin_cuenta');h('n','¡Tres peces azules!',.2);pinta(2);g.t+=.5;h('e','The fish are blue.',.5);di_(2,'Blue.');pon('seca',son='baja');h('p','¡Se me mojó el sombrero!',.6)
    # 4 verde: mezclar
    pon('cap',i=3);h('n','¿Y el verde? No está por ningún lado.',.3);h('p','¡Ya sé! ¡Vamos a hacerlo!',.3);pon('bola',l=0,i=1,son='pop');h('e','Yellow',.2);pon('bola',l=1,i=2,son='pop');h('e','and blue.',.3)
    pon('let',txt='¿QUÉ COLOR SALE?');h('n','¿Qué color sale?',.1);reloj(2.8);pon('fin_let');pon('junta',r=3,son='sube');g.t+=.55;pinta(3);g.t+=.5;h('n','¡Amarillo con azul hacen verde!',.4);h('e','The tree is green.',.5);di_(3,'Green.');g.t+=.3
    # 5 morado: primero sale mal
    pon('cap',i=4);h('n','Solo falta uno. ¡El morado!',.3);h('p','¡Yo lo hago! Rojo con amarillo.',.1);pon('bola',l=0,i=0,son='pop');g.t+=.2;pon('bola',l=1,i=1,son='pop');g.t+=.5;pon('junta',r=5,son='sube');g.t+=.55;pon('uy',son='golpe');g.t+=.3
    h('n','¡Eso es anaranjado!',.3);h('p','¡Ups! ¿Y rojo con azul?',.2);pon('borra');pon('bola',l=0,i=0,son='pop');g.t+=.25;pon('bola',l=1,i=2,son='pop');g.t+=.2
    pon('let',txt='¿QUÉ COLOR SALE?');reloj(2.8);pon('fin_let');pon('junta',r=4,son='sube');g.t+=.55;pinta(4);g.t+=.5;h('n','¡Rojo con azul hacen morado!',.4);h('e','The grapes are purple.',.5);di_(4,'Purple.');g.t+=.3
    # repaso
    pon('cap',i=5,son='sube');h('n','¡Ya tenemos los cinco colores! ¿Te acuerdas cómo se dicen?',.4)
    for i,s in enumerate(('¿De qué color es la manzana?','¿Y el pato?','¿Y el pez?','¿Y el árbol?','¿Y las uvas?')):
        pon('repaso',i=i,son='pop');h('n',s,.05);reloj(2.1);pon('resp',i=i);g.palabra(K[i][0],.55,dice=K[i][0]+'.',i=i);pon('limpia')
    # final
    pon('cap',i=6,son='sube');h('n','¡Muy bien!',.3);h('p','¡Ya tengo todos mis colores!',.4);pon('pica');h('p','¡Ay! Me pica la nariz.',.2);h('n','¡No! ¡Otra vez no!',.25);pon('estornudo2',son='achu boing');g.t+=.9
    h('p','¡Perdón, pato!',.3);h('e','The duck is purple!',.5);pon('adios');h('n','Suscríbete para jugar otra vez con Pulpiñata.',.3);h('p','¡Adiós!',1.0)
    mezcla(g,N)
def mezcla(s,nombre):
    # como Guion.mezcla, pero la musica cambia de tono, melodia y compas en cada capitulo para no cansar
    import numpy as np,wave
    from voz import SR,SON,lin,bombo,palma
    s.ev.sort(key=lambda e:e['t']);T=s.t;Z=int(T*SR);voz,boca,fx,mu=(np.zeros(Z+2*SR) for _ in range(4))
    def add(b,a,x):i=int(a*SR);x=x[:max(0,len(b)-i)];b[i:i+len(x)]+=x
    for a,x,q in s.tr:
        add(voz,a,x)
        if q=='p':add(boca,a,x)
    for e in s.ev:
        for z in str(e.get('son') or '').split():add(fx,e['t'],SON[z]())
    caps=[(0,-1)]+[(e['t'],e['i']) for e in s.ev if e['tipo']=='cap'];hz=lambda n:440*2**((n-69)/12)
    TR={-1:0,0:0,1:2,2:-3,3:5,4:-2,5:2,6:4};BP={2:92,4:104,5:120,6:120}
    AC=[(48,(64,67,72)),(45,(64,69,72)),(41,(65,69,72)),(43,(65,67,71))]
    ME=[[76,None,79,76,74,72,None,74,72,None,76,72,71,69,None,71,69,72,None,77,76,74,72,None,71,None,74,77,76,74,71,None],
        [72,74,76,None,79,None,76,None,69,72,76,None,74,None,72,None,77,76,74,None,72,None,69,None,71,74,79,None,77,None,74,None],
        [79,None,None,76,None,None,72,None,76,None,None,72,None,None,69,None,77,None,None,72,None,None,69,None,74,None,None,71,None,None,67,None]]
    def piz(n,g,d=13):u=lin(.4);return g*(np.sin(2*np.pi*hz(n)*u)+.35*np.sin(4*np.pi*hz(n)*u))*np.exp(-u*d)
    vo=[(a,a+len(x)/SR) for a,x,_ in s.tr]
    for ci,(a0,i) in enumerate(caps):
        fin=caps[ci+1][0] if ci+1<len(caps) else T-.4;B=60/BP.get(i,112);tr=TR[i];me=ME[(i+1)%3];k=0
        while a0+k*B/2<fin-.05:
            a=a0+k*B/2;b,cc=AC[(k//8)%4]
            if k%4==0:add(mu,a,piz(b+tr,.13,8 if i==2 else 13))
            if k%4==2:[add(mu,a,piz(n+tr,.045)) for n in cc]
            if me[k%32] and (k//16)%2==1:add(mu,a,piz(me[k%32]+tr,.05,7 if i==2 else 13))
            if i in(0,3,5,6) and not any(p-.2<a<q for p,q in vo):
                if k%4==0:add(mu,a,bombo()*.7)
                if k%4==2:add(mu,a,palma()*.7)
            k+=1
    env=np.convolve(abs(voz),np.ones(4000)/4000,'same');mu*=1-.72*np.clip(env*8,0,1)
    f=np.ones(len(voz));f[Z-SR//3:Z]=np.linspace(1,0,SR//3);f[Z:]=0;x=np.tanh((voz+fx*.75+mu)*f*1.15);x=x/abs(x).max()*.9
    w=wave.open(nombre+'.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x[:Z]*32767).astype('<i2').tobytes())
    b=[float(np.sqrt((boca[int(i*SR/30):int((i+1)*SR/30)+1]**2).mean())) for i in range(int(T*30))]
    json.dump(dict(T=T,ev=s.ev,boca=b),open(nombre+'.json','w'),ensure_ascii=False);print(nombre,round(T,1),'s')
    for a,i in caps:print('capitulo',i,round(a,1))

mez=lambda a,b,u:tuple(p+(q-p)*u for p,q in zip(a,b))
def gr(k,u):g=.58+.3*(.3*k[0]+.5*k[1]+.2*k[2]);return mez((g,g,g+.03),k,u)
def trazo(c,w=10,col=TI):c.set_source_rgb(*col);c.set_line_width(w);c.stroke()
def en_(c,x,y,s,f,*a,r=0):
    if s<.03:return
    c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND);f(c,*a);c.restore()
def cara(c,y=0,k=1):
    for q in(-1,1):ov(c,q*32*k,y,11*k,15*k);tz(c,TI,0);ov(c,q*32*k-4,y-6*k,4*k,5*k);tz(c,(1,1,1),0);ov(c,q*58*k,y+26*k,13*k,8*k);c.set_source_rgba(1,.5,.6,.6);c.fill()
    c.new_sub_path();c.arc(0,y+14*k,18*k,.25,pi-.25);trazo(c,8*k)
def manzana(c,u,col=RO,mord=0):
    c.push_group()
    c.move_to(0,-70);c.curve_to(-60,-125,-150,-80,-140,15);c.curve_to(-130,110,-60,150,0,122);c.curve_to(60,150,130,110,140,15);c.curve_to(150,-80,60,-125,0,-70);tz(c,gr(col,u),12)
    ov(c,-82,-30,18,34,.4);c.set_source_rgba(1,1,1,.55);c.fill()
    if mord:
        c.set_operator(C.OPERATOR_CLEAR)
        for x,y in((150,-40),(128,20),(150,72)):ov(c,x,y,44,44);c.fill()
        c.set_operator(C.OPERATOR_OVER)
    c.pop_group_to_source();c.paint()
    c.move_to(0,-72);c.curve_to(0,-110,10,-130,24,-146);trazo(c,14);c.move_to(12,-108);c.curve_to(40,-160,95,-150,110,-128);c.curve_to(80,-95,40,-95,12,-108);tz(c,gr(VE,u),8);cara(c,14)
def platano(c,u):
    c.move_to(-130,-70);c.curve_to(-110,70,40,140,150,20);c.line_to(166,-10);c.line_to(138,-14);c.curve_to(60,60,-50,30,-92,-90);c.close_path();tz(c,gr(AM,u),12)
    c.save();c.translate(-4,52);c.rotate(.12);cara(c,-6,.72);c.restore()
def brocoli(c,u):
    c.move_to(-36,20);c.line_to(-28,130);c.line_to(28,130);c.line_to(36,20);c.close_path();tz(c,gr((.65,.85,.45),u),12)
    for x,y,r in((-75,-5,58),(75,-5,58),(-38,-68,62),(42,-68,62),(0,-10,66)):ov(c,x,y,r,r);tz(c,gr(VE,u),12)
    ov(c,0,-25,84,62);tz(c,gr(VE,u),0);cara(c,-22)
def pato(c,u,col=AM,t=0):
    for q in(-1,1):ov(c,q*42,165,40,17);tz(c,gr(NAR,u),10)
    ov(c,0,85,118,84);tz(c,gr(col,u),12)
    for q in(-1,1):ov(c,q*112,75+6*sin(t*6),30,52,-q*.35);tz(c,gr(col,u),11)
    ov(c,0,-45,104,98);tz(c,gr(col,u),12)
    for r in(-.5,0,.5):c.move_to(0,-138);c.curve_to(r*30,-165,r*70,-178,r*90,-190+abs(r)*24);trazo(c,12)
    for q in(-1,1):ov(c,q*42,-62,15,20);tz(c,TI,0);ov(c,q*42-5,-70,5,7);tz(c,(1,1,1),0);ov(c,q*72,-26,17,11);c.set_source_rgba(1,.5,.6,.6);c.fill()
    ov(c,0,-18,46,24);tz(c,gr(NAR,u),10);c.move_to(-40,-16);c.curve_to(-15,-4,15,-4,40,-16);trazo(c,7)
def pez(c,u,t,col=AZ):
    w=sin(t*10)*14;c.move_to(-72,0);c.line_to(-150,-70+w);c.curve_to(-122,-15,-122,15,-150,70+w);c.close_path();tz(c,gr(col,u),12)
    c.move_to(-30,-62);c.curve_to(-10,-125,45,-120,55,-60);c.close_path();tz(c,gr(col,u),11);ov(c,18,0,110,78);tz(c,gr(col,u),12)
    ov(c,-14,18,30,18,.5+.2*sin(t*8));tz(c,mez(gr(col,u),(1,1,1),.35),8);ov(c,72,-18,24,24);tz(c,(1,1,1),7);ov(c,78,-18,11,11);tz(c,TI,0);c.move_to(86,26);c.curve_to(98,38,110,34,116,22);trazo(c,8)
def arbol(c,u):
    c.move_to(-34,190);c.curve_to(-20,120,-22,80,-24,20);c.line_to(24,20);c.curve_to(22,80,20,120,34,190);c.close_path();tz(c,gr((.62,.38,.2),u),12)
    for x,y,r in((-95,-20,78),(95,-20,78),(-50,-110,84),(55,-110,84),(0,-20,90)):ov(c,x,y,r,r);tz(c,gr(VE,u),12)
    ov(c,0,-55,122,84);tz(c,gr(VE,u),0);cara(c,-52,1.15)
def uvas(c,u,col=MO):
    c.move_to(0,-120);c.curve_to(4,-150,14,-165,30,-178);trazo(c,14);c.move_to(6,-130);c.curve_to(40,-185,110,-170,122,-140);c.curve_to(90,-105,40,-108,6,-130);tz(c,gr(VE,u),9)
    for f,n in enumerate((4,3,2,1)):
        for k in range(n):x=(k-(n-1)/2)*78;y=-82+f*66;ov(c,x,y,46,46);tz(c,gr(col,u),11);ov(c,x-15,y-16,9,12,.5);c.set_source_rgba(1,1,1,.6);c.fill()
    ov(c,0,-46,92,46);tz(c,gr(col,u),0);cara(c,-54,1.0)
OBJ=[manzana,lambda c,u:pato(c,u),lambda c,u:pez(c,u,0),arbol,uvas]
def nube(c):
    for x,y,a,b in((-130,20,110,80),(130,20,110,80),(-55,-45,115,100),(70,-50,105,95),(0,35,180,85)):ov(c,x,y,a,b);tz(c,(.93,.95,.98),13)
    ov(c,0,5,170,85);tz(c,(.93,.95,.98),0)
def bola(c,col,t):
    c.new_path()
    for k in range(40):a=k*2*pi/40;r=112*(1+.06*sin(a*3+t*5));c.line_to(cos(a)*r,sin(a)*r)
    c.close_path();tz(c,col,13);ov(c,-42,-42,16,28,.7);c.set_source_rgba(1,1,1,.65);c.fill()
def salpica(c,x,y,k,col,R=520,n=13):
    if 0<=k<1:
        for j in range(n):a=j*2*pi/n+.3;r=70+R*k*(1+.3*sin(j*5));q=44*(1-k)*(1+.4*sin(j*3));ov(c,x+cos(a)*r,y+sin(a)*r+220*k*k,q,q);tz(c,col,8)
SX,SY=1360,610
TX=1270
def desde(tipo_,t,cap0=0,**f):
    e=ult(tipo_,t,**f);return t-e['t'] if e and e['t']>=cap0 else None
def rb(d,k=.5):return reb(d/k) if d is not None else 0
def mundo(c,t,u,cap):
    cie=mez((.86,.88,.92),(.6,.85,1),u[2]);c.set_source_rgb(*cie);c.paint();ray=mez((.8,.83,.87),(.5,.77,.98),u[2])
    for k in range(14):
        a=k*2*pi/14+t*.05;c.move_to(960,760)
        for z in(a,a+.22):c.line_to(960+1900*cos(z),760+1900*sin(z))
        c.close_path();c.set_source_rgb(*ray);c.fill()
    # el sol llega con el amarillo, las montañas con el morado, el pasto con el verde, las flores con el rojo
    s=u[1]
    if s>.03:
        for k in range(12):
            a=k*pi/6+t*.3;c.move_to(1835+cos(a)*98*s,92+sin(a)*98*s);c.line_to(1835+cos(a)*130*s,92+sin(a)*130*s);c.set_line_cap(C.LINE_CAP_ROUND);trazo(c,15,(1,.72,.1))
        ov(c,1835,92,78*s,78*s);tz(c,AM,11)
    for x,w,h in((300,560,330),(1000,700,300),(1680,600,380)):
        c.move_to(x-w,900);c.curve_to(x-w*.4,900-h*1.25,x+w*.4,900-h*1.25,x+w,900);c.close_path();tz(c,mez((.72,.75,.8),(.74,.58,.96),u[4]),0)
    ov(c,960,1330,1900,520);tz(c,mez((.6,.63,.69),(.36,.78,.42),u[3]),0)
    for k,(x,y) in enumerate(((70,935),(890,1010),(1010,900),(1840,960),(250,1035),(1720,1040))):
        c.move_to(x,y);c.line_to(x+sin(t*2+k)*5,y-52);trazo(c,9,mez((.45,.48,.52),(.15,.5,.25),u[3]))
        for j in range(5):a=j*2*pi/5+k;ov(c,x+sin(t*2+k)*5+cos(a)*20,y-62+sin(a)*20,15,15);tz(c,gr(RO,u[0]),5)
        ov(c,x+sin(t*2+k)*5,y-62,12,12);tz(c,gr(AM,u[1]),0)
def arcoiris(c,s):
    for j,(_,co) in enumerate(K):
        k=cl(s*1.6-j*.12)
        if k>0:c.new_sub_path();c.arc(960,960,850-j*52,pi,pi+pi*k);c.set_line_cap(C.LINE_CAP_BUTT);c.set_source_rgb(*co);c.set_line_width(53);c.stroke()
def agua(c,t,n,u,frente):
    y=1080-1000*n;col=mez((.62,.66,.72),(.2,.55,.95),u);c.move_to(0,1080)
    for x in range(0,1921,60):c.line_to(x,y+16*sin(x*.012+t*3))
    c.line_to(1920,1080);c.close_path();c.set_source_rgba(*col,.16 if frente else .6);c.fill()
    if frente:
        for k in range(9):
            x=140+k*215+12*sin(t*3+k);yy=1080-(t*150+k*237)%1000
            if yy>y+20:ov(c,x,yy,13+k%3*6,13+k%3*6);c.set_source_rgba(1,1,1,.55);c.set_line_width(5);c.stroke()
def relojito(c,t,x,y,cap0):
    e=ult('reloj',t)
    if e and e['t']>=cap0 and t-e['t']<e['dur']:
        k=(t-e['t'])/e['dur'];c.set_line_cap(C.LINE_CAP_ROUND);c.new_sub_path();c.arc(x,y,48,0,2*pi);tz(c,(1,1,1),0)
        c.new_sub_path();c.arc(x,y,48,0,2*pi);trazo(c,30);c.new_sub_path();c.arc(x,y,48,-pi/2+2*pi*k,1.5*pi);trazo(c,18,AM)
def cuadro(c,t):
    cp=ult('cap',t) or dict(i=-1,t=0);cap,c0=cp['i'],cp['t'];d=lambda q,**f:desde(q,t,c0,**f)
    s0=desde('estornudo',t);ini=1-cl((s0 or 0)/.3)
    u=[ini if s0 is None or s0<.3 else rb_ if (rb_:=cl((desde('pinta',t,0,i=i) or 0)/.45)) else 0 for i in range(5)]
    mundo(c,t,u,cap)
    if cap==6:arcoiris(c,cl((t-c0)/1.2))
    # nivel del agua
    na=0
    if cap==2:na=cl((t-c0)/1.4);se=d('seca');na=na if se is None else 1-cl(se/1.1)
    if na:agua(c,t,na*.93,u[2],False)
    # --- Pulpiñata
    sx,sy=respira(t);bo=hablando(t);mi=(.75,.05+.1*sin(t*2));tr=0;ci=parpadea(t);inc=0
    falta=[q for i,q in enumerate((RO,AM,AZ)) if u[i]<.5]
    for q in('pinta','muerde','estornudo','estornudo2','elige'):
        z=desde(q,t)
        if z is not None and z<.7:k=.24*math.exp(-z*7)*cos(z*24);sy-=k;sx+=k*.7
    if s0 is None:k=t/.3;sy+=.12*k;sx-=.08*k;bo=.9;ci=1 if k>.4 else 0;mi=(0,-.3)
    elif s0<.35:bo=1;ci=1
    elif cap==-1:mi=(.2,.4);tr=1 if t<6 else 0
    pc=d('pica')
    if pc is not None and d('estornudo2') is None:mi=(0,.9);inc=.03*sin(t*30);sy+=min(.1,pc*.03)
    if d('estornudo2') is not None and d('estornudo2')<.35:bo=1;ci=1
    if d('sopla') is not None and d('fuera') is None:bo=.35;sx+=.05*sin(t*5)
    if d('fuera') is not None and d('fuera')<.5:bo=.8
    ds=cl((t-c0)/.5) if cap==2 else 0
    px,py=(520,610);py+=(-22*abs(sin(t*pi*1.9)) if cap in(5,6) and pc is None else 0)+(20*sin(t*1.7)*ds if cap==2 else 0)
    c.save();c.translate(px,py);c.scale(.8,.8);pulpi(c,0,0,t,sx,sy,bo,0,mi,tr,ci,0,inc,{},falta);c.restore()
    # --- escenario de cada capitulo
    if cap==0:
        el,ma,pi_,mu=d('elige'),d('mal'),d('pinta',i=0),d('muerde')
        for j,(f,x) in enumerate(((platano,1360),(manzana,1010+20),(brocoli,1690))):
            j2=(1,0,2)[j];a=d('sale',j=(1,0,2)[j])
            if a is None:continue
            s=rb(a)*1.0;x0,y=x,SY+30;r=.05*sin(t*3+j)
            if j2==1 and el is not None and (ma is None or ma<.6):r=.22*sin(t*22)
            if pi_ is not None:
                k=cl(pi_/.4);k=k*k*(3-2*k)
                if j2==0:x0=x+(SX-x)*k;s*=1+.75*k
                else:s*=1-k
            if j2==0:en_(c,x0,y,s,manzana,u[0],RO,1 if mu is not None else 0,r=r)
            else:en_(c,x0,y,s,f,0,r=r)
        if ma is not None and ma<1.3:
            q=rb(ma,.3)
            for w,col in((52,TI),(28,RO)):
                for z in(-1,1):c.move_to(SX-95*q*z,SY-65*q);c.line_to(SX+95*q*z,SY+125*q);c.set_line_cap(C.LINE_CAP_ROUND);trazo(c,w,col)
        if pi_ is not None:salpica(c,SX,SY,pi_/.6,RO)
    if cap==1:
        fu=d('fuera');so=d('sopla');s=rb(t-c0)
        if fu is None:
            sub=.5+.5*sin(t*2.2)
            for k in range(11):a=pi+k*pi/10;c.move_to(SX+cos(a)*165*s,SY-70-22*sub+sin(a)*165*s);c.line_to(SX+cos(a)*215*s,SY-70-22*sub+sin(a)*215*s);c.set_line_cap(C.LINE_CAP_ROUND);trazo(c,30);c.move_to(SX+cos(a)*165*s,SY-70-22*sub+sin(a)*165*s);c.line_to(SX+cos(a)*215*s,SY-70-22*sub+sin(a)*215*s);trazo(c,14,AM)
            ov(c,SX,SY-70-22*sub,140*s,140*s);tz(c,AM,13)
        else:en_(c,SX,SY-10-60*abs(sin(min(fu,1.2)*pi/.6))*(fu<1.2),1.45*(.75+.25*rb(fu,.4)),pato,1,AM,t)
        k=cl((fu or 0)/.7);j=(14*sin(t*34) if so is not None and fu is None else 0)
        en_(c,SX+j+1100*k*k,SY+75-150*k,1.45*s,nube)
        if so is not None and (fu is None or fu<.5):
            for q in range(6):z=(t*1.8+q/6)%1;ov(c,790+330*z,640+(q-2.5)*34*(.4+z),24,8);c.set_source_rgba(1,1,1,.8*(1-z));c.fill()
        if d('pinta',i=1) is not None:salpica(c,SX,SY,d('pinta',i=1)/.6,AM)
    if cap==2:
        pn=d('pinta',i=2);se=d('seca')
        for j in range(5):
            e=ult('pez',t,j=j)
            if not e or e['t']<c0:continue
            a=t-e['t']
            if e['az']:
                k=cl(a/.7);k=1-(1-k)**3;gx,gy=((1130,480),(1540,560),(1190,790))[e['n']];x=2100+(gx-2100)*k;y=gy+14*sin(t*2.4+j);s=1.25
                if se is not None:x-=0;y+=0;s*=1-cl(se/.6)
                if pn is not None and pn<.6:s*=1+.2*sin(pn*pi/.6)
                c.save();c.translate(x,y);c.scale(-s if s>.03 else -.03,max(s,.03));pez(c,1,t+j);c.restore()
            elif a<2.3:x=2150-1150*a/1.9;c.save();c.translate(x,(690,470)[j//3]+20*sin(t*4)-1100*max(0,a-1)**2);c.scale(-1.3,1.3);pez(c,1,t,(RO,AM)[j//3]);c.restore()
        if pn is not None:salpica(c,SX,SY,pn/.6,AZ)
    if cap in(3,4):
        bo_=d('borra') ;ju=d('junta');pn=d('pinta',i=cap)
        if bo_ is not None and ju is not None and ju>bo_:ju=None
        pb=ult('bola',t)
        if not(pb and pb['t']>=c0):
            en_(c,SX,SY-30*abs(sin(t*3)),1.6*rb(t-c0),bola,(.86,.88,.91),t);txt(c,'?',SX,SY-30*abs(sin(t*3)),210,(1,1,1),rb(t-c0))
        R=ult('junta',t)['r'] if ju is not None else None
        fin=ju is not None and ju>.55
        for l in(0,1):
            e=ult('bola',t,l=l)
            if e and e['t']>=c0 and not fin and not(bo_ is not None and t-e['t']>bo_):
                k=cl((ju or 0)/.55);k=k*k*k;x=SX+(l*2-1)*(230*(1-k)+40*sin(min(1,(ju or 0)/.4)*pi));en_(c,x,SY+12*sin(t*3+l*2),1.25*rb(t-e['t']),bola,K[e['i']][1],t+l)
        if ju is not None or (ult('bola',t,l=1) and ult('bola',t,l=1)['t']>=c0 and not(bo_ is not None and t-ult('bola',t,l=1)['t']>bo_)):
            if not fin and (ju or 0)<.1:txt(c,'+',SX,SY+5,150)
        if fin:
            z=ju-.55;col=NAR if R==5 else K[R][1]
            if R==5 or z<.75:en_(c,SX,SY,1.7*(.6+.4*rb(z,.4)),bola,col,t)
            else:en_(c,SX,SY-(20 if cap==3 else 0),(1.5 if cap==3 else 1.45)*rb(z-.75),(arbol if cap==3 else uvas),1,r=.04*sin(t*2.5))
            salpica(c,SX,SY,z/.6,col)
    if cap==5:
        rp=ult('repaso',t)
        if rp and rp['t']>=c0:
            i=rp['i'];re=d('resp',i=i);a=t-rp['t'];s=1.55*rb(a)*(1+(.18*sin(min(re,.5)*pi/.5) if re is not None else 0));en_(c,SX,SY+10,s,OBJ[i],cl((re or 0)/.25),r=.05*sin(t*3))
            if re is not None:salpica(c,SX,SY,re/.6,K[i][1])
        else:
            for i,(_,co) in enumerate(K):en_(c,1010+i*170,SY-40*abs(sin(t*5+i*.6)),.62*rb(t-c0-i*.15 if t-c0>i*.15 else 0),bola,co,t+i)
    if cap==6:
        e2=d('estornudo2');v=cl((e2-.12)/.2) if e2 is not None else 0
        en_(c,SX,SY+70-(0 if e2 is None or e2>.7 else 50*sin(e2*pi/.7)),1.3*rb(t-c0),pato,1,mez(AM,MO,v),t)
        if e2 is not None:
            salpica(c,SX,SY,(e2-.1)/.7,MO)
            for j in range(18):
                k=cl(e2/.5)
                if 0<k<1:a=(j/17-.5)*.7;v_=700*k*(.55+.45*((j*7)%18)/17);ov(c,720+v_*cos(a),660+v_*sin(a),34*(1-k*.5),34*(1-k*.5));tz(c,MO,7)
    if na:agua(c,t,na*.93,u[2],True)
    if s0 is not None and s0<.9:
        for j in range(26):k=s0/.9;a=j*2*pi/26;r=1250*k;q=62*(1-k*.5);ov(c,520+cos(a)*r,560+sin(a)*r,q,q);tz(c,K[j%5][1],9)
    # --- letreros
    f=desde('frascos',t)
    if f is not None and cap<6:
        for i,(_,co) in enumerate(K):
            s=rb(f-i*.12 if f>i*.12 else 0);p=desde('pinta',t,0,i=i);x,y=90+i*105,85
            if s>.03:
                z=s*(1+(.6*math.exp(-p*4) if p is not None else 0));ov(c,x,y,40*z,40*z);tz(c,co if p is not None else (.9,.91,.94),10)
                if p is None:txt(c,'?',x,y,48,(1,1,1),s)
    l,fl=ult('let',t),ult('fin_let',t)
    if l and l['t']>=c0 and not(fl and fl['t']>=l['t']):txt(c,l['txt'],TX,170,118,(1,1,1),rb(t-l['t'],.45),-.02)
    if cap==-1 and .55<t:txt(c,'¡SIN COLORES!' if f is None else '¿ME AYUDAS?',SX-20,250,150,(1,1,1) if f is None else AM,rb(t-.55 if f is None else f),-.03)
    if cap==-1 and f is not None:
        for i in range(5):en_(c,1040+i*160,SY+30-24*abs(sin(t*4+i*.7)),.62*rb(f-i*.12 if f>i*.12 else 0),bola,(.86,.88,.91),t+i);txt(c,'?',1040+i*160,SY+30-24*abs(sin(t*4+i*.7)),90,(1,1,1),rb(f-i*.12 if f>i*.12 else 0))
    q=ult('cuenta',t)
    if q and q['t']>=c0 and d('fin_cuenta') is None:txt(c,q['txt'],TX,170,190,AM,rb(t-q['t'],.45))
    w,lm=ult('palabra',t),ult('limpia',t)
    if w and w['t']>=c0 and not(lm and lm['t']>=w['t']):txt(c,w['txt'],TX,170,210,K[w['i']][1],rb(t-w['t'],.5),.02*sin(t*5))
    tu=d('turno')
    if tu is not None and (d('fin_turno') is None or d('fin_turno')>tu):txt(c,'¡AHORA TÚ!',520,1000,105,AM,rb(tu,.4));relojito(c,t,880,1000,c0)
    else:relojito(c,t,1810,330,c0)
    ad=d('adios')
    if ad is not None:txt(c,'¡SUSCRÍBETE!',1290,220,140,AM,rb(ad),-.03)
def hojas():
    from PIL import Image
    n=int(dib.T/5)+1;o=Image.new('RGB',(6*480,(n+5)//6*270))
    for i in range(n):
        s,c=lienzo();cuadro(c,min(dib.T-.05,i*5+2.4));s.write_to_png('_h.png');o.paste(Image.open('_h.png').convert('RGB').resize((476,268)),(i%6*480,i//6*270))
    o.save('/tmp/hoja.png');os.remove('_h.png')
def tira(ts):
    from PIL import Image
    o=Image.new('RGB',(3*640,(len(ts)+2)//3*360))
    for i,t in enumerate(ts):
        s,c=lienzo();cuadro(c,t);s.write_to_png('_h.png');o.paste(Image.open('_h.png').convert('RGB').resize((636,358)),(i%3*640,i//3*360))
    o.save('/tmp/tira.png');os.remove('_h.png')
if __name__=='__main__':
    m=sys.argv[1]
    if m=='voz':guion();sys.exit()
    carga(N)
    if m=='hoja':hojas()
    elif m=='tira':tira([float(x) for x in sys.argv[2:]])
    elif m=='video':
        NF=int(dib.T*30);h=NF//2;p=os.fork()
        if p==0:tramo(cuadro,0,h,N+'_a.mp4');os._exit(0)
        tramo(cuadro,h,NF,N+'_b.mp4');assert os.waitpid(p,0)[1]==0
        open(N+'.txt','w').write(f"file {N}_a.mp4\nfile {N}_b.mp4\n")
        subprocess.check_call(f"ffmpeg -y -loglevel error -f concat -i {N}.txt -i {N}.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-15:TP=-1.5 -ar 44100 -c:a aac -b:a 160k -shortest -movflags +faststart ../videos/{N}.mp4 && rm {N}_a.mp4 {N}_b.mp4 {N}.txt",shell=True)
    elif m=='portada':
        # mitad gris, mitad de color
        s,c=lienzo();v=[1]*5
        for lado in(0,1):
            c.save();c.rectangle(lado*960,0,960,1080);c.clip();mundo(c,1,[lado]*5,-1);c.translate(960,690);pulpi(c,0,0,.4,1.02,1.02,.8,0,(0,-.1),0,0,0,0,{},() if lado else (RO,AM,AZ));c.restore()
        c.rectangle(954,0,12,1080);tz(c,(1,1,1),0)
        txt(c,'¿Y MIS',400,210,200,(1,1,1),1,-.04);txt(c,'COLORES?',1425,215,172,AM,1,.03)
        for (co,x,y) in((RO,1560,480),(AZ,1770,640),(VE,1590,820)):en_(c,x,y,.95,bola,co,x)
        for x,y in((330,480),(130,660),(320,830)):en_(c,x,y,.95,bola,(.86,.88,.91),x);txt(c,'?',x,y,130)
        s.write_to_png('/tmp/p.png')
        from PIL import Image
        Image.open('/tmp/p.png').convert('RGB').resize((1280,720)).save('../portadas/'+N+'.png')
