import numpy as np,json,wave,sys
import os
BASE=os.environ.get('PULPI_BASE','/home/claude/pulpi')
SR=44100
from piper import PiperVoice,SynthesisConfig
def tts(d,n):return PiperVoice.load(f'{BASE}/voz/{d}/{n}.onnx')
V={'n':tts('vits-piper-es_MX-claude-high','es_MX-claude-high'),'p':tts('vits-piper-es_MX-ald-medium','es_MX-ald-medium'),'e':tts('vits-piper-en_US-ljspeech-high','en_US-ljspeech-high')}
import sherpa_onnx as so,re,unicodedata,difflib
P=BASE+'/sherpa-onnx-whisper-base/base-'
OI={l:so.OfflineRecognizer.from_whisper(P+'encoder.int8.onnx',P+'decoder.int8.onnx',P+'tokens.txt',language=l) for l in('es','en')}
def oye(x,l):
    s=OI[l].create_stream();s.accept_waveform(SR,np.concatenate([np.zeros(9000),x,np.zeros(20000)]).astype('f4'));OI[l].decode_stream(s);return s.result.text
nor=lambda z:re.sub('[^a-z0-9]','',unicodedata.normalize('NFD',z.lower()).encode('ascii','ignore').decode())
NU={'1':'one','2':'two','3':'three','4':'four','5':'five','6':'six','7':'seven','8':'eight','9':'nine','10':'ten','i':'eye'}
# voz, velocidades, tonos: se graban varias tomas y se queda la que mejor se entiende
C={'n':(['n'],(1.0,.95,1.08),(1.06,)),'p':(['p','n'],(.72,.8,.88),(1.3,1.38,1.22)),'e':(['e'],(.7,.8,.6,.9),(1.0,1.06)),'a':(['p'],(.8,),(1.0,))}
def di(q,txt,libre=False,tono=1):
    risa=nor(txt).startswith(('jaja','jiji','jeje','nonono'));mejor=None
    for vv in C[q][0]:
        for v in C[q][1]:
            for k0 in C[q][2]:
                k=k0*tono
                g=list(V[vv].synthesize(txt,SynthesisConfig(length_scale=1/v)));x=np.concatenate([c.audio_float_array for c in g]);r=g[0].sample_rate
                n=int(len(x)*SR/r/k);x=np.interp(np.linspace(0,len(x)-1,n),np.arange(len(x)),x)
                x=x/abs(x).max()*.8;i=np.where(abs(x)>.012)[0];x=x[max(0,i[0]-2600):i[-1]+2600]
                f=np.linspace(0,1,700);x[:700]*=f;x[-700:]*=f[::-1]
                h=oye(x,'en' if q=='e' else 'es');o=nor(h);o=NU.get(o,o) if q=='e' else o
                p=difflib.SequenceMatcher(None,o,nor(txt)).ratio()-(.03 if vv!=C[q][0][0] else 0)
                if risa:p=1-abs(len(x)/SR-1.4) if re.search('ja|ha|ah|no|je',o) else 0
                if mejor is None or p>mejor[0]:mejor=(p,x,h)
                if p>=.97 or libre:break
            if mejor[0]>=.97 or libre:break
        if mejor[0]>=.97 or libre:break
    if q=='e' and mejor[0]<.97:
        art='' if nor(txt) in('big','small','up','down','fast','slow') else 'The '
        for z in (txt.lower()[:-1],txt[:-1]+'!',art+txt.lower(),txt.lower()[:-1]+','):
            for v in(.65,.8,1,.65,.8):
                g=list(V['e'].synthesize(z,SynthesisConfig(length_scale=1/v)));x=np.concatenate([c.audio_float_array for c in g]);r=g[0].sample_rate
                n=int(len(x)*SR/r/1.03);x=np.interp(np.linspace(0,len(x)-1,n),np.arange(len(x)),x);x=x/abs(x).max()*.8;i=np.where(abs(x)>.012)[0];x=x[max(0,i[0]-2600):i[-1]+2600]
                f=np.linspace(0,1,700);x[:700]*=f;x[-700:]*=f[::-1];h=oye(x,'en');o=nor(h);o=NU.get(o,o)
                p=difflib.SequenceMatcher(None,o,nor(z)).ratio()-(.02 if z.startswith('The') else 0)
                if p>mejor[0]:mejor=(p,x,h+'  ['+z+']')
            if mejor[0]>=.97:break
    print(q,round(mejor[0],2),txt,'->',mejor[2]);return mejor[1]
