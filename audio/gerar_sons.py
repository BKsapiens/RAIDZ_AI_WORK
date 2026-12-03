import numpy as np, subprocess, os, wave
SR=44100
rng=np.random.default_rng(7)
OUT='/home/claude/sons/out'; os.makedirs(OUT,exist_ok=True)
def t(d): return np.arange(int(SR*d))/SR
def env(n,a=0.005,r=None,curve=4):
    x=np.ones(n); na=max(1,int(a*SR)); x[:na]=np.linspace(0,1,na)
    tt=np.linspace(0,1,n); x*=np.exp(-curve*tt) if r is None else 1
    return x
def adsr(n,a,d,s,r):
    a,d,r=[max(1,int(v*SR)) for v in (a,d,r)]; sus=max(0,n-a-d-r)
    return np.concatenate([np.linspace(0,1,a),np.linspace(1,s,d),np.full(sus,s),np.linspace(s,0,r)])[:n]
def sine(f,d,ph=0):
    tt=t(d); f=np.broadcast_to(f,tt.shape) if np.ndim(f) else np.full(tt.shape,f)
    return np.sin(2*np.pi*np.cumsum(f)/SR+ph)
def saw(f,d):
    tt=t(d); f=np.full(tt.shape,f) if np.ndim(f)==0 else f
    p=np.cumsum(f)/SR; return 2*(p%1)-1
def sq(f,d,duty=0.5):
    tt=t(d); f=np.full(tt.shape,f) if np.ndim(f)==0 else f
    p=(np.cumsum(f)/SR)%1; return np.where(p<duty,1.0,-1.0)
def noise(d): return rng.uniform(-1,1,int(SR*d))
def lp(x,fc):
    a=np.exp(-2*np.pi*fc/SR); y=np.zeros_like(x); s=0
    for i in range(len(x)): s=(1-a)*x[i]+a*s; y[i]=s
    return y
def lp_fast(x,fc):
    from scipy.signal import butter,lfilter
    b,a=butter(2,min(fc/(SR/2),0.99)); return lfilter(b,a,x)
def hp(x,fc):
    from scipy.signal import butter,lfilter
    b,a=butter(2,fc/(SR/2),'high'); return lfilter(b,a,x)
def bp(x,lo,hi):
    from scipy.signal import butter,lfilter
    b,a=butter(2,[lo/(SR/2),min(hi/(SR/2),0.99)],'band'); return lfilter(b,a,x)
def sweep(f0,f1,d,exp=True):
    n=int(SR*d); return np.geomspace(f0,f1,n) if exp else np.linspace(f0,f1,n)
def pad(x,d):
    n=int(SR*d); return np.pad(x,(0,max(0,n-len(x))))[:n] if len(x)<n else x
def mix(*xs):
    n=max(len(x) for x in xs); y=np.zeros(n)
    for x in xs: y[:len(x)]+=x
    return y
def delay(x,ms,fb=0.35,mixv=0.3,rep=4):
    d=int(SR*ms/1000); y=np.pad(x,(0,d*rep))
    for k in range(1,rep+1): y[d*k:d*k+len(x)]+=x*(fb**k)*mixv/fb
    return y
def reverb(x,size=0.3,wet=0.25):
    ir_n=int(SR*size*2); ir=noise(ir_n/SR)*np.exp(-np.linspace(0,8,ir_n)); ir=lp_fast(ir,6000)
    from scipy.signal import fftconvolve
    w=fftconvolve(x,ir); w=np.pad(w,(0,max(0,len(x)+ir_n-len(w))))[:len(x)+ir_n]; w/=max(1e-9,np.max(np.abs(w)))
    y=np.pad(x,(0,ir_n))*(1-wet)+w*wet*np.max(np.abs(x)); return y
def save(nome,x,peak=0.9,stereo=False):
    x=np.asarray(x,float); x=x/max(1e-9,np.max(np.abs(x)))*peak
    # fade final curto
    f=min(len(x),int(0.01*SR)); x[-f:]*=np.linspace(1,0,f)
    w=f'{OUT}/{nome}.wav'
    with wave.open(w,'wb') as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(SR); wf.writeframes((x*32767).astype('<i2').tobytes())
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',w,'-c:a','libvorbis','-q:a','6',f'{OUT}/{nome}.ogg']); os.remove(w)

