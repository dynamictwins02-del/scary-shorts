"""Scenes for "The Thing in My Closet": a bedroom with a moving closet door, a front-camera view, and a title card."""
import math,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFilter,ImageFont
import actors as AC
W,H=1080,1920
E=AC.ease
def K(t,a,b): return E((t-a)/max(.01,b-a))
CX0,CX1,CY0,CY1=740,1030,400,1240   # closet opening
_bg={}
def room():
    if 'r' in _bg: return _bg['r']
    im,d=AC.room((46,48,66),(32,28,34))
    d.rectangle((CX0-24,CY0-26,CX1+24,1240),fill=(70,60,62));d.rectangle((CX0,CY0,CX1,CY1),fill=(3,3,5))
    d.rectangle((400,420,600,660),fill=(54,46,56));d.rectangle((414,434,586,646),fill=(70,84,96));d.polygon([(414,646),(480,540),(530,600),(560,570),(586,646)],fill=(44,54,62))
    d.rectangle((50,770,350,790),fill=(84,64,56));d.rectangle((70,790,84,820),fill=(64,48,44));d.rectangle((316,790,330,820),fill=(64,48,44))
    d.rectangle((40,1130,640,1215),fill=(62,50,48));d.rectangle((40,940,72,1290),fill=(74,58,52));d.rectangle((612,1090,640,1290),fill=(74,58,52))
    d.rounded_rectangle((66,1080,634,1150),26,fill=(98,104,134));d.rounded_rectangle((80,1040,220,1096),24,fill=(150,158,184))
    d.rectangle((268,736,292,770),fill=(66,60,60));d.polygon([(238,738),(322,738),(304,660),(256,660)],fill=(120,104,84))
    _bg['r']=AC.A(AC.blur(im,1.1));return _bg['r']
def inside(a):
    """the empty closet, seen by flashlight"""
    im=Image.new('RGB',(W,H),(66,60,58));d=ImageDraw.Draw(im)
    for x in range(CX0,CX1,46): d.line((x,CY0,x,CY1),fill=(52,46,46),width=4)
    d.rectangle((CX0,500,CX1,512),fill=(150,150,156))
    for x,c,h in((778,(92,60,58),330),(846,(60,78,92),390),(990,(96,90,66),300)):
        d.line((x,506,x,540),fill=(180,180,184),width=4);d.polygon([(x-10,538),(x+10,538),(x+40,580),(x+34,560+h),(x-34,560+h),(x-40,580)],fill=c)
    d.rectangle((CX0+10,1190,CX0+120,1236),fill=(108,84,58));d.rectangle((CX1-120,1204,CX1-60,1236),fill=(70,70,78))
    return AC.A(AC.blur(im,1.2))
CLK=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',42)
def clock():
    im=Image.new('RGB',(W,H));d=ImageDraw.Draw(im);d.text((146,734),'3:17 AM',font=CLK,fill=(255,60,48),anchor='mm');t=AC.A(im)
    return t+AC.A(AC.blur(im,14))*1.3
