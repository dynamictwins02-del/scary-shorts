"""Scenes for "The Exit That Takes You Back": a hallway whose far door opens onto itself, driven by film time T."""
import math,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
import actors as AC
W,H=1080,1920
E,P,S=AC.ease,AC.P,AC.S
K=lambda t,a,b:E((t-a)/max(.01,b-a))
xx,yy=AC._x,AC._y
BF=lambda s:ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',s)
VP=(540,870)
def pr(sx,y,s): return (VP[0]+sx*140*s,VP[1]+y*s)   # sx -1..1, y -230 ceiling..220 floor, s 1 far..6.5 near
DR=(450,770,630,1090)                                # the far door, exactly one sixth of the frame
_c={}
WALL={0:((104,104,92),(92,70,62),(62,54,54)),1:((70,98,112),(62,74,92),(46,54,64)),2:((108,98,82),(92,70,62),(66,56,50)),3:((112,92,88),(104,46,44),(64,48,48)),4:((98,104,98),(84,72,66),(74,72,70)),5:((96,92,110),(78,62,88),(56,50,66))}
def hall_art(v):
    if v in _c: return _c[v]
    wc,dc,fc=WALL[v];im=Image.new('RGB',(W,H),(0,0,0));d=ImageDraw.Draw(im);N=6.6;rng=np.random.default_rng(40+v%2)
    q=lambda *a:[pr(*z) for z in a];sh=lambda c,k:tuple(int(max(0,min(255,x*k))) for x in c)
    d.polygon(q((-1,-230,1),(1,-230,1),(1,-230,N),(-1,-230,N)),fill=sh(wc,.62));d.polygon(q((-1,220,1),(1,220,1),(1,220,N),(-1,220,N)),fill=fc)
    for s in(-1,1):
        d.polygon(q((s,-230,1),(s,220,1),(s,220,N),(s,-230,N)),fill=sh(wc,1 if s<0 else .9));d.polygon(q((s,70,1),(s,220,1),(s,220,N),(s,70,N)),fill=sh(wc,.66 if s<0 else .6))
        d.line(q((s,70,1),(s,70,N)),fill=sh(wc,.45),width=5)
    z=1.
    while z<N:  # floor and ceiling joints
        d.line(q((-1,220,z),(1,220,z)),fill=sh(fc,.72),width=max(2,int(z*1.2)));d.line(q((-1,-230,z),(1,-230,z)),fill=sh(wc,.48),width=max(2,int(z)));z*=1.22
    for x in(-.5,0,.5): d.line(q((x,220,1),(x,220,N)),fill=sh(fc,.78),width=3)
    for s in(-1,1):
        for a,b in((1.14,1.42),(1.78,2.3),(2.95,3.9),(5.0,6.6)):
            d.polygon(q((s,-96,a),(s,220,a),(s,220,b),(s,-96,b)),fill=sh(dc,.5));g=(b-a)*.07
            d.polygon(q((s,-88,a+g),(s,220,a+g),(s,220,b-g),(s,-88,b-g)),fill=(6,6,8) if v==3 else dc)
            if v!=3: d.polygon(q((s,-60,a+3*g),(s,40,a+3*g),(s,40,b-3*g),(s,-60,b-3*g)),fill=sh(dc,.78));m=pr(s,70,a+2*g if s<0 else a+2*g);d.ellipse((m[0]-3*a,m[1]-3*a,m[0]+3*a,m[1]+3*a),fill=(190,160,96))
    for _ in range(26):  # stains and peeling paint
        s=rng.choice([-1,1]);z=1+5*rng.random()**1.6;y=rng.uniform(-225,40);h=rng.uniform(20,90);d.polygon(q((s,y,z),(s,y+h,z*1.01),(s,y+h*.3,z*1.06),(s,y,z*1.08)),fill=sh(wc,rng.uniform(.55,.8)))
    for _ in range(18): z=1.2+5*rng.random();x=rng.uniform(-.95,.95);m=pr(x,218,z);r=z*rng.uniform(1.5,5);d.polygon([(m[0]-r,m[1]),(m[0]+r*.3,m[1]-r*.8),(m[0]+r,m[1]+r*.3)],fill=sh(fc,.55))
    d.rectangle((400,640,680,1090),fill=sh(wc,.86));d.rectangle((400,940,680,1090),fill=sh(wc,.56))
    d.rectangle((DR[0]-12,DR[1]-12,DR[2]+12,DR[3]),fill=(58,60,62))
    for a,b in((1.3,1.5),(2.9,3.6)): d.polygon(q((-.28,-229,a),(.28,-229,a),(.28,-229,b),(-.28,-229,b)),fill=(150,152,144) if b<2 else (70,72,70))
    # the broken light, hanging by one wire
    a=pr(-.30,-150,2.1);b=pr(.34,-196,2.25);d.line([pr(-.1,-230,2.1),(a[0]+40,a[1])],fill=(20,20,20),width=3);d.line([pr(.3,-230,2.2),b],fill=(20,20,20),width=3)
    d.polygon([a,b,(b[0]+8,b[1]+26),(a[0]+8,a[1]+28)],fill=(206,208,196))
    if v==5:
        for s in(-1,1):
            for z,z2 in((1.5,1.72),(2.42,2.85)):  # portraits of him
                d.polygon(q((s,-120,z),(s,0,z),(s,0,z2),(s,-120,z2)),fill=(44,34,30));m=pr(s,-64,(z+z2)/2);r=19*z;rx=r*.42
                d.ellipse((m[0]-rx,m[1]-r,m[0]+rx,m[1]+r),fill=(232,226,214))
                for e_ in(-.4,.4): d.ellipse((m[0]+e_*rx-2*z*.6,m[1]-r*.25-2*z,m[0]+e_*rx+2*z*.6,m[1]-r*.25+2*z),fill=(8,8,8))
                d.ellipse((m[0]-rx*.35,m[1]+r*.2,m[0]+rx*.35,m[1]+r*.7),fill=(8,8,8))
    a=AC.A(AC.blur(im,1.0));_c[v]=a;return a
