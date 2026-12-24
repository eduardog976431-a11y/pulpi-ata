# Foto de perfil (pensada para recorte redondo) y banner de YouTube 2560x1440 (zona segura 1546x423 al centro)
import dib,ep04_caja as e4
from dib import *
def rayos(c,cx,cy,i=0):
    f=FO[i];c.set_source_rgb(*f[0]);c.paint()
    for k in range(18):
        a=k*pi/9+.08;c.move_to(cx,cy)
        for z in(a,a+.17):c.line_to(cx+3000*cos(z),cy+3000*sin(z))
        c.close_path();c.set_source_rgb(*f[1]);c.fill()
s=C.ImageSurface(C.FORMAT_RGB24,1080,1080);c=C.Context(s);rayos(c,540,540)
c.translate(540,560);c.scale(.98,.98);pulpi(c,0,0,1,1,1,.75,0,(.1,.05));s.write_to_png('/home/claude/pulpi/pulpinata-foto-de-perfil.png')
s=C.ImageSurface(C.FORMAT_RGB24,2560,1440);c=C.Context(s);rayos(c,1280,720)
ov(c,1280,1560,2100,640);tz(c,SU[0],0)
def en(x,y,k,f):c.save();c.translate(x,y);c.scale(k,k);f();c.restore()
# fuera de la zona segura: adornos para tele y compu
for k,x,y,z,r in((1,170,330,2.1,-.3),(3,2390,330,2.1,.3),(4,330,700,1.7,.2),(5,2270,690,1.7,.2),(2,620,200,1.9,-.3),(6,1960,210,1.9,.2),(4,1290,150,1.7,0),(2,860,1290,1.8,.2),(6,1700,1290,1.8,-.2),(5,1290,1270,1.6,0)):dulce(c,k,x,y,z,r)
en(330,1230,1.0,lambda:e4.animal(c,'gato',0,0,1));en(2240,1230,1.0,lambda:e4.animal(c,'perro',0,0,1))
# zona segura x 507-2053, y 508-932
en(745,722,.47,lambda:pulpi(c,0,0,1,1,1,.8,0,(.5,.1)))
txt(c,'PULPIÑATA',1470,632,180,AM,1,-.02)
txt(c,'Inglés para niños',1470,767,90,(1,1,1),1,-.02)
txt(c,'¡Un video nuevo cada día!',1470,862,56,(1,1,1),1,-.02)
s.write_to_png('/home/claude/pulpi/pulpinata-portada-youtube.png')
from PIL import Image,ImageDraw
a=Image.open('/home/claude/pulpi/pulpinata-portada-youtube.png').convert('RGB')
p=Image.open('/home/claude/pulpi/pulpinata-foto-de-perfil.png').convert('RGB');m=Image.new('L',p.size,0);ImageDraw.Draw(m).ellipse((0,0,1079,1079),fill=255)
o=Image.new('RGB',(1700,900),(255,255,255));o.paste(a.resize((1100,619)),(0,0));o.paste(a.crop((507,508,2053,932)).resize((900,247)),(0,640));o.paste(p.resize((560,560)),(1120,20),m.resize((560,560)));o.save('/tmp/m.png')
