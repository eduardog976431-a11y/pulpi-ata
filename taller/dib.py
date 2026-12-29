import cairocffi as C,math,json,sys,subprocess,os
W,H=1080,1920
TI=(.13,.09,.27);RO=(.96,.24,.2);AM=(1,.8,.1);AZ=(.16,.45,.93);BL=(.97,.97,1)
sin,cos,pi=math.sin,math.cos,math.pi
cl=lambda x,a=0,b=1:max(a,min(b,x))
def reb(x):x=cl(x);return 1-cos(x*pi*2.6)*math.exp(-5*x) if x<1 else 1
EV=[];BO=[];T=0
def carga(n):
    global EV,BO,T
    d=json.load(open(n+'.json'));EV=d['ev'];BO=d['boca'];T=d['T']
def ult(tipo_,t,**f):
    r=None
    for e in EV:
        if e["tipo"]==tipo_ and e["t"]<=t and all(e.get(a)==b for a,b in f.items()):r=e
    return r
def tz(c,col,g=9,b=TI):
    c.set_source_rgb(*col)
    if g:c.fill_preserve();c.set_source_rgb(*b);c.set_line_width(g);c.stroke()
    else:c.fill()
def ov(c,x,y,a,b,r=0):
    c.save();c.translate(x,y);c.rotate(r);c.scale(a,b);c.new_sub_path();c.arc(0,0,1,0,2*pi);c.restore()
def txt(c,s,x,y,tam,col=(1,1,1),esc=1,rot=0):
    if esc<.02:return
    c.save();c.translate(x,y);c.rotate(rot);c.scale(esc,esc);c.select_font_face('Lilita One');c.set_font_size(tam)
    e=c.text_extents(s);k=min(1,980/max(1,e[2]));c.scale(k,k);c.move_to(-e[2]/2-e[0],-e[1]/2);c.text_path(s)
    c.set_line_join(C.LINE_JOIN_ROUND);c.set_source_rgb(*TI);c.set_line_width(tam*.2);c.stroke_preserve();c.set_source_rgb(*col);c.fill();c.restore()
def dulce(c,k,x,y,s=1,r=0):
    c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);c.set_line_join(C.LINE_JOIN_ROUND)
    if k==1:   # paleta
        c.rectangle(-7,30,14,85);tz(c,BL,7);ov(c,0,0,48,48);tz(c,RO,8)
        c.set_source_rgb(1,1,1);c.set_line_width(9)
        for i in range(60):a=i*.2;c.line_to(cos(a)*i*.62,sin(a)*i*.62)
        c.stroke()
    elif k==2: # caramelo
        for q in(-1,1):c.move_to(q*34,0);c.line_to(q*82,-32);c.line_to(q*72,0);c.line_to(q*82,32);c.close_path();tz(c,AM,8)
        ov(c,0,0,44,38);tz(c,AZ,8);ov(c,-12,-14,14,7,-.5);tz(c,(1,1,1),0)
    elif k==3: # galleta estrella
        for i in range(10):a=-pi/2+i*pi/5;q=58 if i%2==0 else 32;c.line_to(cos(a)*q,sin(a)*q)
        c.close_path();tz(c,AM,8)
        for a,b,cc in((-14,-8,RO),(14,-4,AZ),(0,16,(.2,.7,.4))):ov(c,a,b,6,6);tz(c,cc,0)
    elif k==4: # dona
        ov(c,0,0,54,50);tz(c,(.98,.5,.72),8)
        for i,cc in enumerate((AM,AZ,BL,RO,AM,BL)):a=i*pi/3+.3;ov(c,cos(a)*36,sin(a)*33,8,4,a);tz(c,cc,0)
        ov(c,0,0,17,15);tz(c,(.62,.85,1),8)
    elif k==5: # paleta de hielo
        c.rectangle(-9,40,18,45);tz(c,(.93,.78,.55),7);c.new_sub_path();c.arc(0,-22,36,pi,0);c.line_to(36,45);c.line_to(-36,45);c.close_path();tz(c,(.25,.75,.45),8);c.rectangle(-18,-22,9,48);tz(c,(.6,.95,.7),0)
    else:      # corazon
        c.move_to(0,48);c.curve_to(-90,-10,-45,-70,0,-26);c.curve_to(45,-70,90,-10,0,48);tz(c,(.63,.3,.9),8);ov(c,-24,-20,9,6,-.6);tz(c,(1,1,1),0)
    c.restore()
