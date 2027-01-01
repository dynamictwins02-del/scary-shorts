"""python3 make_short.py story.json out.mp4   (add --stills to draw one frame per beat)"""
import sys,json,math,subprocess,os,re
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H,FPS,SR=1080,1920,30,24000
TMP='/tmp/short%d'%os.getpid()
HERE=os.path.dirname(os.path.abspath(__file__))
INTER='/usr/share/fonts/opentype/inter/Inter-%s.otf'
F=lambda n,s:ImageFont.truetype(INTER%n,s)
CAPF=ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf',84)
def blur(im,r): return im.filter(ImageFilter.GaussianBlur(r))
def arr(im): return np.asarray(im.convert('RGB')).astype(np.float32)
def glow(cx,cy,rx,ry,p=2.0):
    y,x=np.mgrid[0:H,0:W].astype(np.float32)
    return np.exp(-(((x-cx)/rx)**2+((y-cy)/ry)**2)**(p/2))[...,None]
def wrap(d,t,f,w):
    out=[];cur=''
    for x in t.split():
        n=(cur+' '+x).strip()
        if d.textlength(n,font=f)>w: out.append(cur);cur=x
        else: cur=n
    return out+[cur]
# ---- scenes: build(beat) -> f(t,dur) returning float32 HxWx3 ----
def cam(img,z,dx=0,dy=0):
    M=np.float32([[z,0,W/2*(1-z)+dx],[0,z,H/2*(1-z)+dy]])
    return cv2.warpAffine(img,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def phone(b):
    def draw(n,dots=0):
        im=Image.new('RGB',(W,H),(7,8,12));d=ImageDraw.Draw(im)
        d.rounded_rectangle((90,190,990,1330),70,fill=(16,18,25),outline=(48,52,66),width=4)
        d.text((150,235),b['clock']+' AM',font=F('SemiBold',44),fill=(200,205,218))
        d.text((540,345),b.get('name','roommate'),font=F('SemiBold',50),fill=(235,238,245),anchor='mm')
        d.line((90,410,990,410),fill=(40,44,56),width=3)
        y=460;f=F('Medium',54)
        for who,t in b['msgs'][:n]:
            if who=='typing':
                d.rounded_rectangle((135,y,335,y+110),52,fill=(42,46,59))
                for i in range(3):
                    if dots: 
                        c=205 if i==dots-1 else 110
                        d.ellipse((180+i*42,y+43,204+i*42,y+67),fill=(c,c,c+10))
                y+=140;continue
            ls=wrap(d,t,f,560);w=max(d.textlength(l,font=f) for l in ls)+80;h=len(ls)*70+52
            x=135 if who=='them' else 945-w
            d.rounded_rectangle((x,y,x+w,y+h),46,fill=(42,46,59) if who=='them' else (104,30,38))
            for i,l in enumerate(ls): d.text((x+40,y+24+i*70),l,font=f,fill=(240,242,248))
            y+=h+34
        return arr(im)+glow(540,760,700,900)*np.float32([5,8,16])
    n=len(b['msgs']);typing=b['msgs'][-1][0]=='typing'
    base=[draw(n-1),draw(n)] if not typing else [draw(n-1)]+[draw(n,k) for k in (1,2,3)]
    pop=b.get('pop',.12)
    def f(t,dur):
        if typing:
            u=t/dur
            on=.38<u<.62 or u>.78
            img=base[1+int(t*3.2)%3] if on else base[0]
        else: img=base[1] if t>pop else base[0]
        shake=math.sin(t*150)*7*max(0,1-t/.45) if b.get('sfx') else 0
        return cam(img,1+.035*t/dur,shake)
    return f
def door(b,feet=False):
    im=Image.new('RGB',(W,H),(17,18,24));d=ImageDraw.Draw(im)
    d.rectangle((0,1500,W,H),fill=(11,10,12))
    d.rectangle((195,170,885,1500),fill=(27,24,25))
    d.rectangle((225,200,855,1488),fill=(44,35,32))
    for y0,y1 in((270,760),(850,1400)):
        for x0,x1 in((285,515),(565,795)):
            d.rectangle((x0,y0,x1,y1),fill=(35,28,26));d.line((x0,y1,x1,y1,x1,y0),fill=(62,50,45),width=5);d.line((x0,y1,x0,y0,x1,y0),fill=(20,16,15),width=5)
    d.ellipse((765,835,825,895),fill=(120,100,66));d.ellipse((777,843,803,869),fill=(200,175,120))
    d.ellipse((524,560-10,556,582),fill=(140,125,90));d.ellipse((531,557,549,575),fill=(230,205,140))
    base=arr(blur(im,1.6))*(.28+.95*glow(540,1150,620,900))
    slit=np.zeros((H,W,1),np.float32);slit[1484:1500,228:852]=1
    sh=np.ones((H,W,1),np.float32)
    y,x=np.mgrid[0:H,0:W].astype(np.float32)
    spill=np.where(y>1498,np.exp(-(y-1498)/150),0)*np.exp(-((x-540)/(330+np.maximum(y-1498,0)*.8))**4)
    spill=spill[...,None]
    mask=np.zeros((H,W,1),np.float32)
    for cx in(450,610):
        s=1+np.maximum(y-1498,0)/420
        mask[...,0]=np.maximum(mask[...,0],(np.abs((x-540)-(cx-540)*s)<48*s)*(y>1482))
    mask=cv2.GaussianBlur(mask,(31,31),0)[...,None]
    c=np.float32([255,205,130])
    def f(t,dur):
        fl=.92+.08*math.sin(t*23)*math.sin(t*7.1)
        k=min(1,max(0,(t-.5)/.5)) if feet else 0
        lit=1-.96*k*mask
        img=base+(slit*c+spill*c*.62)*fl*lit
        dx=0
        if feet:
            for q in b['_knocks']:
                if 0<=t-q<.25: dx=math.sin((t-q)*110)*12*(1-(t-q)/.25)
        return cam(img,1.02+(.10 if not feet else .05)*t/dur,dx)
    return f
def peephole(b):
    S=1080;im=Image.new('RGB',(S,S),(150,140,112));d=ImageDraw.Draw(im);c=540;v=(c,500)
    far=(465,425,615,600)
    d.polygon([(0,0),(S,0),(far[2],far[1]),(far[0],far[1])],fill=(176,170,146))
    d.polygon([(0,S),(S,S),(far[2],far[3]),(far[0],far[3])],fill=(92,58,50))
    d.polygon([(0,0),(far[0],far[1]),(far[0],far[3]),(0,S)],fill=(148,138,106))
    d.polygon([(S,0),(far[2],far[1]),(far[2],far[3]),(S,S)],fill=(136,126,98))
    d.rectangle(far,fill=(70,64,52))
    d.rectangle((505,470,575,600),fill=(38,33,30))
    def P(side,u,h): # u 0 near..1 far ; h 0 floor..1 ceil
        k=1-(1-u)**1; k=1-1/(1+u*6);k/=1-1/7
        x=(0 if side<0 else S)*(1-k)+(far[0] if side<0 else far[2])*k
        lo=S*(1-k)+far[3]*k;hi=far[1]*k
        return (x,lo+(hi-lo)*h)
    for s in(-1,1):
        for u in(.02,.16,.36,.62):
            w=.055+.1*u
            d.polygon([P(s,u,0),P(s,u,.78),P(s,u+w,.78),P(s,u+w,0)],fill=(74,48,36),outline=(40,26,20))
    for u in(.03,.14,.32,.6):
        k=(1-1/(1+u*6))/(1-1/7);y=far[1]*k;w=230*(1-k)+14;h=62*(1-k)+4
        d.ellipse((c-w,y-h,c+w,y+h),fill=(255,250,222))
    im=blur(im,1.5);a=arr(im);bl=arr(blur(im,26));a=a*.8+bl*.4
    # barrel lens
    y,x=np.mgrid[0:H,0:W].astype(np.float32);nx=(x-540)/500;ny=(y-800)/500;r=np.sqrt(nx**2+ny**2)
    s=.55+.45*r**2;img=cv2.remap(a,(540+nx*s*540).astype(np.float32),(540+ny*s*540).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    m=np.clip((1-r)/.10,0,1)[...,None];vig=(1-.6*np.clip(r,0,1)**3)[...,None]
    ring=np.exp(-((r-1.03)/.022)**2)[...,None]*np.float32([62,52,34])
    img=img*m*vig*np.float32([.94,1,.84])+ring+np.float32([5,5,7])
    def f(t,dur):
        g=1
        if .72<t/dur<.76 or .80<t/dur<.82: g=.35
        return cam(img*g,1+.05*t/dur,math.sin(t*1.7)*7,math.sin(t*2.3)*6)
    return f
def bed(b):
    def draw(sit):
        im=Image.new('RGB',(W,H),(20,23,34));d=ImageDraw.Draw(im)
        d.rectangle((0,1330,W,H),fill=(12,13,19))
        d.rectangle((610,260,930,760),fill=(66,84,122))
        d.line((770,260,770,760),fill=(20,23,34),width=16);d.line((610,510,930,510),fill=(20,23,34),width=16)
        d.rectangle((90,820,130,1440),fill=(34,28,28));d.rectangle((90,1200,1000,1300),fill=(36,30,30));d.rectangle((960,1080,1000,1440),fill=(34,28,28))
        d.rounded_rectangle((130,1090,1000,1210),40,fill=(70,76,96))
        d.rounded_rectangle((150,1010,400,1110),44,fill=(98,106,130))
        pts=[(300,1210),(330,1120),(420,1085)]
        if sit:
            pts+=[(455,1000),(470,820),(500,730),(560,690),(625,735),(650,830),(690,1000),(760,1070)]
        else: pts+=[(560,1062),(700,1070)]
        pts+=[(900,1080),(1010,1110),(1010,1290),(300,1290)]
        d.polygon(pts,fill=(84,92,116))
        im=blur(im,9 if sit else 5)
        d=ImageDraw.Draw(im)
        a=arr(im)*(.45+.85*glow(650,820,560,680))
        return a
    A,B=draw(0),draw(1)
    def f(t,dur):
        q=b['_end'];k=min(1,max(0,(t-q-.25)/1.1));k=k*k*(3-2*k)
        img=A*(1-k)+B*k
        z=1+.03*t/dur+.10*k
        out=cam(img,z)
        if t>dur-.35: out=out*0
        return out
    return f
scene=lambda b:stage(b) if 'set' in b else SC[b['scene']](b)
SC={'phone':phone,'door':door,'door_feet':lambda b:door(b,True),'peephole':peephole,'bed':bed}
# ---- stick figure stage ----
import actors as AC
import closet;SC.update(closet.SC)
import shadow;SC.update(shadow.SC)
import exitloop;SC.update(exitloop.SC)
def when(v,b): return b['_end']+float(v[3:] or 0) if isinstance(v,str) else float(v)
def bubbles(msgs,dots=0):
    im=Image.new('RGBA',(W,900));d=ImageDraw.Draw(im);y=20;f=F('SemiBold',50)
    for who,t in msgs:
        if who=='typing':
            d.rounded_rectangle((70,y,270,y+104),50,fill=(48,53,70,245))
            for i in range(3): c=230 if i==dots-1 else 120;d.ellipse((115+i*42,y+40,139+i*42,y+64),fill=(c,c,c,255))
            y+=130;continue
        ls=wrap(d,t,f,620);w=max(d.textlength(l,font=f) for l in ls)+76;h=len(ls)*64+44;x=70 if who=='them' else 1010-w
        d.rounded_rectangle((x,y,x+w,y+h),42,fill=(48,53,70,245) if who=='them' else (136,38,46,245))
        for i,l in enumerate(ls): d.text((x+38,y+20+i*64),l,font=f,fill=(246,247,251,255))
        y+=h+24
    a=np.asarray(im).astype(np.float32);return a[...,:3],a[...,3:]/255
VIG=1-.55*np.clip(np.hypot((AC._x-540)/900,(AC._y-900)/1250)-.35,0,1)[...,None]
_sets={}
x0_=lambda c:(c.get('x',0)*.0137)%1
def lunge(b):
    HT={'stand':.9,'loom':.9,'walk':.9,'reachout':.88,'sit':.68,'hide':-.02}
    if 'blackout' not in b or b.get('ending','monster')!='monster': return None  # only monster endings lunge
    c=[c for c in b.get('cast',[]) if c['who']=='it' and c['do'] in HT and c.get('to_size',c.get('size',.8))>=(.45 if c['do']=='hide' else .6)]
    if not c: return None
    c=max(c,key=lambda c:c.get('to_size',c.get('size',.8)));s=c.get('to_size',c.get('size',.8))
    return when(b['blackout'],b)-.5,c.get('to_x',c['x'])+(s*100*c.get('face',1) if c['do']=='reachout' else -420*s if c['do']=='hide' else 0),AC.FLOOR+c.get('to_y',c.get('y',0))-HT[c['do']]*860*s
def stage(b):
    n=b['set']
    if n not in _sets: _sets[n]=np.clip(AC.SETS[n](),0,255).astype(np.uint8)
    bg=_sets[n];cast=b.get('cast',[]);m=b.get('msgs',[]);typing=bool(m) and m[-1][0]=='typing'
    bub=[bubbles(m[:-1])]+([bubbles(m,k) for k in(1,2,3)] if typing else [bubbles(m)]) if m else []
    lab=[]
    for L_ in b.get('labels',[]):
        ft=F('Bold',L_.get('size',70));d_=ImageDraw.Draw(Image.new('RGB',(9,9)));bb=d_.multiline_textbbox((0,0),L_['text'],font=ft,align='center',spacing=14);w_,h_=int(bb[2]-bb[0])+12,int(bb[3]-bb[1])+12
        im_=Image.new('RGBA',(w_,h_));ImageDraw.Draw(im_).multiline_text((6-bb[0],6-bb[1]),L_['text'],font=ft,fill=tuple(L_.get('color',[235,232,220]))+(255,),align='center',spacing=14)
        a_=np.asarray(im_).astype(np.float32);x0=max(0,int(L_['x']-w_/2));y0=max(0,int(L_['y']-h_/2));a_=a_[:H-y0,:W-x0];lab.append(((x0,y0,a_[...,:3],a_[...,3:]/255*.92),when(L_.get('at',0),b)))
    tl=[]
    for c in cast:
        tl.append([(0.,c['do'])]+[(when(t,b),a) for t,a in c.get('then',[])])
    b['_lunge']=lunge(b)
    def f(t,dur):
        img=bg.copy()
        for c,L in zip(cast,tl):
            if t<when(c.get('enter',0),b): continue
            if 'exit' in c and t>when(c['exit'],b): continue
            i=max(j for j,(q,_) in enumerate(L) if q<=t);q,act=L[i];p=AC.ACTS[act](t-q)
            if i and t-q<.22: p=AC.mix(AC.ACTS[L[i-1][1]](t-L[i-1][0]),p,AC.ease((t-q)/.22))
            if c['who']=='it' and b.get('_lunge') and t>b['_lunge'][0]: p=dict(p,mouth='grin')
            if c['who']=='it' and t>.5:  # sudden twitch of the head and arms
                j=(t*.9+x0_(c))%1.55
                if j<.16: p=dict(p,head=p['head']+(26 if j<.06 else -20 if j<.11 else 12),aL=(p['aL'][0]+5,p['aL'][1]-9))
            s0=when(c.get('from',0),b);s1=when(c.get('until',dur),b);k=min(1,max(0,(t-s0)/max(.01,s1-s0)))
            g=lambda a,z,dv: c.get(a,dv)+(c.get(z,c.get(a,dv))-c.get(a,dv))*k
            tgt=img.copy() if 'clip' in c else img
            AC.draw(tgt,c['who'],p,g('x','to_x',540),AC.FLOOR+g('y','to_y',0),g('size','to_size',.8),c.get('face',1),c.get('lit',.95))
            if 'clip' in c: x0,y0,x1,y1=c['clip'];img[y0:y1,x0:x1]=tgt[y0:y1,x0:x1]
        if n in AC.FRONT: AC.FRONT[n](img,t)
        for l,q0 in lab:
            if t>=q0: x0,y0,rgb,al=l;h_,w_=al.shape[:2];r_=img[y0:y0+h_,x0:x0+w_];r_[:]=(r_*(1-al)+rgb*al).astype(np.uint8)
        cam_=b.get('cam','push');u=t/dur;dx=dy=0;z=1.02+.05*u
        if cam_=='pull': z=1.09-.06*u
        if cam_=='still': z=1.02
        if cam_=='zoom': z=1.02+.3*AC.ease(u)
        if cam_=='shake': dx=math.sin(t*41)*7;dy=math.sin(t*53)*5
        for q in b['_knocks']+b['_hits']:
            if 0<=t-q<.25: dx+=math.sin((t-q)*110)*14*(1-(t-q)/.25)
        if b.get('_lunge'):  # the camera dives at the figure's face just before the cut
            q0,fx,fy=b['_lunge'];k=min(1,max(0,(t-q0)/.42))**2.2
            if k>0: z=z*(1+(3.6 if fy>AC.FLOOR-60 else 1.9)*k);dx+=k*z*(540-fx)+math.sin(t*90)*16*k;dy+=k*z*(930-fy)+math.sin(t*71)*16*k
        o=np.ascontiguousarray(cam(img,z,dx,dy).astype(np.float32)*VIG)
        L=b.get('light')
        lk=min(1,max(0,(t-b['_lunge'][0])/.42)) if b.get('_lunge') else 0
        if lk>0: L='lunge'; o*=(.6 if b.get('light')=='dim' else 1)*(1-lk)+1.25*lk
        if L=='flicker' and (t%1.9<.07 or .16<t%1.9<.22 or 1.1<t%1.9<1.15): o*=.22
        if L=='dim': o*=.6
        if b.get('cctv'):
            g_=o.mean(2,keepdims=True)*1.25+10;o=np.concatenate([g_*.72,g_*1.02,g_*.84],2);o[::6]*=.72;yb=int(t*420)%H;o[yb:yb+50]*=1.25
            o=np.ascontiguousarray(np.clip(o,0,255).astype(np.uint8))
            cv2.putText(o,str(b['cctv']),(60,190),cv2.FONT_HERSHEY_DUPLEX,1.7,(225,240,230),3,cv2.LINE_AA)
            if t%1<.6: cv2.circle(o,(985,172),18,(235,60,50),-1,cv2.LINE_AA)
            o=o.astype(np.float32)
        if 'blackout' in b and t>=when(b['blackout'],b): o*=0
        if m:
            i=(1+int(t*3.2)%3 if (.38<u<.62 or u>.78) else 0) if typing else (1 if t>when(b.get('pop',.12),b) else 0)
            if not('blackout' in b and t>=when(b['blackout'],b)): c,a=bub[i];o[90:990]=o[90:990]*(1-a)+c*a
        return o
    return f
# ---- sound ----
def env(n,a,r): t=np.arange(n)/SR;return np.minimum(1,t/a)*np.exp(-t/r)
def sfx(k):
    rng=np.random.default_rng(3)
    if k=='buzz':
        n=int(.75*SR);t=np.arange(n)/SR;g=((t<.3)|((t>.42)&(t<.72)))
        return .16*np.sign(np.sin(2*np.pi*155*t))*g*(.6+.4*np.sin(2*np.pi*31*t))
    if k=='knock1':
        n=int(.5*SR);t=np.arange(n)/SR
        return .95*np.sin(2*np.pi*(82+70*np.exp(-t*40))*t)*env(n,.002,.075)+.25*rng.normal(size=n)*env(n,.001,.012)
    if k=='creak':
        n=int(1.5*SR);t=np.arange(n)/SR
        rate=26+38*np.sin(np.pi*t/1.5)**2;ph=np.cumsum(rate)/SR;p=(1-(ph%1))**9
        s=p*(np.sin(2*np.pi*610*t)+.7*np.sin(2*np.pi*1130*t)+.4*np.sin(2*np.pi*1790*t))
        return .34*s*np.sin(np.pi*t/1.5)
    if k=='step':
        n=int(.16*SR);t=np.arange(n)/SR;return .5*np.sin(2*np.pi*95*t)*env(n,.003,.03)+.12*rng.normal(size=n)*env(n,.002,.012)
    if k=='steps': 
        o=np.zeros(int(2.4*SR));a=sfx('step')
        for i in range(5): j=int(i*.46*SR);o[j:j+len(a)]+=a*(.7+.08*i)
        return o
    if k=='heart':
        o=np.zeros(int(2.6*SR));n=int(.22*SR);t=np.arange(n)/SR;a=.7*np.sin(2*np.pi*52*t)*env(n,.008,.06)
        for i in(0,.24,.9,1.14,1.8,2.04): j=int(i*SR);o[j:j+n]+=a[:len(o)-j]
        return o
    if k=='sting':
        n=int(1.6*SR);t=np.arange(n)/SR;return .16*sum(np.sin(2*np.pi*f*t*(1+.012*t)) for f in(311,330,466,493,698))*env(n,.012,.5)
    if k=='bang':
        n=int(.9*SR);t=np.arange(n)/SR;return .95*np.sin(2*np.pi*(48+90*np.exp(-t*30))*t)*env(n,.002,.2)+.4*np.convolve(rng.normal(size=n),np.ones(8)/8,'same')*env(n,.001,.07)
    if k=='wind':
        n=int(4*SR);t=np.arange(n)/SR;return 1.5*np.convolve(rng.normal(size=n),np.ones(60)/60,'same')*np.sin(np.pi*t/4)**2*(.7+.3*np.sin(2*np.pi*.6*t))
    if k=='static':
        n=int(.8*SR);return .12*rng.normal(size=n)*(rng.random(n//600+1).repeat(600)[:n]>.4)
    if k=='breath':
        n=int(3.2*SR);t=np.arange(n)/SR;nz=rng.normal(size=n);nz=np.convolve(nz,np.ones(6)/6,'same')-np.convolve(nz,np.ones(40)/40,'same')
        return .5*nz*(np.clip(np.sin(2*np.pi*t/1.6),0,1)**1.5+.6*np.clip(-np.sin(2*np.pi*t/1.6),0,1)**2)*np.minimum(1,(3.2-t)/.3)
    if k=='scratch':
        n=int(1.8*SR);t=np.arange(n)/SR;nz=np.diff(rng.normal(size=n+1));g=np.clip(np.sin(2*np.pi*1.7*t),0,1)**.6*(.5+.5*np.sign(np.sin(2*np.pi*47*t+3*np.sin(9*t))))
        return .13*np.convolve(nz,np.ones(3)/3,'same')*g
    if k=='riser':
        n=int(2.6*SR);t=np.arange(n)/SR;u=t/2.6;ph=2*np.pi*np.cumsum(90+260*u**2)/SR
        return .2*u**2*(np.sin(ph)+.7*np.sin(ph*1.06)+.5*np.sin(ph*2.03))*np.minimum(1,(2.6-t)/.03)
    if k=='tick':
        o=np.zeros(8*SR);n=int(.03*SR);t=np.arange(n)/SR
        for i in range(16): j=int(i*.5*SR);o[j:j+n]+=.16*np.sin(2*np.pi*(2300 if i%2 else 1900)*t)*np.exp(-t/.004)
        return o
    if k=='rumble':
        n=int(4*SR);t=np.arange(n)/SR;return (.5*np.sin(2*np.pi*36*t+2*np.sin(2*np.pi*.7*t))+.3*np.sin(2*np.pi*54*t)+2.2*np.convolve(rng.normal(size=n),np.ones(400)/400,'same'))*np.minimum(1,t/.8)*np.minimum(1,(4-t)/1.2)
    if k=='heartd':
        a=np.tanh(4.5*sfx('heart'));return .5*a+.18*np.roll(a,int(.09*SR))
    if k=='scrape':  # something heavy dragged over the floor
        n=int(3.4*SR);t=np.arange(n)/SR;nz=rng.normal(size=n);lo=np.convolve(nz,np.ones(28)/28,'same');g=(.35+.65*np.clip(np.sin(2*np.pi*.62*t+.4),0,1))*(.6+.4*np.sign(np.sin(2*np.pi*(23+6*np.sin(2*t))*t)))
        return (2.0*lo+.35*np.sin(2*np.pi*(74+9*np.sin(5*t))*t)+.10*np.diff(np.r_[0,nz]))*g*np.minimum(1,t/.25)*np.minimum(1,(3.4-t)/.4)*.55
    if k=='hrise':  # heartbeat that speeds up over nine seconds
        o=np.zeros(int(9.6*SR));n=int(.22*SR);t=np.arange(n)/SR;a=np.tanh(2.2*np.sin(2*np.pi*56*t)*env(n,.006,.07));x=0
        while x<9:
            for d_ in(0,.2*(1-x/16)): j=int((x+d_)*SR);o[j:j+n]+=a*(.35+.07*x)
            x+=1.0-.062*x
        return o
    if k=='hum':  # a light bulb about to fail
        n=int(1.6*SR);t=np.arange(n)/SR;return .09*np.sign(np.sin(2*np.pi*120*t))*(rng.random(n//900+1).repeat(900)[:n]>.45)
    if k=='whoosh':
        n=int(.95*SR);t=np.arange(n)/SR;nz=rng.normal(size=n);a=np.convolve(nz,np.ones(10)/10,'same')-np.convolve(nz,np.ones(70)/70,'same');return 1.5*a*np.sin(np.pi*t/.95)**2.5
    if k=='alarm':  # a far-off emergency siren
        n=int(7.6*SR);t=np.arange(n)/SR;f_=430+150*np.sin(2*np.pi*.42*t);ph=2*np.pi*np.cumsum(f_)/SR;a=np.convolve(np.sign(np.sin(ph)),np.ones(14)/14,'same');e=a.copy()
        for d_,g_ in((.21,.5),(.43,.3)): j=int(d_*SR);e[j:]+=g_*a[:-j]
        return .05*e*np.minimum(1,t/.6)*np.minimum(1,(7.6-t)/1.5)
    if k=='slam':
        n=int(1.3*SR);t=np.arange(n)/SR;a=.9*np.sin(2*np.pi*(62+70*np.exp(-t*35))*t)*env(n,.001,.16)+.5*np.convolve(rng.normal(size=n),np.ones(5)/5,'same')*env(n,.001,.05);a+=.22*np.sin(2*np.pi*233*t)*env(n,.002,.3);e=a.copy()
        for d_,g_ in((.13,.35),(.29,.2)): j=int(d_*SR);e[j:]+=g_*a[:-j]
        return e
    if k=='opener':  # channel signature: a light struggles on, then two low notes
        n=int(1.5*SR);t=np.arange(n)/SR;o=np.zeros(n);c_=int(.05*SR);tt=np.arange(c_)/SR
        for x in(0,.17,.36): j=int(x*SR);o[j:j+c_]+=.6*np.sin(2*np.pi*1700*tt)*np.exp(-tt/.003)+.3*rng.normal(size=c_)*np.exp(-tt/.005)
        o+=.07*np.sign(np.sin(2*np.pi*120*t))*np.exp(-t/.5)*(t>.17)
        for x,f_ in((.36,98),(.64,69.3)):
            j=int(x*SR);u=t[:n-j];o[j:]+=.34*(np.sin(2*np.pi*f_*u)+.4*np.sin(2*np.pi*f_*2.01*u)+.2*np.sin(2*np.pi*f_*3.02*u))*np.exp(-u/.30)*np.minimum(1,u/.004)
        return o*np.minimum(1,(1.5-t)/.1)
    if k=='click':
        n=int(.06*SR);t=np.arange(n)/SR;return .8*np.sin(2*np.pi*1500*t)*np.exp(-t/.004)+.5*rng.normal(size=n)*np.exp(-t/.006)
    raise SystemExit('unknown sfx '+k)
def whisper(a):
    """turn a spoken line into a whisper: keep the shape of the mouth, replace the voice with breath, add an echo"""
    N,hp=768,192;w=np.hanning(N);a=np.r_[np.zeros(N),a,np.zeros(N)];rng=np.random.default_rng(9);nz=rng.normal(size=len(a));o=np.zeros(len(a));f=np.fft.rfftfreq(N,1/SR)
    tilt=np.clip(f/900,.12,1)*np.where(f>7500,.5,1);ker=np.hanning(15);ker/=ker.sum()
    for i in range(0,len(a)-N,hp):
        M=np.convolve(np.abs(np.fft.rfft(a[i:i+N]*w)),ker,'same');Z=np.fft.rfft(nz[i:i+N]*w);o[i:i+N]+=np.fft.irfft(M*tilt*Z/(np.convolve(np.abs(Z),ker,'same')+1e-6))*w
    o=o[N:];o=np.r_[o,np.zeros(int(1.1*SR))];e=o.copy()
    for d,g in((.17,.34),(.34,.2),(.55,.11)): j=int(d*SR);e[j:]+=g*o[:-j]
    return e/np.abs(e).max()*.8
def drone(n):
    t=np.arange(n)/SR;rng=np.random.default_rng(1)
    s=sum(a*np.sin(2*np.pi*f*t+1.5*np.sin(2*np.pi*r*t)) for f,a,r in((55,.5,.05),(58.3,.35,.07),(110.7,.16,.03),(164,.07,.11)))
    nz=np.convolve(rng.normal(size=n),np.ones(160)/160,'same')*1.8
    return (s*.1+nz*.05)*np.linspace(.55,1.35,n)
def main():
    st=json.load(open(sys.argv[1]));out=sys.argv[2];stills='--stills' in sys.argv
    from kokoro_onnx import Kokoro
    k=Kokoro(HERE+'/models/kokoro-v1.0.onnx',HERE+'/models/voices-v1.0.bin')
    t0=0;V=[];caps=[];fx=[];beats=st['beats']
    for b in beats: b['ending']=st.get('ending','monster')
    OPEN=st.get('opener',True);off=lambda T:OPEN and (.06<=T<.17 or .235<=T<.36)
    if OPEN: fx.append((0,'opener',1.1))
    for b in beats:
        if b['say']:
            a,_=k.create(b['say'],voice=b.get('voice',st['voice']),speed=b.get('speed',st['speed']),lang='en-us')
            nz=np.where(np.abs(a)>.01)[0];a=a[max(0,nz[0]-600):nz[-1]+1800]
        else: a=np.zeros(240)
        lead=b.get('lead',.35 if b.get('sfx') and b['sfx'][0][1]==0 else .08)
        L=len(a)/SR
        if b.get('whisper'): a=whisper(a)
        if 'ends' in b: b['gap']=max(.15,b['ends']-t0-lead-L)
        b['_t0']=t0;b['_end']=lead+L;b['_dur']=lead+L+b['gap'];b['_knocks']=[];b['_hits']=[]
        V.append((t0+lead,a))
        for name,at,*gn in b.get('sfx',[]):
            if name=='knock':
                b['_knocks']=[b['_end']+.15+i*.75 for i in range(3)]
                fx+=[(t0+q,'knock1') for q in b['_knocks']]
            else:
                q=b['_end']+.2 if not isinstance(at,str) and at<0 else when(at,b)
                fx.append((t0+q,name,*gn))
                if name=='bang': b['_hits'].append(q)
        if 'set' in b and lunge(b): fx.append((t0+lunge(b)[0]+.1,'bang'));fx.append((t0+lunge(b)[0]-.1,'scratch'))
        words=b.get('caption',b['say']).split();ch=[];cur=[]
        for w in words:
            cur.append(w)
            if len(cur)>=3 or re.search(r'[.,?!]$',w): ch.append(cur);cur=[]
        if cur: ch.append(cur)
        wt=[sum(len(w)+1 for w in c)+(7 if re.search(r'[.?!]$',c[-1]) else 3 if c[-1][-1]==',' else 0) for c in ch]
        if wt: wt[-1]-=5
        s=t0+lead
        if not words: ch=[]
        for c,x in zip(ch,wt):
            e=s+L*x/sum(wt);caps.append((s,e,('\x01' if b.get('whisper') else '')+' '.join(c)));s=e
        t0+=b['_dur']
    n=int(t0*SR)+SR//10;mix=drone(n)
    def add(at,a,g=1):
        i=int(at*SR);a=a[:max(0,n-i)];mix[i:i+len(a)]+=a*g
    for b in beats:
        if 'hush' in b:  # the room goes dead quiet
            i,j=[int((b['_t0']+when(v,b))*SR) for v in b['hush']];mix[i:j]*=.04
    for at,nm,*gn in fx:add(at,sfx(nm),gn[0] if gn else 1)
    st.setdefault('duck',.42)
    if st.get('duck'):  # background drops while someone speaks
        g=np.ones(n)
        for (at,v_),b in zip(V,beats):
            if b['say']: g[max(0,int((at-.12)*SR)):int(at*SR)+len(v_)]=st['duck']
        w_=int(.16*SR);g=np.convolve(np.pad(g,w_,mode='edge'),np.ones(w_)/w_,'same')[w_:-w_];mix*=g[:n]
    for at,a in V:add(at,a,.95)
    if '--levels' in sys.argv:
        def hp_(x): F_=np.fft.rfft(x);F_[np.fft.rfftfreq(len(x),1/SR)<250]=0;return np.fft.irfft(F_,len(x))  # what a phone speaker plays
        for (at,v_),b in zip(V,beats):
            if b['say']: i=int(at*SR);j=i+len(v_);r_=lambda x:20*np.log10(1e-6+np.sqrt((hp_(x)**2).mean()));print('voice %+.0f dB over the rest: %s'%(r_(v_*.95)-r_(mix[i:j]-v_[:max(0,n-i)]*.95),b['say'][:40]))
    q=int((t0-.35)*SR);mix[q:]*=0
    import soundfile as sf;sf.write(TMP+'.wav',mix/max(1,np.abs(mix).max()/.95),SR)
    print('length %.1fs'%t0);assert t0<59.5,'too long for a Short under 60s'
    if '--audio' in sys.argv or '--finish' in sys.argv:
        vf=['-c:v','copy']
        if '--finish' in sys.argv:  # add the opening flicker and an early cut to black to a finished picture
            lb=beats[-1];e_='between(t,0.06,0.165)+between(t,0.235,0.355)'
            if 'blackout' in lb: e_+='+gte(t,%.3f)'%(lb['_t0']+when(lb['blackout'],lb))
            vf=['-vf',"drawbox=x=0:y=0:w=iw:h=ih:color=black:t=fill:enable='%s'"%e_,'-c:v','libx264','-crf','20','-preset','veryfast','-pix_fmt','yuv420p']
         # new sound on a finished video, picture untouched
        subprocess.run(['ffmpeg','-y','-v','error','-i',out,'-i',TMP+'.wav','-map','0:v','-map','1:a',*vf,'-af','loudnorm=I=-15:TP=-1.5','-c:a','aac','-b:a','160k','-ar','48000','-movflags','+faststart','-shortest',TMP+'.mp4'],check=True);__import__('shutil').move(TMP+'.mp4',out);return
    cc={}
    def cap(txt):
        if txt not in cc:
            im=Image.new('RGBA',(W,300));d=ImageDraw.Draw(im);ls=wrap(d,txt.strip('\x01').upper(),CAPF,900)
            for i,l in enumerate(ls): d.text((540,(150 if len(ls)==1 else 95+i*105)),l,font=CAPF,fill=(255,92,80) if txt[0]=='\x01' else 'white',anchor='mm',stroke_width=9,stroke_fill='black')
            a=np.asarray(im).astype(np.float32);cc[txt]=(a[...,:3],a[...,3:]/255)
        return cc[txt]
    rng=np.random.default_rng(0);G=[cv2.resize(rng.normal(0,4,(H//2,W//2)).astype(np.float32),(W,H))[...,None] for _ in range(6)]
    def frame(b,fn,t,i):
        im=fn(t,b['_dur']);T=b['_t0']+t
        im=im+G[i%6]
        if off(T): im=im*.04
        for s,e,x in caps:
            if s<=T<e:
                c,a=cap(x);y=b.get('capy',1120 if b.get('scene','').startswith('door') else 1370);im[y:y+300]=im[y:y+300]*(1-a)+c*a
        return np.clip(im,0,255).astype(np.uint8)
    if stills:
        for j,b in enumerate(beats):
            t=when(b['still'],b) if 'still' in b else b['_end']*.93
            Image.fromarray(frame(b,scene(b),t,0)).save((out[:-4] if out.endswith('.png') else 'still')+f'{j}.png')
        return
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',TMP+'.wav','-af','loudnorm=I=-15:TP=-1.5','-c:v','libx264','-vf','hqdn3d=3:2:4:3','-crf','25','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-ar','48000','-movflags','+faststart','-shortest',TMP+'.mp4'],stdin=subprocess.PIPE)
    i=0
    for b in beats:
        fn=scene(b)
        while i/FPS<b['_t0']+b['_dur']:
            p.stdin.write(frame(b,fn,i/FPS-b['_t0'],i).tobytes());i+=1
    p.stdin.close();assert p.wait()==0;__import__('shutil').move(TMP+'.mp4',out)
main()