def lights(t,mode):
    """white (broken lamp), red beacon, green sign"""
    w=.9 if (t%1.7)>.22 and not .9<(t%2.9)<1.02 else .12
    r=max(0,math.sin(t*4.2))**2
    return w,r,1.
WM=(.20+.95*AC.glow(540,560,520,640)+.25*AC.glow(540,1500,700,500));RM=(AC.glow(150,620,620,760)+.5*AC.glow(540,1500,900,420));GM=(AC.glow(540,760,330,330)+.45*AC.glow(540,1260,260,300))
def sign_img():
    if 'sg' in _c: return _c['sg']
    o={}
    for k,t in(('n','EXIT'),('m','EXIT')):
        im=Image.new('RGB',(W,H));d=ImageDraw.Draw(im);d.rounded_rectangle((468,690,612,748),7,fill=(12,70,40),outline=(40,200,120),width=3);d.text((540,719),t,font=BF(44),fill=(190,255,215),anchor='mm')
        if k=='m': im.paste(im.crop((468,690,612,749)).transpose(Image.FLIP_LEFT_RIGHT),(468,690))
        a=AC.A(im);o[k]=a+AC.A(AC.blur(im,22))*1.5
    _c['sg']=o;return o
def hall(v,t,door=0.,inner=None,bright=1.,prints=None):
    w,r,g=lights(t,v);A_=hall_art(v)
    if v==3: w*=.55;r=.35+.65*r
    img=A_*((.17+.92*w*WM)*np.float32([1.0,1.0,.92])+.62*r*RM*np.float32([1.5,.22,.18])+.55*g*GM*np.float32([.35,1.15,.62]))
    if v==3:  # something is watching from every open room
        for s in(-1,1):
            for z,ph in((1.28,0),(2.02,1.3),(3.4,2.1)):
                if (t*.8+ph+s)%2.1>.15:
                    m=pr(s,-10,z)
                    for e_ in(-1,1): cv2.ellipse(img,(int(m[0]+e_*5*z),int(m[1])),(max(1,int(2.2*z)),max(2,int(4*z))),0,0,360,(235,235,220),-1,cv2.LINE_AA)
    if prints is not None:
        n=int(prints)
        for i in range(n):
            z=5.0/(1+.42*i)
            if z<1.02: break
            m=pr(-.16 if i%2 else .16,216,z);a_=min(1,prints-i)
            cv2.ellipse(img,(int(m[0]),int(m[1])),(int(9*z),int(4.4*z)),-84 if i%2 else 84,0,360,(14,12,14),-1,cv2.LINE_AA);cv2.ellipse(img,(int(m[0]),int(m[1]-9*z*.9)),(int(6.5*z),int(3.2*z)),0,0,360,(14,12,14),-1,cv2.LINE_AA)
    x0,y0,x1,y1=DR
    if inner is not None and door>.01: img[y0:y1,x0:x1]=cv2.resize(inner,(x1-x0,y1-y0),interpolation=cv2.INTER_AREA)
    elif door>.01: img[y0:y1,x0:x1]=3
    if door<.99:
        wd=(x1-x0)*(1-door);a=x1-wd;sk=10*door;l=.30+.55*w
        cv2.fillPoly(img,[np.array([(a,y0-sk),(x1,y0),(x1,y1),(a,y1+sk*1.3)],np.int32)],tuple(float(c)*l for c in(96,108,104)),cv2.LINE_AA)
        if wd>24: cv2.rectangle(img,(int(a+wd*.12),935),(int(a+wd*.88),950),tuple(float(c)*l for c in(190,196,190)),-1);cv2.rectangle(img,(int(a+wd*.3),800),(int(a+wd*.7),880),tuple(float(c)*l for c in(40,70,62)),-1)
    img+=sign_img()['m' if v==5 else 'n']*(.85+.15*math.sin(t*31))
    if w>.5: img+=AC.glow(540,500,120,60)*np.float32([60,60,50])
    if v==2: img=np.ascontiguousarray(img[::-1])
    return np.ascontiguousarray(img*bright)