def ojito(c,x,y,r=13):ov(c,x,y,r,r);tz(c,(1,1,1),5);ov(c,x+r*.2,y,r*.5,r*.5);tz(c,TI,0)
def bicho(c,b,x,y,t):
    c.save();c.translate(x,y);w=sin(t*16);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND)
    if b=='pluma':
        c.rotate(.5+w*.25);c.move_to(-150,0);c.curve_to(-60,-75,60,-60,110,0);c.curve_to(60,60,-60,75,-150,0);tz(c,(.93,.97,1),9)
        c.move_to(-210,0);c.line_to(90,0)
        for i in range(-100,70,42):c.move_to(i,0);c.line_to(i-26,-30);c.move_to(i,0);c.line_to(i-26,30)
        c.set_line_width(7);c.set_source_rgb(*TI);c.stroke()
    elif b=='hormiga':
        for i in(-1,0,1):
            c.move_to(i*26,20);c.line_to(i*42+w*8*(1 if i else -1),70)
        c.move_to(68,-35);c.line_to(100+w*6,-85);c.move_to(80,-30);c.line_to(125+w*6,-65);c.set_line_width(9);c.set_source_rgb(*TI);c.stroke()
        ov(c,-70,0,50,38);tz(c,RO);ov(c,0,5,34,28);tz(c,RO);ov(c,68,-5,42,38);tz(c,RO);ojito(c,82,-10,15);c.new_sub_path();c.arc(72,8,14,.2,2.2);c.set_line_width(6);c.stroke()
    elif b=='mariposa':
        a=.55+.45*abs(sin(t*13));c.save();c.scale(a,1)
        for q in(-1,1):ov(c,q*62,-32,58,50,q*.5);tz(c,(.98,.55,.8));ov(c,q*48,40,40,34,-q*.5);tz(c,AM);ov(c,q*66,-34,20,17);tz(c,BL,0)
        c.restore();ov(c,0,5,15,62);tz(c,AZ,8);ojito(c,0,-46,17)
        c.move_to(-6,-62);c.curve_to(-12,-90,-26,-100,-38,-98);c.move_to(6,-62);c.curve_to(12,-90,26,-100,38,-98);c.set_line_width(7);c.set_source_rgb(*TI);c.stroke()
    elif b=='caracol':
        c.move_to(-110,62);c.curve_to(-60,20,40,30,70,-20);c.curve_to(90,-60,135,-30,120,20);c.curve_to(110,62,60,62,-110,62);tz(c,(.62,.85,.45))
        ov(c,-15,-8,64,62);tz(c,(.98,.6,.25));c.set_line_width(8);c.set_source_rgb(*TI)
        for i in range(42):a=i*.3;c.line_to(-15+cos(a)*i*1.15,-8+sin(a)*i*1.15)
        c.stroke()
        for q in(88,118):c.move_to(q,-35);c.line_to(q+w*4,-78);c.stroke();ojito(c,q+w*4,-84,16)
    else:
        c.translate(0,w*8);c.move_to(-75,80);c.line_to(-75,-20);c.curve_to(-75,-125,75,-125,75,-20);c.line_to(75,80)
        for i in range(3):c.curve_to(75-i*50-12,45,75-i*50-38,45,75-(i+1)*50,80)
        tz(c,(1,1,1));ov(c,-24,-22,12,17);tz(c,TI,0);ov(c,26,-22,12,17);tz(c,TI,0);ov(c,1,18,13,18);tz(c,TI,0)
        for q in(-1,1):ov(c,q*48,6,13,8);tz(c,(1,.65,.75),0)
    c.restore()