# ---------------- INTERFACE
d=0.05; x=sine(2400,d)*env(int(SR*d),0.001,curve=9)+0.3*sine(4800,d)*env(int(SR*d),0.001,curve=14); save('ui_hover',x,0.5)
d=0.09; x=sq(sweep(900,620,d),d,0.3)*env(int(SR*d),0.001,curve=10); x=lp_fast(x,5000)+0.5*noise(d)*env(int(SR*d),0.0005,curve=40); save('ui_click',x,0.7)
d=0.5; a=sine(1318,d)*adsr(int(SR*d),0.002,0.1,0.3,0.35); b=np.pad(sine(1975,d-0.07)*adsr(int(SR*(d-0.07)),0.002,0.1,0.3,0.3),(int(0.07*SR),0))
x=mix(a,b)+0.25*mix(sine(2636,d)*env(int(SR*d),0.001,curve=8)); save('ui_compra',reverb(x,0.25,0.2),0.75)
d=0.28; x=saw(110,d)*0.6+saw(116,d)*0.6; x=lp_fast(x,1200)*adsr(int(SR*d),0.005,0.05,0.8,0.08); save('ui_erro',x,0.6)
d=1.1; f=sweep(200,2400,d); x=saw(f,d)*0.3+bp(noise(d),400,6000)*np.linspace(0.2,1,int(SR*d))
x=x*adsr(int(SR*d),0.4,0.2,0.9,0.15); spark=np.zeros(int(SR*1.6))
for k in range(14):
    s=int(SR*(0.9+rng.uniform(0,0.6))); dd=0.12; tone=sine(rng.uniform(2500,5200),dd)*env(int(SR*dd),0.001,curve=12); spark[s:s+len(tone)]+=tone[:len(spark)-s]*0.5
save('ui_pacote_abrir',reverb(mix(x,spark),0.4,0.3),0.85)
d=0.7; x=mix(*[sine(f,d)*env(int(SR*d),0.002,curve=5)*0.35 for f in (1568,2093,2637,3136)]); x+=0.3*bp(noise(d),3000,9000)*env(int(SR*d),0.01,curve=6)
save('ui_carta_revelar',reverb(x,0.4,0.35),0.7)
notas=[523,659,784,1047]; seg=[]
for i,f in enumerate(notas):
    dd=0.14 if i<3 else 0.6; seg.append(np.pad((sq(f,dd,0.25)*0.4+sine(f,dd))*adsr(int(SR*dd),0.003,0.05,0.6,0.05 if i<3 else 0.4),(int(i*0.11*SR),0)))
save('ui_resgate',reverb(lp_fast(mix(*seg),7000),0.35,0.3),0.75)
d=1.4; hit=lp_fast(noise(0.4),1500)*env(int(SR*0.4),0.001,curve=7)+sine(sweep(120,45,0.4),0.4)*env(int(SR*0.4),0.001,curve=5)
ch=mix(*[saw(f,d)*0.25 for f in (110,164.8,220,261.6)]); ch=lp_fast(ch,1800)*adsr(int(SR*d),0.01,0.3,0.4,0.8)
save('ui_round_inicio',reverb(mix(hit*1.4,ch),0.6,0.3),0.9)

# ---------------- CARTAS
d=0.35; x=bp(noise(d),500,4000)*np.sin(np.linspace(0,np.pi,int(SR*d)))**2; save('carta_arremesso',x,0.6)
d=2.2; pop=sine(sweep(260,60,0.18),0.18)*env(int(SR*0.18),0.001,curve=6)
his=lp_fast(noise(d),3500)*adsr(int(SR*d),0.03,0.4,0.5,1.4); save('carta_smoke',mix(pop*1.2,his*0.7),0.85)
d=1.6; bang=noise(0.25)*env(int(SR*0.25),0.0005,curve=12)+sine(sweep(180,50,0.25),0.25)*env(int(SR*0.25),0.001,curve=8)
ring=sine(3800,d)*env(int(SR*d),0.001,curve=3)*0.25; save('carta_flash',reverb(mix(bang*1.3,ring),0.4,0.3),0.9)
d=1.0; f=sweep(1800,70,d); zap=sq(f,d,0.3)*0.4+saw(f*1.01,d)*0.4
crack=np.zeros(int(SR*d))
for k in range(25):
    s=int(SR*rng.uniform(0,0.7)); dd=0.012; crack[s:s+int(SR*dd)]+=noise(dd)*rng.uniform(0.4,1)
sub=sine(sweep(90,35,d),d)*0.8
x=(lp_fast(zap,6000)+crack*0.8+sub)*adsr(int(SR*d),0.002,0.15,0.6,0.6); save('carta_pem',reverb(x,0.3,0.2),0.9)
d=0.4; x=bp(noise(d),800,7000)*np.exp(-np.linspace(0,1,int(SR*d))*4)*np.minimum(1,np.linspace(0,8,int(SR*d)))
x+=0.4*sine(sweep(300,1200,d),d)*env(int(SR*d),0.005,curve=6); save('carta_dash',x,0.75)
beat=np.zeros(int(SR*1.4))
for s0 in (0,0.18,0.7,0.88):
    dd=0.16; th=sine(sweep(90,45,dd),dd)*env(int(SR*dd),0.002,curve=7); s=int(SR*s0); beat[s:s+len(th)]+=th