def croom(b):
    o=b['room'];ins=inside(0);ck=clock();R=room()
    lampg=AC.glow(280,720,520,560);moon=AC.glow(560,820,640,760)
    yy,xx=AC._y,AC._x;END=b['_end']
    w=lambda v:END+float(v[3:] or 0) if isinstance(v,str) else float(v)
    def val(ks,t):
        if not isinstance(ks,list): return float(ks)
        v=ks[0][1]
        for (q0,a),(q1,c) in zip(ks,ks[1:]): v=a+(c-a)*K(t,w(q0),w(q1)) if t>=w(q0) else v
        return v
    def f(t,dur):
        lamp=val(o.get('lamp',0),t);door=val(o.get('door',.18),t);beam=val(o.get('beam',0),t);eyes=val(o.get('eyes',0),t);dark=val(o.get('dark',0),t)
        flick=1-.06*abs(math.sin(t*31)*math.sin(t*7.3))
        amb=.34+.30*moon
        img=R*(amb*np.float32([.86,.95,1.12])+lamp*flick*(.25+1.05*lampg)*np.float32([1.12,.98,.78]))
        if lamp>.02: cv2.fillPoly(img,[np.array([(238,738),(322,738),(304,660),(256,660)])],tuple(float(c) for c in np.float32([255,226,160])*lamp+np.float32([40,36,34])*(1-lamp)),cv2.LINE_AA)
        # closet inside: darkness, then whatever the light finds
        reg=(slice(CY0,CY1),slice(CX0,CX1));img[reg]=np.float32([2,2,4])
        if beam>0: img[reg]=ins[reg]*beam*(.35+.9*np.exp(-(((xx[reg]-885)/170)**2+((yy[reg]-800)/300)**2)))[...,None]
        if eyes>0:
            tr=math.sin(t*13)*1.5
            for s,r in((-1,15),(1,12)):
                bl=.08 if 2.05<t%3.1<2.15 else 1
                cv2.ellipse(img,(int((CX0+CX1-(CX1-CX0)*(1-.86*door))/2+s*30+tr),int(700+s*3)),(r,max(1,int(r*bl))),0,0,360,tuple(float(x)*eyes for x in(250,250,238)),-1,cv2.LINE_AA)
        # the door: hinged on the right, it folds away as it opens
        wd=(CX1-CX0)*(1-.86*door);x0=CX1-wd;sk=26*door
        if door>.0:
            q=np.array([(x0,CY0-sk*.2),(CX1,CY0),(CX1,CY1),(x0,CY1+sk)],np.float32)
            base=np.float32([104,92,90])*(.34+.5*lamp+.25*beam)
            cv2.fillPoly(img,[q.astype(np.int32)],tuple(float(c) for c in base),cv2.LINE_AA)
            for k in range(20):
                y=CY0+40+k*40;cv2.line(img,(int(x0+wd*.14),y),(int(x0+wd*.86),y),tuple(float(c)*.68 for c in base),7,cv2.LINE_AA)
            cv2.line(img,(int(x0),int(CY0-sk*.2)),(int(x0),int(CY1+sk)),tuple(float(c)*1.5 for c in base),4,cv2.LINE_AA)
            cv2.circle(img,(int(x0+wd*.08)+6,830),9,(190,160,100),-1,cv2.LINE_AA)
        img=np.ascontiguousarray(np.clip(img,0,255).astype(np.uint8))
        hp=None
        for c in b.get('cast',[]):
            L=[(0.,c['do'])]+[(w(q),a) for q,a in c.get('then',[])];i=max(j for j,(q,_) in enumerate(L) if q<=t);q,a=L[i]
            p=POSE[a](t-q) if a in POSE else AC.ACTS[a](t-q)
            if i and t-q<.45:
                a2=L[i-1];p0=(POSE.get(a2[1]) or AC.ACTS[a2[1]])(t-a2[0]);p=AC.mix(p0,p,E((t-q)/.45))
            k=min(1,max(0,(t-w(c.get('from',0)))/max(.01,w(c.get('until',dur))-w(c.get('from',0)))));x=c['x']+(c.get('to_x',c['x'])-c['x'])*E(k)
            fc=c.get('face',1)
            if 'turn' in c and w(c['turn'][0])<=t<w(c['turn'][1]): fc=-fc
            lit=min(.97,.52+.42*lamp+.2*beam);hp=AC.draw(img,c['who'],p,x,AC.FLOOR+c.get('y',0),c.get('size',.7),fc,lit)
        o_=img.astype(np.float32)+ck*(1-.9*dark*0)
        if beam>0:
            h=hp if hp is not None else np.array([700,800]);hx,hy=h
            d=(xx-hx)/max(1,1060-hx);half=14+d*330;cone=np.clip(1-np.abs(yy-(hy+(800-hy)*d))/np.maximum(half,1),0,1)*(d>0)
            o_+=(cone*beam*(.9-.45*np.clip(d,0,1)))[...,None]*np.float32([64,66,60])
        if hp is not None and o.get('pglow',1): o_+=AC.glow(hp[0],hp[1],150,150)*np.float32([30,42,56])
        if dark>0:
            o_*=1-dark
            e2=val(o.get('eyes2',0),t)
            if e2>0:
                o_=np.ascontiguousarray(o_)
                for s,r in((-1,25),(1,20)):
                    cv2.circle(o_,(int(440+s*46+math.sin(t*19)*2),int(560+s*5)),int(r*e2),(250,250,240),-1,cv2.LINE_AA);cv2.circle(o_,(int(444+s*46),int(564+s*5)),5,(6,4,6),-1,cv2.LINE_AA)
            o_+=ck*.0
        z=1+o.get('zoom',.05)*E(t/dur);tx,ty=o.get('to',(540,960))
        M=np.float32([[z,0,(1-z)*tx],[0,z,(1-z)*ty]]);o_=cv2.warpAffine(o_.astype(np.float32),M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        return o_*(1-.5*np.clip(np.hypot((xx-540)/900,(yy-900)/1250)-.35,0,1)[...,None])
    return f
P=AC.P;S=AC.S
def lie(t): return P(lean=-88,lL=(90,90),lR=(90,88),aL=(88,95),aR=(82,92),eyes='wide',look=.9*min(1,t),dx=.0015*S(t,7))
def sitfear(t): return P(lean=-8+.8*S(t,8),lL=(90,90),lR=(90,88),aL=(36,112),aR=(28,104),eyes='wide',look=.9,mouth='flat',dx=.0025*S(t,10))
def rise(t): k=E((t-.1)/1.3);p=sitfear(t);l=lie(t);return AC.mix(dict(l,eyes='wide'),p,k)
def sitsay(t): p=sitfear(t);p['mouth']='open' if t<.75 else 'flat';return p
def aim(t): return P(lean=4+.5*S(t,5),aL=(78,86+1.5*S(t,4)),aR=(-10,8),lL=(10,4),lR=(-12,-16),eyes='wide',look=.9,phone=1)
def lookdown(t): return P(lean=4+.4*S(t,7),aL=(32,126),aR=(-6,4),head=18,look=.6,eyes='wide',mouth='open' if t>1.2 else 'flat',phone=1,dx=.002*S(t,9))
def turned(t): return P(lean=-2,aL=(30,118),aR=(-8,2),look=.9,eyes='wide',mouth='flat',phone=1,dx=.002*S(t,9))
POSE=dict(rise=rise,lie=lie,sitfear=sitfear,sitsay=sitsay,aim=aim,lookdown=lookdown,turned=turned)
# ---- the phone, close up ----
SX0,SY0,SX1,SY1=196,190,884,1250
def selfie(b):
    o=b['selfie'];END=b['_end'];w=lambda v:END+float(v[3:] or 0) if isinstance(v,str) else float(v)
    bgim,d=AC.room((70,66,80),(36,32,38));d.rectangle((560,300,980,1900),fill=(14,13,18));d.rectangle((540,280,562,1900),fill=(96,84,84));d.rectangle((60,420,330,760),fill=(86,72,84))
    bgim=AC.A(AC.blur(bgim,16))*(.35+.75*AC.glow(420,900,620,800))
    fr=Image.new('RGB',(W,H),(7,8,12));d=ImageDraw.Draw(fr);d.rounded_rectangle((SX0-26,SY0-62,SX1+26,SY1+62),72,fill=(16,17,22),outline=(70,74,88),width=5)
    fr=AC.A(fr)+AC.glow(540,720,640,820)*np.float32([10,14,20]);mask=Image.new('L',(W,H));ImageDraw.Draw(mask).rounded_rectangle((SX0,SY0,SX1,SY1),40,fill=255);mask=(np.asarray(mask).astype(np.float32)/255)[...,None]
    rng=np.random.default_rng(5);N=[cv2.resize(rng.normal(0,13,(H//3,W//3)).astype(np.float32),(W,H))[...,None] for _ in range(5)]
    def f(t,dur):
        im=np.ascontiguousarray(np.clip(bgim,0,255).astype(np.uint8));j=.003*S(t,9)
        hero=lambda look,mouth:AC.draw(im,'hero',P(lean=1,aL=(14,30),aR=(-12,-4),eyes='wide',look=look,mouth=mouth,dx=j),600,2290,1.75,1,.95)
        if o['who']=='behind':
            a=K(t,w(o['at']),w(o['at'])+.5);tw=(18 if (t*1.1)%1.9<.07 else 0)
            if a>0:
                l=im.copy();AC.draw(l,'it',dict(P(lean=1.5,aL=(8,4),aR=(-8,-10),head=14*E((t-w(o['at']))/3)+tw),mouth='flat'),385,1830,1.72,1,.9);im=cv2.addWeighted(l,a,im,1-a,0);im=np.ascontiguousarray(im)
            hero(.2 if t<w(o['at'])+.6 else -.2,'flat' if t<w(o['at'])+1 else 'open')
        else:
            k=K(t,.0,1.9);op=t>w(o['speak'])
            hero(-.9*K(t,1.2,1.8),'open')
            tw=(14 if (t*1.3)%1.7<.07 else 0)
            AC.draw(im,'it',dict(P(lean=10+9*k,aL=(46,20),aR=(30,8),head=22+12*k+tw),mouth='grin' if op else 'flat'),60+75*k,2440-30*k,2.05,1,.97)
        im=im.astype(np.float32)
        g=im.mean(2,keepdims=True);im=(im*.62+g*.38)*np.float32([.86,1.03,.95])+N[int(t*20)%5]
        gl=1 if ('glitch' in o and w(o['glitch'])<t<w(o['glitch'])+.35) else 0
        if gl or (t%2.3)<.07:
            for y in range(SY0,SY1,90): s_=int(40*math.sin(y*.7+int(t*24)*2.1));im[y:y+46]=np.roll(im[y:y+46],s_,1)
        # camera buttons
        im=np.ascontiguousarray(im);cv2.circle(im,(540,1170),46,(240,240,240),5,cv2.LINE_AA);cv2.circle(im,(540,1170),36,(240,240,240),-1,cv2.LINE_AA);cv2.circle(im,(770,1170),27,(210,210,210),3,cv2.LINE_AA);cv2.ellipse(im,(770,1170),(13,13),0,30,300,(230,230,230),4,cv2.LINE_AA)
        foc=K(t,0,.5) if o['who']=='behind' else 1
        if foc<1: im=cv2.GaussianBlur(im,(0,0),.1+16*(1-foc))
        r=fr*(1-mask)+im*mask
        z=1.14+o.get('zoom',.10)*E(t/dur);dx=math.sin(t*2.1)*7+math.sin(t*17)*1.5;dy=math.sin(t*1.6)*6
        M=np.float32([[z,0,(1-z)*o.get('cx',470)+dx],[0,z,(1-z)*620+dy]]);r=cv2.warpAffine(r,M,(W,H),borderMode=cv2.BORDER_REPLICATE)
        return r*(1-K(t,w(o['off']),w(o['off'])+.06)) if 'off' in o else r
    return f
def card(b):
    f1=ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf',118);im=Image.new('RGB',(W,H));d=ImageDraw.Draw(im)
    for i,(l,c) in enumerate((('CHECK',(236,232,222)),('YOUR CLOSET',(236,232,222)),('TONIGHT.',(224,40,34)))): d.text((540,760+i*150),l,font=f1,fill=c,anchor='mm')
    a=AC.A(im);g=AC.A(AC.blur(im,26))*.5
    def f(t,dur):
        k=K(t,.15,.6)*(0 if .9<t<.96 or 1.02<t<1.05 else 1)
        return cv2.warpAffine((a+g)*k,np.float32([[1+.02*t,0,-.02*t*540],[0,1+.02*t,-.02*t*910]]),(W,H))
    return f
SC=dict(croom=croom,selfie=selfie,card=card)