lin=lambda d:np.arange(int(d*SR))/SR
def pop(f=500):u=lin(.16);return .5*np.sin(2*np.pi*(f*u+1800*u*u))*np.exp(-u*22)
def ding():u=lin(.7);return .22*(np.sin(2*np.pi*1318*u)+.5*np.sin(2*np.pi*1976*u))*np.exp(-u*6)
def boing():u=lin(.5);return .3*np.sin(2*np.pi*(180*u+14*np.sin(2*np.pi*9*u)))*np.exp(-u*6)
def eruc():
    u=lin(.65);f=95-30*u;s=np.sign(np.sin(2*np.pi*np.cumsum(f)/SR+2*np.sin(2*np.pi*23*u)));s=np.convolve(s,np.ones(60)/60,'same');return .55*s*np.sin(np.pi*u/.65)**.4

def achu():
    u=lin(.5);return .5*np.random.randn(len(u))*np.exp(-u*9)*np.clip(u*60,0,1)
def sube(a=300,b=1200,d=.5):
    u=lin(d);return .25*np.sin(2*np.pi*(a*u+(b-a)*u*u/2/d))*np.sin(np.pi*u/d)
def hip():
    u=lin(.16);return .42*np.sin(2*np.pi*(240*u+1900*u*u))*np.sin(np.pi*u/.16)**.6
SON={'hip':hip,'pop':pop,'ding':lambda:ding()*.3,'boing':boing,'eructo':eruc,'achu':achu,'sube':sube,'baja':lambda:sube(1200,250),'tic':lambda:pop(700)*.5,'golpe':lambda:pop(120)*1.6}
def bombo():
    u=lin(.22);return .38*np.sin(2*np.pi*(48*u+9*(1-np.exp(-u*28))))*np.exp(-u*14)
def palma():
    u=lin(.14);r=np.random.default_rng(3).standard_normal(len(u));r=r-np.convolve(r,np.ones(9)/9,'same');return .1*r*np.exp(-u*32)
AC=[(60,64,67,72),(60,64,69,72),(60,65,69,72),(62,67,71,74)]
def nota(t,grado,bpm,tr_=0):
    return AC[int(t/(60/bpm*4)+1e-6)%4][grado]+tr_
_cache={}
def _palabra(q,txt):
    """la toma mas clara de una palabra suelta, para luego cantarla"""
    if (q,txt) in _cache:return _cache[q,txt]
    m=None
    for z in(txt+'.',txt+'!',txt.lower(),txt.lower()+',',txt+'.',txt+'!',txt.lower()):
        for v in(.8,.7,.9,.6):
            g=list(V[q].synthesize(z,SynthesisConfig(length_scale=1/v)));x=np.concatenate([c.audio_float_array for c in g]).astype(float);r=g[0].sample_rate
            x=x/abs(x).max()*.8;i=np.where(abs(x)>.012)[0];x=x[max(0,i[0]-int(r*.05)):i[-1]+int(r*.05)]
            y=np.interp(np.linspace(0,len(x)-1,int(len(x)*SR/r)),np.arange(len(x)),x);h=oye(y,'en' if q=='e' else 'es');o=nor(h);o=NU.get(o,o)
            p=difflib.SequenceMatcher(None,o,nor(txt)).ratio()-(.5 if z.startswith('The') else 0)
            if m is None or p>m[0]:m=(p,x,r,h)
            if p>=.97:break
        if m[0]>=.97:break
    print('toma',round(m[0],2),txt,'->',m[3]);_cache[q,txt]=m;return m