ris=saw(sweep(200,900,1.4),1.4)*0.15*np.linspace(0,1,int(SR*1.4)); save('carta_adrenalina',mix(beat,lp_fast(ris,3000)),0.85)
d=0.35; clk=noise(0.02)*env(int(SR*0.02),0.0005,curve=30); bip=np.pad(sine(1760,0.08)*adsr(int(SR*0.08),0.002,0.01,0.8,0.03),(int(0.12*SR),0))
bip2=np.pad(sine(2349,0.08)*adsr(int(SR*0.08),0.002,0.01,0.8,0.03),(int(0.22*SR),0)); save('carta_implantar',mix(clk,bip*0.5,bip2*0.5),0.7)
d=1.0; th=sine(sweep(140,40,0.5),0.5)*env(int(SR*0.5),0.001,curve=5)
zz=sq(sweep(600,90,0.8),0.8,0.4)*env(int(SR*0.8),0.002,curve=4)*0.4; save('carta_mina',mix(th*1.3,lp_fast(zz,3000)),0.9)
d=0.55; x=saw(sweep(2000,300,d),d)*0.3+bp(noise(d),1500,6000)*0.6; x*=env(int(SR*d),0.002,curve=5)
hitc=np.pad(noise(0.04)*env(int(SR*0.04),0.0005,curve=20),(int(0.45*SR),0)); save('carta_gancho',mix(x,hitc),0.75)
d=0.8; x=mix(*[sine(f,d)*0.3 for f in (880,1320,1760)])*adsr(int(SR*d),0.02,0.2,0.3,0.5)
x+=bp(noise(d),3000,9000)*env(int(SR*d),0.05,curve=4)*0.3; save('carta_troca',reverb(x,0.3,0.3),0.7)
d=1.2; lfo=np.sin(2*np.pi*6*t(d)); x=sine(220+40*lfo,d)*0.5+sine(330+60*lfo,d)*0.3; x*=adsr(int(SR*d),0.1,0.2,0.7,0.6); save('carta_cortina',x,0.7)
d=0.3; x=sq(sweep(2400,900,0.12),0.12,0.2)*env(int(SR*0.12),0.001,curve=8); x=lp_fast(x,6000)
imp=np.pad(noise(0.03)*env(int(SR*0.03),0.0005,curve=25)*0.6,(int(0.15*SR),0)); save('carta_rastreador',mix(x,imp),0.7)
d=0.6; x=lp_fast(noise(d),2500)*np.exp(-np.linspace(0,1,int(SR*d))*6)*np.minimum(1,np.linspace(0,20,int(SR*d))); save('carta_puf',x,0.7)

# ---------------- MUSICA DO LOBBY (loop 32 compassos? 16 compassos a 100 BPM = 38.4s)
bpm=100; beat_s=60/bpm; bars=16; total=bars*4*beat_s; N=int(SR*total)
mus=np.zeros(N)
def put(sig,at,g=1.0):
    s=int(at*SR); e=min(N,s+len(sig)); mus[s:e]+=sig[:e-s]*g
# progressão Am - F - C - G (em lá menor), 2 compassos cada? 4 compassos por acorde-volta
prog=[(220,261.63,329.63),(174.61,220,261.63),(261.63,329.63,392),(196,246.94,293.66)]
baixo=[110,87.31,130.81,98]
for bar in range(bars):
    ch=prog[(bar//2)%4]; bs=baixo[(bar//2)%4]; t0=bar*4*beat_s
    # pad
    dpad=4*beat_s; pd=mix(*[ (saw(f,dpad)+saw(f*1.004,dpad))*0.12 for f in ch]); pd=lp_fast(pd,1400)*adsr(len(pd),0.3,0.3,0.8,0.6)
    put(pd,t0,0.9)
    # baixo em colcheias
    for k in range(8):
        dd=beat_s/2*0.9; b=lp_fast(sq(bs,dd,0.5)*0.5+sine(bs,dd)*0.6,700)*adsr(int(SR*dd),0.005,0.05,0.7,0.05); put(b,t0+k*beat_s/2,0.55 if k%2 else 0.7)
    if bar>=2:
        # bateria: bumbo 1 e 3, caixa 2 e 4, chimbal colcheias
        for k in range(4):
            if k in (0,2):
                kk=sine(sweep(140,45,0.25),0.25)*env(int(SR*0.25),0.001,curve=6); put(kk,t0+k*beat_s,1.0)
            else:
                sn=bp(noise(0.2),900,6000)*env(int(SR*0.2),0.001,curve=10)+sine(190,0.2)*env(int(SR*0.2),0.001,curve=14)*0.5; put(sn,t0+k*beat_s,0.55)
        for k in range(8):
            hh=hp(noise(0.05),7000)*env(int(SR*0.05),0.0005,curve=18); put(hh,t0+k*beat_s/2,0.25 if k%2 else 0.15)
    if bar>=8:
        # arpejo (lead) com delay
        notas=[ch[0]*2,ch[1]*2,ch[2]*2,ch[1]*2]
        for k in range(8):
            f=notas[k%4]; dd=beat_s/2*0.8; ld=(sq(f,dd,0.25)*0.25+sine(f,dd)*0.4)*adsr(int(SR*dd),0.003,0.08,0.4,0.05); put(lp_fast(ld,5000),t0+k*beat_s/2,0.35)
# crossfade final/inicio leve pra loop limpo
save('musica_lobby',mus,0.8)
print(sorted(os.listdir(OUT)))