def rect(v): return DR if v!=2 else (DR[0],H-DR[3],DR[2],H-DR[1])
def through(v0,v1,t,k):
    """travel through the far door of v0 into v1; k 0..1, one sixth of the frame per door"""
    Z=6**k;x0,y0,x1,y1=rect(v0);p=(540,y0*1.2);inner=hall(v1,t) if v1!=2 or v0!=2 else hall(v1,t)
    a=hall(v0,t,1.,inner if v0!=2 else np.ascontiguousarray(inner[::-1]))
    M=np.float32([[Z,0,(1-Z)*p[0]],[0,Z,(1-Z)*p[1]]]);o=cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    q=(x1-x0)/W*Z;tx=Z*x0+(1-Z)*p[0];ty=Z*y0+(1-Z)*p[1]   # the next hallway, drawn sharp
    r=cv2.warpAffine(inner,np.float32([[q,0,tx],[0,q,ty]]),(W,H),flags=cv2.INTER_AREA if q<.5 else cv2.INTER_LINEAR);m=cv2.warpAffine(np.ones((H,W),np.float32),np.float32([[q,0,tx],[0,q,ty]]),(W,H))[...,None]
    return o*(1-m)+r*m
# ---- the side view he runs along ----
LOOPW=1560;DOORX=5150
def strip():
    if 'st' in _c: return _c['st']
    im=Image.new('RGB',(LOOPW,H),(98,98,88));d=ImageDraw.Draw(im);rng=np.random.default_rng(3)
    d.rectangle((0,0,LOOPW,250),fill=(40,40,38));d.rectangle((0,900,LOOPW,1240),fill=(66,66,60));d.line((0,900,LOOPW,900),fill=(46,46,42),width=7);d.rectangle((0,1240,LOOPW,H),fill=(60,52,52));d.rectangle((0,1226,LOOPW,1244),fill=(44,42,40))
    d.rectangle((0,290,LOOPW,312),fill=(74,70,64));d.rectangle((0,330,LOOPW,342),fill=(82,60,50))
    for x in(150,980): d.rectangle((x,560,x+290,1240),fill=(54,44,40));d.rectangle((x+18,580,x+272,1240),fill=(92,70,62));d.rectangle((x+60,640,x+230,800),fill=(70,54,48));d.ellipse((x+236,900,x+262,926),fill=(190,160,96))
    for x in(560,1380): d.rectangle((x,250,x+74,1240),fill=(84,84,76))
    for _ in range(34): x=rng.uniform(0,LOOPW-90);y=rng.uniform(360,1100);d.polygon([(x,y),(x+rng.uniform(20,80),y+10),(x+rng.uniform(10,50),y+rng.uniform(30,120))],fill=tuple(int(c*rng.uniform(.68,.9)) for c in(98,98,88)))
    for _ in range(16): x=rng.uniform(0,LOOPW-60);y=rng.uniform(1270,1420);r=rng.uniform(8,26);d.polygon([(x,y),(x+r,y-r*.6),(x+r*2,y)],fill=(40,36,36))
    _c['st']=AC.A(AC.blur(im,1.1));return _c['st']