def canta(q,txt,midi,dur):
    import pyworld as pw
    _,x,r,_h=_palabra(q,txt);f0,tt=pw.harvest(x,r,f0_floor=80,f0_ceil=600);sp=pw.cheaptrick(x,f0,tt,r);ap=pw.d4c(x,f0,tt,r)
    # solo se estira (o encoge) el centro de la vocal; principio y final de la palabra quedan naturales
    n=len(f0);von=np.where(f0>0)[0];v0,v1=von[0],von[-1];L=v1-v0+1;m0,m1=v0+int(L*.38),v0+int(L*.68);N=int(dur/.005)
    d=np.ones(n);fijo=n-(m1-m0);cen=max(.35*(m1-m0),N-fijo);d[m0:m1]=cen/(m1-m0);N=int(d.sum())
    von=f0>0
    c=np.cumsum(d);idx=np.clip(np.searchsorted(c,np.arange(N)+.5),0,n-1)
    k=np.arange(N)*.005;hz=440*2**((midi-69)/12);f=hz*(1-.06*np.exp(-k*28))*(1+.008*np.sin(2*np.pi*5.5*k)*np.clip((k-.25)*5,0,1))
    y=pw.synthesize(np.where(von[idx],f,0),sp[idx].copy(order='C'),ap[idx].copy(order='C'),r)
    y=np.interp(np.linspace(0,len(y)-1,int(len(y)*SR/r)),np.arange(len(y)),y);y=y/abs(y).max()*.85
    e=min(1500,len(y)//4);y[:120]*=np.linspace(0,1,120);y[-e:]*=np.linspace(1,0,e);return y
class Guion:
    def __init__(s):s.t=.25;s.ev=[];s.tr=[]
    def habla(s,q,txt,pausa=.25,libre=False,tono=1,**k):
        x=di(q,txt,libre,tono);s.tr.append((s.t,x,q));s.ev.append(dict(t=s.t,d=len(x)/SR,tipo='voz',q=q,**k));s.t+=len(x)/SR+pausa
    def pon(s,tipo,adelante=0,son=None,**k):
        s.ev.append(dict(t=s.t,d=0,tipo=tipo,son=son,**k));s.t+=adelante
    def palabra(s,en,pausa=.35,dice=None,**k):
        s.pon('palabra',txt=en.upper(),son='ding',**k);s.habla('e',dice or en.capitalize()+'.',pausa)
    def en(s,t):s.t=t
    def canto(s,txt,ts,grados,bpm=120,tr_=0,q='e',ult=.85,corto=.42,letrero=True,dice=None,**k_):
        """dice la palabra a ritmo en los tiempos ts (natural: cantada con sintetizador se entendia mal, ver LEEME)"""
        _,x,r,_h=_palabra(q,dice or txt)
        for i,(t,g) in enumerate(zip(ts,grados)):
            k=1.0+.03*g;n=int(len(x)*SR/r/k);y=np.interp(np.linspace(0,len(x)-1,n),np.arange(len(x)),x);y=y/abs(y).max()*.9
            s.tr.append((t-.05,y,q));s.ev.append(dict(t=t,d=n/SR,tipo='voz',q=q,canta=1))
            if letrero:s.ev.append(dict(t=t,d=0,tipo='palabra',txt=txt.upper(),**k_))
        s.t=ts[-1]+ult
    def turno(s):
        s.pon('turno')
        for _ in range(3):s.pon('_',.35,son='tic')
        s.t+=.25
    def mezcla(s,nombre,bpm=112,tr_=0,acordes=None,melodia=None,ritmo=False):
        s.ev.sort(key=lambda e:e['t'])
        T=s.t;N=int(T*SR);voz=np.zeros(N+SR);boca=np.zeros(N+SR);fx=np.zeros(N+SR);mu=np.zeros(N+SR)
        for a,x,q in s.tr:
            i=int(a*SR);voz[i:i+len(x)]+=x
            if q=='p':boca[i:i+len(x)]+=x
        def add(b,a,x):
            i=int(a*SR);b[i:i+len(x)]+=x[:max(0,len(b)-i)]
        for e in s.ev:
            for z in str(e.get('son') or '').split():add(fx,e['t'],SON[z]())
        B=60/bpm;m=lambda n:440*2**((n+tr_-69)/12)
        def pizz(n,g):u=lin(.32);return g*(np.sin(2*np.pi*m(n)*u)+.35*np.sin(4*np.pi*m(n)*u))*np.exp(-u*13)
        ac=acordes or [(48,[64,67,72]),(45,[64,69,72]),(41,[65,69,72]),(43,[65,67,71])]
        me=melodia or [76,None,79,76,74,72,None,74, 72,None,76,72,71,69,None,71, 69,72,None,77,76,74,72,None, 71,None,74,77,76,74,71,None]
        k=0
        while k*B/2<T-.3:
            a=k*B/2;c=ac[(k//8)%4]
            if k%4==0:add(mu,a,pizz(c[0],.13))
            if k%4==2:[add(mu,a,pizz(n,.045)) for n in c[1]]
            if me[k%32] and (k//32)%2==1:add(mu,a,pizz(me[k%32],.05))
            if ritmo and not any(z-.2<a<z+len(q_)/SR for z,q_,_ in s.tr):
                if k%4==0:add(mu,a,bombo())
                if k%4==2:add(mu,a,palma())
            k+=1
        env=np.convolve(abs(voz),np.ones(4000)/4000,'same');mu*=1-.72*np.clip(env*8,0,1)
        f=np.ones(N+SR);f[N-SR//3:N]=np.linspace(1,0,SR//3);f[N:]=0
        x=(voz+fx*.75+mu)*f;x=np.tanh(x*1.15);x=x/abs(x).max()*.9
        w=wave.open(nombre+'.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x[:N]*32767).astype('<i2').tobytes())
        b=[float(np.sqrt((boca[int(i*SR/30):int((i+1)*SR/30)+1]**2).mean())) for i in range(int(T*30))]
        json.dump(dict(T=T,ev=s.ev,boca=b),open(nombre+'.json','w'),ensure_ascii=False);print(nombre,round(T,1),'s')
