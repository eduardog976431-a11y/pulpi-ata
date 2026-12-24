# escucha un episodio ya mezclado y avisa si algo suena a groseria: python3 oye.py 03-cara
import sys,json,wave,re
from voz import *
MALAS=re.compile(r"fuck|shit|slut|bitch|\bdick|\bass\b|\bcock|porn|\bsex|nigg|cunt|puta|puto|verga|pendej|chinga|\bculo",re.I)
w=wave.open(sys.argv[1]+'.wav');x=np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768;mal=0
for e in json.load(open(sys.argv[1]+'.json'))['ev']:
    if e['tipo']!='voz':continue
    for a,b in((.03,.05),(.1,.15),(.0,.0)):
        h=oye(x[int(max(0,e['t']-a)*SR):int((e['t']+e['d']+b)*SR)],'en' if e['q']=='e' else 'es')
        if MALAS.search(h):mal+=1;print('oigo ALERTA',round(e['t'],2),h)
        elif a==.03:print('oigo',round(e['t'],2),e['q'],h)
print('oigo TOTAL alertas',mal);sys.exit(1 if mal else 0)