def side(T,door=0.,inner=None):
    # distance run: full speed, then he slows at the exit
    sp=640;s=sp*min(T,6.6)+(sp*1.5*(1-(1-min(1,max(0,(T-6.6)/1.5)))**2)/2*1.0 if T>6.6 else 0)
    o=int(s)%LOOPW;st=strip();a=np.concatenate([st[:,o:],st[:,:o]],1)[:,:W].copy()
    dx=DOORX-s+0   # exit door on the back wall
    r=max(0,math.sin(T*5.0))**2;f=.9 if (T%1.3)>.16 else .25
    lx=(900-s*1.0)%LOOPW-200
    L=(.24+.42*f*AC.glow(540,620,620,900))*np.float32([1,1,.94])+.95*r*AC.glow(540,360,900,900)*np.float32([1.5,.2,.16])
    wx=dx+140
    if dx<W+400: L=L+.95*AC.glow(wx,620,420,560)*np.float32([.35,1.15,.62])
    img=a*L
    bx=int((700-s)%LOOPW)   # red beacon
    for b_ in(bx,bx-LOOPW): 
        if -60<b_<W+60: cv2.circle(img,(b_,400),30,(255*(.25+.75*r),40*r,34*r),-1,cv2.LINE_AA);cv2.rectangle(img,(b_-36,360),(b_+36,376),(40,38,38),-1)
    if dx<W+300:
        x0=int(dx);y0,y1=742,1240;wd=280
        cv2.rectangle(img,(x0-20,y0-20),(x0+wd+20,y1),(50,54,54),-1)
        xa,xb=max(0,x0),min(W,x0+wd)
        if xb>xa:
            if inner is not None and door>.01: img[y0:y1,xa:xb]=cv2.resize(inner,(wd,y1-y0),interpolation=cv2.INTER_AREA)[:,xa-x0:xb-x0]
            dw=wd*(1-door);a0=x0+wd-dw
            if door<.99: cv2.fillPoly(img,[np.array([(a0,y0-16*door),(x0+wd,y0),(x0+wd,y1),(a0,y1+22*door)],np.int32)],(40,52,48),cv2.LINE_AA);cv2.rectangle(img,(int(a0+dw*.12),1000),(int(a0+dw*.88),1022),(96,112,104),-1)
        k=1.55;sg=sign_img()['n'];M=np.float32([[k,0,wx-k*540],[0,k,655-k*719]]);img+=cv2.warpAffine(sg,M,(W,H))*(.85+.15*math.sin(T*31))
        # the same broken light
        c=(int(wx-330),410);cv2.line(img,(c[0]-50,250),(c[0]-70,c[1]),(16,16,16),4);cv2.line(img,(c[0]+60,250),(c[0]+70,c[1]-50),(16,16,16),4);cv2.fillPoly(img,[np.array([(c[0]-90,c[1]),(c[0]+90,c[1]-56),(c[0]+98,c[1]-26),(c[0]-82,c[1]+32)],np.int32)],tuple(float(v)*(.3+.7*f) for v in(206,208,196)),cv2.LINE_AA)
    return np.ascontiguousarray(img),dx
