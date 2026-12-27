# Hipo: con cada hipo le sale una fruta en lugar de la nariz
from dib import *;import dib,os
RED=os.environ.get('RED','youtube');N='06-hipo'+('-tiktok' if RED=='tiktok' else '')
NA=(1,.56,.12);UV=(.56,.27,.8);VE=(.25,.7,.33)
F=[('Apple','An apple'),('Banana','A banana'),('Orange','An orange'),('Grapes','The grapes')]
def guion():
    from voz import Guion
    g=Guion();g.en(0);g.pon('titulo',txt='¡TIENE HIPO!');g.en(.25);g.pon('hip',i=-1,son='hip');g.en(.42);g.habla('n','¡Tiene hipo!')
    for i,(en,d) in enumerate(F):
        s=1.6+3*i;g.en(s);g.pon('hip',i=i,son='hip pop');g.pon('fin_titulo');g.canto(en,[s+.4,s+1.4],[0,1],dice=d)
        g.en(s+2.35);g.pon('limpia');g.pon('suelta',i=i,son='boing')
    g.en(13.5);g.pon('come',son='sube');g.habla('p','¡Ñam, ñam, ñam!');g.en(15.05);g.pon('hip',i=9,son='hip');g.en(15.7)
    g.mezcla(N,bpm=120,tr_=3,ritmo=True)
def hoja_(c,x,y,r):c.save();c.translate(x,y);c.rotate(r);c.move_to(0,0);c.curve_to(20,-34,62,-34,84,-6);c.curve_to(56,20,20,18,0,0);tz(c,VE,8);c.restore()
def brillo(c,x,y,a=16,b=26,r=.4):ov(c,x,y,a,b,r);tz(c,(1,1,1),0)
def fruta(c,i,x,y,s,r=0):
    if s<.02:return
    c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND)
    if i==0:
        c.move_to(0,-70);c.curve_to(6,-100,22,-116,34,-122);c.set_source_rgb(*TI);c.set_line_width(20);c.stroke();hoja_(c,14,-92,-.1)
        c.move_to(0,-72);c.curve_to(48,-108,122,-78,112,6);c.curve_to(106,76,52,116,0,92);c.curve_to(-52,116,-106,76,-112,6);c.curve_to(-122,-78,-48,-108,0,-72);c.close_path();tz(c,RO,12);brillo(c,-62,-28)
    elif i==1:
        c.move_to(-128,-62);c.curve_to(-112,70,30,130,136,34);c.curve_to(146,24,138,6,122,12);c.curve_to(50,44,-52,20,-92,-76);c.curve_to(-100,-92,-130,-84,-128,-62);c.close_path();tz(c,AM,12)
        c.move_to(-104,-40);c.curve_to(-78,52,30,92,112,32);c.set_source_rgb(.85,.6,.05);c.set_line_width(7);c.stroke();ov(c,130,22,15,13);tz(c,TI,0);ov(c,-112,-80,17,14);tz(c,(.55,.4,.1),8)
    elif i==2:
        ov(c,0,8,104,100);tz(c,NA,12);hoja_(c,4,-88,-.2);ov(c,0,-84,13,9);tz(c,VE,7);brillo(c,-54,-30)
        for a,b in((30,40),(-10,60),(52,2),(14,-10),(-40,30)):ov(c,a,b,4,4);tz(c,(.86,.4,.02),0)
    else:
        c.move_to(0,-84);c.line_to(8,-126);c.set_source_rgb(*TI);c.set_line_width(18);c.stroke();hoja_(c,4,-94,-.15)
        for a,b in((-62,-52),(0,-62),(62,-52),(-34,-4),(34,-4),(-62,2),(62,2),(0,44),(-32,50),(32,50),(0,92)):ov(c,a,b,38,38);tz(c,UV,9);brillo(c,a-12,b-12,7,10)
    c.restore()
XF=lambda i:195+i*230
def cuadro(c,t):
    h=ult('hip',t);i=h['i'] if h else -1;dt=t-h['t'] if h else 9;co=ult('come',t)
    fondo(c,t,{-1:4,0:2,1:0,2:4,3:1,9:4}[i]);sx,sy=respira(t);z=.03*(1-(t%.5)/.5)**2;sy-=z;sx+=z
    if h and dt<.6:k=.34*math.exp(-dt*7)*cos(dt*24);sy+=k;sx-=k*.8
    pre=next((q for q in dib.EV if q['tipo']=='hip' and 0<q['t']-t<.3),None)
    if pre:k=1-(pre['t']-t)/.3;sy-=.13*k;sx+=.11*k
    su=ult('suelta',t,i=i) if 0<=i<4 else None
    en_nariz=0<=i<4 and not su
    salto=-70*sin(pi*cl(dt/.35)) if h else 0
    pz={'nariz':None} if en_nariz else {'nariz':(0,0,0,reb((t-su['t'])/.5) if su else (1+.5*math.exp(-dt*6) if i in(-1,9) else 1))}
    if pz['nariz'] and pz['nariz'][3]<.02:pz={'nariz':None}
    bo=max(hablando(t),.85 if dt<.22 else 0)
    if co and t<co['t']+1.4:bo=.45+.5*abs(sin((t-co['t'])*13))
    X,Y=540,875+salto;mi=(0,.75) if en_nariz else (sin(t*2)*.4,.15)
    if su and t-su['t']<.6:mi=((XF(i)-540)/420,1)
    pulpi(c,X,Y,t,sx,sy,bo,0,mi,0,1 if dt<.12 else (0 if en_nariz else parpadea(t)),0,0,pz)
    if en_nariz:fruta(c,i,X,Y+280-(280-72)*sy,1.18*reb(dt/.55)*(1+.05*sin(t*12.57)),.09*sin(t*6.28))
    for j in range(4):
        s=ult('suelta',t,i=j)
        if not s:continue
        u=cl((t-s['t'])/.5);x=540+(XF(j)-540)*u;y=950+(1500-950)*u-420*4*u*(1-u)*.6;e=1.18-.3*u;r=(1-u)*5
        if co:
            v=cl((t-co['t']-.12-j*.24)/.26)
            if v>=1:continue
            x=x*(1-v)+540*v;y=y*(1-v)+1030*v-200*4*v*(1-v);e*=1-.75*v;r=v*5
        fruta(c,j,x,y,e*(1+.04*sin(t*6+j) if u>=1 else 1),r)
    titulo(c,t);palabra(c,t)
    if h and dt<.42 and i!=-1:txt(c,'¡HIP!',850,520,86,(1,1,1),reb(dt/.3),.16)
    if i==9:txt(c,'¡OTRA VEZ!',540,190,150,AM,reb((dt-.1)/.4))
def cuadro_(c,t):
    if RED=='tiktok' and t<.099:
        c.set_source_surface(C.ImageSurface.create_from_png('../portadas/06-hipo.png'),0,0);c.paint();return
    cuadro(c,t)
def portada():
    s,c=lienzo();fondo(c,.6,2);c.save();c.translate(0,190);pulpi(c,540,900,.7,1.06,1.06,.8,0,(0,.8),0,0,0,0,{'nariz':None});fruta(c,1,540,975,1.55,-.12);c.restore()
    txt(c,'¡LE SALIÓ UNA',540,250,150,(1,1,1),1,-.04);txt(c,'FRUTA!',540,425,210,AM,1,-.04);fruta(c,0,170,1560,1.05,-.2);fruta(c,2,900,1560,1.05,.1);s.write_to_png('../portadas/06-hipo.png')
if __name__=='__main__':
    if sys.argv[1]=='portada':portada()
    else:principal(N,guion,cuadro_)