def cuerpo(c):
    c.move_to(0,-285);c.curve_to(235,-285,300,-215,300,0);c.curve_to(300,215,235,275,0,275);c.curve_to(-235,275,-300,215,-300,0);c.curve_to(-300,-215,-235,-285,0,-285);c.close_path()
def pulpi(c,x,y,t,sx=1,sy=1,boca=0,risa=0,mira=(0,0),triste=0,cierra=0,gris=0,incl=0,pz={},sin_=(),mb={},so=0):
    def g(k):
        h=1 if k in sin_ else gris
        return tuple(v*(1-h)+(.75+.1*(k[0]-.5))*h for v in k)
    # mb: lugar de 'brazos' y 'piernas' = (acercar x, mover y, escala y) o None para quitarlos; so: baja o sube la sombra
    ov(c,x,y+so+285+140*sy,390*sx,42*min(1,sy+.2));c.set_source_rgba(*TI,.18);c.fill()
    c.save();c.translate(x,y+280);c.rotate(incl);c.scale(sx,sy);c.translate(0,-280);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND)
    def tent(P,g0,g1,f):
        n=30;pts=[]
        for i in range(n+1):
            u=i/n;a,b,cc,d=P;pts.append(((1-u)**3*a[0]+3*(1-u)**2*u*b[0]+3*(1-u)*u*u*cc[0]+u**3*d[0],(1-u)**3*a[1]+3*(1-u)**2*u*b[1]+3*(1-u)*u*u*cc[1]+u**3*d[1],g0+(g1-g0)*u))
        for q,r,s in pts:ov(c,q,r,s+8,s+8);tz(c,TI,0)
        for i,(q,r,s) in enumerate(pts):ov(c,q,r,s,s);tz(c,g((RO,AM,AZ,BL)[(i//4+f)%4]),0)
        q,r,s=pts[-1];ov(c,q,r,12,12);tz(c,BL,0)
    j=risa*sin(t*32)*16
    mp=mb.get('piernas',(0,0,1));ma=mb.get('brazos',(0,0,1))
    for i,a in enumerate((-230,-145,-50,50,145,230) if mp else ()):
        c.save();c.translate(mp[0]*(1 if a>0 else -1),mp[1]);c.scale(1,mp[2] if abs(mp[2])>.05 else .05)
        o=sin(t*3+i*1.3)*9+j*(-1)**i;tent(((a*.75,220),(a*.9,320),(a*1.05+o,350),(a*1.25+o,392-abs(o)*.6)),40,30,i);c.restore()
    for q in((-1,1) if ma else ()):
        c.save();c.translate(ma[0]*q,ma[1]);c.scale(1,ma[2] if abs(ma[2])>.05 else .05);s=sin(t*2.6+q)*18+risa*sin(t*30)*34;tent(((q*250,130),(q*350,215),(q*430,190),(q*425,70+s-risa*90+triste*170)),42,30,1 if q>0 else 2);c.restore()
    for q,rr,hh in((-1,-.55,0),(1,.55,0),(0,0,-28)):
        c.save();c.translate(q*225,-225+hh-(30 if q==0 else 0));c.rotate(rr+sin(t*3)*.03)
        for k,cc in((-1,RO),(0,AM),(1,AZ)):
            c.move_to(0,-125);c.curve_to(k*20,-160,k*30+sin(t*6+k)*10,-170,k*42+sin(t*6)*10,-200);c.set_source_rgb(*g(cc));c.set_line_width(11);c.stroke()
        c.move_to(-62,30);c.line_to(0,-130);c.line_to(62,30);c.close_path();c.set_source_rgb(*g(BL));c.fill_preserve();c.save();c.clip()
        for i in range(3):c.rectangle(-80,-90+i*50,160,24);c.set_source_rgb(*g((AZ,RO,AM)[(i+q)%3]));c.fill()
        c.restore();c.move_to(-62,30);c.line_to(0,-130);c.line_to(62,30);c.set_source_rgb(*TI);c.set_line_width(12);c.stroke();c.restore()
    cuerpo(c);c.save();c.clip()
    for i in range(10,-1,-1):
        yy=-300+i*56;cc=g((RO,AM,AZ,BL)[i%4]);os=tuple(v*.88 for v in cc)
        for k in range(-7,8):
            xx=k*50+(25 if i%2 else 0);h=26+sin(t*4+k*.8+i)*3*(1+risa)
            c.rectangle(xx-25,yy-30,50,62);c.new_sub_path();c.arc(xx,yy+h,25,0,pi);c.close_path();c.set_source_rgb(*(cc if (k+i)%3 else os));c.fill()
    c.restore();cuerpo(c);c.set_source_rgb(*TI);c.set_line_width(14);c.stroke()
    def pieza(k,px,py):
        z=pz.get(k,(0,0,0,1))
        c.save()
        if z:c.translate(px+z[0],py+z[1]);c.rotate(z[2]);c.scale(z[3],z[3]);c.translate(-px,-py)
        else:c.rectangle(0,0,0,0);c.clip()
    ey=-95;pieza('ojo',0,-95)
    for a in(-.4,0,.4):c.move_to(sin(a)*150,ey-cos(a)*150);c.line_to(sin(a)*190,ey-cos(a)*190);c.set_line_width(12);c.stroke()
    ov(c,0,ey,142,142);tz(c,(1,1,1),13)
    if cierra>.5:
        ov(c,0,ey,142,142);tz(c,g(AM),13);c.new_sub_path();c.arc(0,ey+45,88,pi*1.15,pi*1.85);c.set_line_width(16);c.stroke()
    else:
        mx,my=mira[0]*42,mira[1]*42;ov(c,mx,ey+my,82,82);tz(c,(.1,.68,.85),12);ov(c,mx,ey+my,46,46);tz(c,TI,0);ov(c,mx-26,ey+my-28,21,21);tz(c,(1,1,1),0);ov(c,mx+24,ey+my+24,10,10);tz(c,(1,1,1),0)
        if triste:
            c.save();ov(c,0,ey,136,136);c.clip();c.rectangle(-150,ey-150,300,85);tz(c,g(AM),12);c.restore()
    c.restore()
    for q in(-1,1):ov(c,q*205,95,48,32);c.set_source_rgba(1,.45,.6,.85);c.fill()
    yb=150;pieza('boca',0,170)
    if boca>.12 or risa:
        a=cl(max(boca,risa*(.55+.35*abs(sin(t*18)))),.15,1);c.save();c.translate(0,yb-12);c.move_to(-88,0);c.curve_to(-70,150*a,70,150*a,88,0);c.close_path();c.set_source_rgb(.45,.07,.18);c.fill_preserve();c.save();c.clip();ov(c,0,105*a,50,34*a+6);tz(c,(1,.5,.55),0);c.restore()
        c.move_to(-88,0);c.curve_to(-70,150*a,70,150*a,88,0);c.close_path();c.set_source_rgb(*TI);c.set_line_width(13);c.stroke();c.restore()
    else:
        c.set_source_rgb(*TI);c.move_to(-80,yb+(40 if triste else 0));k=-55 if triste else 60;c.curve_to(-40,yb+k,40,yb+k,80,yb+(40 if triste else 0));c.set_line_width(14);c.stroke()
    c.restore();pieza('nariz',0,62)
    ov(c,0,62,60,46);tz(c,(.98,.42,.3),12)
    for q in(-1,1):ov(c,q*22,66,9,13);tz(c,TI,0)
    c.restore();c.restore()
FO=[((.56,.83,1),(.42,.73,.98)),((1,.87,.5),(1,.8,.36)),((.75,.93,.68),(.6,.86,.55)),((1,.78,.86),(1,.67,.79)),((.84,.76,1),(.74,.65,.98)),((.66,.62,.95),(.56,.52,.88))]
SU=[(.2,.5,.86),(.97,.6,.2),(.28,.68,.42),(.93,.42,.62),(.52,.4,.86),(.38,.33,.75)]

def fondo(c,t,i):
    f=FO[i%6];c.set_source_rgb(*f[0]);c.paint()
    for k in range(14):
        a=k*2*pi/14+t*.08;c.move_to(540,890)
        for z in(a,a+.22):c.line_to(540+1900*cos(z),890+1900*sin(z))
        c.close_path();c.set_source_rgb(*f[1]);c.fill()
    ov(c,540,2030,1150,760);tz(c,SU[i%6],0)
def hablando(t):
    v=ult('voz',t);return cl(BO[min(int(t*30),len(BO)-1)]*5) if v and v['q']=='p' and t<v['t']+v['d'] else 0
def respira(t):s=1+.018*sin(t*4.2);return 2-s,s
def parpadea(t):return 1 if t%3.1<.12 else 0
def titulo(c,t):
    e=ult('titulo',t);l=ult('fin_titulo',t)
    if e and not l:
        for j,s in enumerate(e['txt'].split('|')):txt(c,s,540,170+j*125,120,(1,1,1),reb((t-e['t']+.3-j*.12)/.7),-.03)
CO=[AM,(1,1,1),(1,.93,.4)]
def palabra(c,t):
    e=ult('palabra',t);l=ult('limpia',t)
    if e and not(l and l['t']>e['t']):txt(c,e['txt'],540,190,215,CO[sum(ord(q) for q in e['txt'])%3],reb((t-e['t'])/.6),.02*sin(t*5))
    u=ult('turno',t)
    if u and t-u['t']<1.3:
        txt(c,'¡Ahora tú!',540,345,88,AM,reb((t-u['t'])/.5))
        for j in range(3):
            if t-u['t']>j*.35:ov(c,440+j*100,1700,26,26);tz(c,AM,9)
def lienzo():s=C.ImageSurface(C.FORMAT_RGB24,W,H);return s,C.Context(s)
def tramo(cuadro,a,b,o):
    s,c=lienzo();p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr0','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','19','-preset','veryfast','-threads','1','-pix_fmt','yuv420p','tmp_'+o],stdin=subprocess.PIPE)
    for i in range(a,b):c.save();cuadro(c,i/30);c.restore();s.flush();p.stdin.write(bytes(s.get_data()))
    p.stdin.close();assert p.wait()==0;os.rename('tmp_'+o,o)
def hoja(cuadro,n,k=14):
    from PIL import Image
    o=Image.new('RGB',(7*220,(k+6)//7*390))
    for i in range(k):
        s,c=lienzo();cuadro(c,T*(i+.5)/k);s.write_to_png('_h.png');o.paste(Image.open('_h.png').convert('RGB').resize((216,384)),(i%7*220,i//7*390))
    o.save(n+'_hoja.png');os.remove('_h.png')
def principal(n,guion,cuadro):
    """python3 epN.py voz | hoja | video"""
    m=sys.argv[1]
    if m=='voz':guion();return
    carga(n)
    if m=='hoja':hoja(cuadro,n);return
    N=int(T*30);h=N//2;pid=os.fork()
    if pid==0:tramo(cuadro,0,h,n+'_a.mp4');os._exit(0)
    tramo(cuadro,h,N,n+'_b.mp4');assert os.waitpid(pid,0)[1]==0
    open(n+'.txt','w').write(f"file {n}_a.mp4\nfile {n}_b.mp4\n")
    subprocess.check_call(f"ffmpeg -y -loglevel error -f concat -i {n}.txt -i {n}.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-15:TP=-1.5 -ar 44100 -c:a aac -b:a 160k -shortest -movflags +faststart ../videos/{n}.mp4 && rm {n}_a.mp4 {n}_b.mp4 {n}.txt",shell=True)