def actor(img,who,p,x,y,s,face=1,lit=.9):
    i8=np.ascontiguousarray(np.clip(img,0,255).astype(np.uint8));AC.draw(i8,who,p,x,y,s,face,lit);return i8.astype(np.float32)
def runlit(t): w,r,g=lights(t,0);return .42+.38*w+.12*r
def mosaic(v_,face):
    """v_ hallways across the frame, 1..81. Far enough away, they are him."""
    if 'til' not in _c:
        h=hall(0,.5)*1.25;_c['til']={n:np.tile(cv2.resize(h,(W//n,round(H/n)) if n<81 else (14,24),interpolation=cv2.INTER_AREA),(n,n,1)) for n in(1,3,9,27,81)}
        for n,a in _c['til'].items(): _c['til'][n]=cv2.resize(a,(W,H),interpolation=cv2.INTER_AREA) if a.shape[:2]!=(H,W) else a
        im=np.zeros((H,W,3),np.uint8);im[:]=(24,26,26);AC.draw(im,'copy',P(lean=0,aL=(16,8),aR=(-16,-8)),520,5010,5.3,1,1.);_c['face']=cv2.resize(im,(81,81),interpolation=cv2.INTER_AREA).astype(np.float32)/200
        rng=np.random.default_rng(2);_c['rnd']=rng.uniform(.55,1.15,(81,81,1)).astype(np.float32);_c['mean']=_c['til'][81].mean()
    n=next(k for k in(1,3,9,27,81) if k>=v_-1e-6);a0=(81-n)//2
    C=_c['rnd']*(1-face)+(_c['face']*2.5*(.8+.2*_c['rnd']))*face if face>0 else _c['rnd']*np.ones((1,1,3),np.float32)
    if n==1: C=C*0+1
    C=cv2.resize(np.ascontiguousarray(C[a0:a0+n,a0:a0+n]),(W,H),interpolation=cv2.INTER_NEAREST)
    img=_c['til'][n]*C;z=n/v_
    return cv2.warpAffine(img,np.float32([[z,0,(1-z)*540],[0,z,(1-z)*960]]),(W,H),flags=cv2.INTER_LINEAR)
SW=[22.0,24.4,26.7,29.0,32.6]           # the five doors
SEQ=[0,1,2,3,4,5]
def film(T):
    dx=dy=0.;z=1.;tx,ty=540,960
    if T<10.3+1.75+1.9:   # ------------- running, the exit, and what is behind it
        if T<12.3:
            door=K(T,10.6,11.5);img,ex=side(T,door,hall(0,T) if door>0 else None)
            if T<8.0: p=AC.a_run(T)
            elif T<10.2: p=AC.mix(AC.a_run(8.0),AC.a_look(T-8)|dict(look=.8,head=-10),E((T-8)/.35))
            else: p=AC.mix(AC.a_look(2.),AC.a_reach((T-10.2)*1.4),K(T,10.2,10.6))
            if T>11.7: p=AC.mix(p,AC.a_stand(T)|dict(eyes='wide',look=.8,mouth='open'),K(T,11.7,12.0))
            x=380+(ex-380-250)*K(T,8.9,10.2)*1. if T>8.9 else 380;_c['hx']=x
            r=max(0,math.sin(T*5))**2;img=actor(img,'hero',p,x,1300,.8,1,.55+.3*r)
            z=1.03+.05*K(T,7.5,10);tx,ty=620,900
            if T<8: dy=6*abs(math.sin(T*12));dx=3*math.sin(T*9)
        else:   # dive into the doorway
            k=K(T,12.3,13.95);img,ex=side(T,1.,hall(0,T));x=_c.get('hx',380);img=actor(img,'hero',AC.a_stand(T)|dict(eyes='wide',look=.8),ex-250,1300,.8,1,.7)
            Z0=1.08*(1/1.08)**k;Z=(W/280)**k*Z0;x0,y0=ex,742;p0=(x0*W/(W-280),y0*H/(H-498));
            M=np.float32([[Z,0,(1-Z)*p0[0]],[0,Z,(1-Z)*p0[1]]]);o=cv2.warpAffine(img,M,(W,H),borderMode=cv2.BORDER_REPLICATE)
            q=280/W*Z;M=np.float32([[q,0,Z*x0+(1-Z)*p0[0]],[0,q,Z*y0+(1-Z)*p0[1]]]);r=cv2.warpAffine(hall(0,T),M,(W,H),flags=cv2.INTER_AREA);m=cv2.warpAffine(np.ones((H,W),np.float32),M,(W,H))[...,None]
            img=o*(1-m)+r*m
    elif T<22:   # ------------- the same hallway
        t=T-13.95;img=hall(0,T,K(T,21.3,22.0),hall(1,T) if T>21.3 else None)
        x=-120+500*min(1,t/1.0);p=AC.a_run(t) if t<1 else AC.mix(AC.a_run(1),AC.a_look(t-1)|dict(head=-14),E((t-1)/.3))
        y,s=1560,.74
        if t>1.3: p=AC.a_stand(T)|dict(eyes='wide',look=.8,head=-16*K(t,1.3,1.8)+20*K(t,3.2,3.7),mouth='open' if t>3.4 else 'flat')
        if T>18.9: p=AC.mix(AC.a_stand(T),AC.a_run(T),K(T,18.9,19.1));g=K(T,18.9,21.2);x=380+110*g;y=1560-330*g;s=.74-.42*g
        if T>21.1: p=AC.a_reach(1.5)
        img=actor(img,'hero',p,x,y,s,1,runlit(T));z=1.0+.0*t
    elif T<35:   # ------------- five doors
        i=max(j for j,a in enumerate(SW) if T>=a);t=T-SW[i];nx=SW[i+1] if i<4 else 35.0
        v0,v1=SEQ[i],SEQ[i+1];L=nx-SW[i]
        if t<.75: img=through(v0,v1,T,E(t/.75))
        else:
            op=K(T,nx-.35,nx) if i<4 else 0
            img=hall(v1,T,op,(hall(SEQ[i+2],T) if v1!=2 else np.ascontiguousarray(hall(SEQ[i+2],T)[::-1])) if op>0 else None,prints=(t-.7)*4.6 if v1==4 else None)
            if v1==5 and t>1.1: z=1+.10*K(t,1.1,2.4)
        fy=1400 if v1!=2 else 1540
        if v1==4:
            g=K(t,2.3,3.5);p=AC.a_run(T) if t<1.0 else scared(T) if t<2.3 else AC.a_run(T);img=actor(img,'hero',p,300+150*g,1620-230*g,.66-.22*g,1,runlit(T))
        elif v1==5: img=actor(img,'hero',AC.mix(AC.a_run(T),scared(T),K(t,1.0,1.25)),400,1560,.66,1,runlit(T))
        else: g=min(1,t/L);img=actor(img,'hero',AC.a_run(T),400+50*g,fy+130*(1-g),.62-.20*g,1,runlit(T))
        dy=5*abs(math.sin(T*12))
    elif T<47.75:   # ------------- someone running at him
        t=T-35;u=max(0,(T-37.2)/10.4);near=u**2.6
        img=hall(5,T,K(T,36.2,37.0))
        w,r,_=lights(T,5);dk=1. if T<41 else (1. if (T*1.9)%1<.62 else .3);img*=dk
        if T>37.0:
            s=.155+.72*near;rx=540+20*math.sin(T*1.7)*near*4;ry=1090+500*near
            img=actor(img,'hero',dict(AC.a_run(T*1.05),mouth='open'),rx+110*near,ry,s,-1,(.35+.5*max(w,r))*dk if T<44 else .8*dk)
        p=AC.a_stand(T)|dict(eyes='wide',look=.8);
        if T>39.2: p=AC.mix(p,AC.a_point(T-39.2),K(T,39.2,39.5))
        if T>42: p=scared(T)
        if T>45.2: p=AC.a_back(T)
        img=actor(img,'hero',p,300-50*K(T,45.2,47.5),1640,.86,1,runlit(T)*max(.35,dk));z=1.02+.10*K(T,38,47.6);tx,ty=500,1200
        if T>45: dx=6*math.sin(T*50)*K(T,45,47.7);dy=5*math.sin(T*61)*K(T,45,47.7)
    elif T<53.5:   # ------------- the whisper
        t=T-47.75;img=cv2.GaussianBlur(hall(5,T),(0,0),9)*.55
        hit=1-K(t,0,.5);gr=T>52.6
        img=actor(img,'hero',dict(P(lean=-2-10*hit,aL=(12,30),aR=(-16,4),head=-4,eyes='wide',look=.55 if t<1 else .15,mouth='open' if t<1 or gr else 'flat',dx=.0015*S(t,8))),690,2380,1.95,-1,.95)
        ln=K(t,.5,1.5);talk=49.3<T<52.5 and S(T,3.4)>-.1
        img=actor(img,'copy' if gr else 'hero',P(lean=7+6*ln,aL=(50,80),aR=(20,40),head=8+6*ln,eyes='wide' if t<.6 else 'open',look=.95,mouth='open' if talk else 'flat'),150+105*ln-120*hit,2400-20*ln,1.95,1,.80)
        z=1.04+.16*K(t,.4,5.6);tx,ty=480,860;dx=26*hit*math.sin(t*70);dy=20*hit*math.sin(t*57)
        img+=255*max(0,1-t/.12)
    else:   # ------------- he looks behind him
        if T<54.55:
            t=T-53.5;img=hall(0,.5)*1.25;p=AC.a_stand(T)|dict(eyes='wide',look=.8)
            fl=T>53.95;img=actor(img,'hero',dict(p,mouth='open' if fl else 'flat'),540,1500,.62,-1 if fl else 1,.9);_c['last']=img
        else:
            k=K(T,54.55,58.3);v_=81**k;img=mosaic(v_,K(k,.62,.93))
            if v_<1.9 and 'last' in _c:   # he shrinks away with the first hallway
                q=1/v_;M=np.float32([[q,0,(1-q)*540],[0,q,(1-q)*960]]);r=cv2.warpAffine(_c['last'],M,(W,H),flags=cv2.INTER_AREA);m=cv2.warpAffine(np.ones((H,W),np.float32),M,(W,H))[...,None];img=img*(1-m)+r*m
            if 58.45<T<58.52 or 58.62<T<58.67: img*=.1
            if T>58.95: img*=0
    M=np.float32([[z,0,(1-z)*tx+dx],[0,z,(1-z)*ty+dy]])
    if z!=1 or dx or dy: img=cv2.warpAffine(img.astype(np.float32),M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    vg=.45 if T<54.55 else .45*(1-K(T,54.55,56))
    return img*(1-vg*np.clip(np.hypot((xx-540)/900,(yy-900)/1250)-.35,0,1)[...,None])
scared=AC.a_scared
SC=dict(exitfilm=lambda b:lambda t,dur:film(b['_t0']+t))
if __name__=='__main__':
    import sys
    G=[float(v) for v in sys.argv[2:]];o=Image.new('RGB',(10*192,345*((len(G)+9)//10)))
    for i,t in enumerate(G):
        o.paste(Image.fromarray(np.clip(film(t),0,255).astype(np.uint8)).resize((190,338)),(i%10*192,i//10*345));ImageDraw.Draw(o).text((i%10*192+4,i//10*345+3),str(t),fill='yellow')
    o.save(sys.argv[1])
