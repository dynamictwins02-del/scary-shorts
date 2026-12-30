"""Stick figure actors and sets. Angles in degrees: 0 = straight down, + = the way the actor faces."""
import math,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFilter
W,H=1080,1920
FLOOR=1290
S=lambda t,f,p=0: math.sin(2*math.pi*f*t+p)
ease=lambda k:(lambda k:k*k*(3-2*k))(min(1,max(0,k)))
def P(lean=0,aL=(8,14),aR=(-8,0),lL=(6,4),lR=(-6,-8),head=0,eyes='open',look=0,mouth='flat',lift=0,dx=0,phone=0):
    return dict(lean=lean,aL=aL,aR=aR,lL=lL,lR=lR,head=head,eyes=eyes,look=look,mouth=mouth,lift=lift,dx=dx,phone=phone)
# every action: f(t since it began) -> pose
def a_stand(t): b=S(t,.3);return P(lean=1+b,aL=(9+b,16),aR=(-9-b,-2),look=.3*S(t,.17))
def gait(t,f,th,kn,arm,lean,bend):
    a=S(t,f);c=S(t,f,math.pi/2)
    return P(lean=lean,lL=(th*a,th*a-kn*max(0,c)),lR=(-th*a,-th*a-kn*max(0,-c)),aL=(-arm*a,-arm*a+bend),aR=(arm*a,arm*a+bend),lift=.012*abs(a))
def a_walk(t): return gait(t,.95,26,42,24,4,16)
def a_creep(t): p=gait(t,.5,22,50,10,16,45);p['eyes']='wide';return p
def a_run(t): p=gait(t,1.9,48,80,48,17,85);p['eyes']='wide';p['mouth']='open';return p
def a_phone(t): return P(lean=3+S(t,.25),aL=(28,128+2*S(t,.4)),head=16,look=.7,phone=1)
def a_reach(t): k=ease(t/1.4);return P(lean=9*k,aL=(10+72*k,16+72*k),aR=(-14,-4),lL=(16*k,8*k),lR=(-14*k,-18*k),look=.8,eyes='wide')
def a_knock(t): k=abs(S(t,.65))**6;return P(lean=5,aL=(62,118-34*k),look=.8)
def a_scared(t): j=1.6*S(t,9);return P(lean=-9+j*.6,aL=(52+j,158),aR=(44-j,150),lL=(14,2),lR=(-10,-20),eyes='wide',mouth='open',dx=.004*S(t,11))
def a_look(t): k=ease((t-.2)/.7);return P(lean=-3*k,aL=(12,22),aR=(-12,-4),look=1-2*k,head=-6*k,eyes='wide')
def a_crouch(t): return P(lean=30+S(t,.4),lL=(100,-32),lR=(82,-48),aL=(60,150),aR=(50,140),eyes='wide',mouth='open',dx=.003*S(t,10))
def a_sit(t): return P(lean=S(t,.25),lL=(90,2),lR=(86,-4),aL=(25,72),aR=(18,66))
def a_drive(t): return P(lean=-9+.6*S(t,.9),lL=(78,38),lR=(72,30),aL=(52,92+2*S(t,.7)),aR=(46,88),look=.8)
def a_type(t): return P(lean=8,lL=(90,2),lR=(86,-4),aL=(30,88+7*S(t,3)),aR=(26,84+7*S(t,3,2)),look=.8,head=6)
def a_sleep(t): return P(lean=-88+.8*S(t,.25),lL=(90,90),lR=(90,88),aL=(88,95),aR=(82,92),eyes='shut')
def a_situp(t): k=ease((t-.2)/.9);return P(lean=-88+82*k,lL=(90,90),lR=(90,88),aL=(88-50*k,95-10*k),aR=(82-90*k,92-92*k),eyes='wide' if k>.2 else 'shut',mouth='open' if k>.8 else 'flat')
def a_bedphone(t): return P(lean=-5+S(t,.2),lL=(90,90),lR=(90,88),aL=(30,126+2*S(t,3)),aR=(-6,4),head=8*ease(t),look=.5,mouth='grin',phone=1)
def a_hide(t): return P(lean=-88,lL=(90,90),lR=(90,88),aL=(88,95),aR=(82,92),eyes='wide',mouth='open',dx=.003*S(t,9))
def a_wave(t): return P(aL=(150,172+20*S(t,1.3)),mouth='smile')
def a_point(t): k=ease(t/.5);return P(lean=2,aL=(88*k,90*k),eyes='wide',mouth='open')
def a_talk(t): return P(aL=(30+14*S(t,.8),86+18*S(t,1.1)),aR=(-10,14),mouth='open' if S(t,3.2)>0 else 'flat')
def a_loom(t): return P(lean=5+1.2*S(t,.12),aL=(6,3),aR=(-4,-8),head=26*ease(t/2.6),mouth='grin')
def a_crawl(t): a=S(t,.8);return P(lean=82,aL=(12+26*a,2+20*a),aR=(12-26*a,2-20*a),lL=(38-24*a,-58),lR=(38+24*a,-58),head=-60,mouth='grin')
def a_reachout(t): k=ease(t/1.8);return P(lean=12*k,aL=(84*k,92*k),aR=(74*k,86*k),mouth='grin')
def a_fall(t): k=ease(t/.55);return P(lean=-86*k,lL=(20+66*k,88*k),lR=(-6+88*k,80*k),aL=(150*k,165*k),aR=(130*k,140*k),eyes='wide',mouth='open')
def a_back(t): p=gait(-t,.55,18,34,8,-7,60);p['eyes']='wide';p['mouth']='open';return p
ACTS={k[2:]:v for k,v in list(globals().items()) if k.startswith('a_')}
def mix(p,q,k):
    o={}
    for n in p:
        a,b=p[n],q[n]
        if isinstance(a,tuple): o[n]=tuple(x+(y-x)*k for x,y in zip(a,b))
        elif isinstance(a,str): o[n]=b if k>.5 else a
        else: o[n]=a+(b-a)*k
    return o
LOOK={ # body, torso, outline, head, eyes
 'hero':((232,226,214),(196,52,48),(12,12,16),(240,234,222),(18,18,22)),
 'friend':((232,226,214),(66,128,176),(12,12,16),(240,234,222),(18,18,22)),
 'other':((232,226,214),(206,160,66),(12,12,16),(240,234,222),(18,18,22)),
 'it':((5,5,7),(5,5,7),(74,82,104),(5,5,7),(250,250,240))}
def draw(img,who,p,x,y,size,face,lit=1.):
    """x,y = feet position in pixels, size 1 = 860 px tall"""
    U=860*size;body,tor,edge,hc,ec=[tuple(float(c)*lit for c in q) for q in LOOK[who]]
    if who=='it': edge=LOOK[who][2]; ec=LOOK[who][4]
    v=lambda a,l:np.array([face*math.sin(math.radians(a)),math.cos(math.radians(a))])*l*U
    al=1.18 if who=='it' else 1
    hip=np.zeros(2);sh=hip-v(-p['lean'],.31);top=hip-v(-p['lean'],.345)
    limbs={}
    for n,a in(('lR',p['lR']),('lL',p['lL'])): k=hip+v(a[0],.225);limbs[n]=(hip,k,k+v(a[1],.235))
    for n,a in(('aR',p['aR']),('aL',p['aL'])): k=sh+v(a[0],.165*al);limbs[n]=(sh,k,k+v(a[1],.17*al))
    r=.088*U;hd=top-v(-(p['lean']+p['head']*(-.4 if abs(p['lean'])<60 else .4)),.088)
    foot=max(hip[1],*(limbs[n][i][1] for n in('lL','lR') for i in(1,2)))
    if abs(p['lean'])>60: foot=max(foot,sh[1],*(limbs[n][2][1] for n in('aL','aR')))
    o=np.array([x+p['dx']*U,y-foot-p['lift']*U])
    q=lambda z:tuple(int(round(c*16)) for c in (z+o))
    w=max(3,int(.034*U))
    if who=='it': w=max(3,int(.026*U))
    def line(pts,c,w):
        cv2.polylines(img,[np.array([q(z) for z in pts],np.int32)],False,c,w,cv2.LINE_AA,4)
        for z in pts: cv2.circle(img,q(z),int(w*8),c,-1,cv2.LINE_AA,4)
    e=max(3,int(.011*U))
    # soft shadow on the ground
    for n in('aR','lR','lL'): line(limbs[n],edge,w+2*e)
    line((hip,top),edge,int(w*1.5)+2*e)
    cv2.circle(img,q(hd),int((r+e)*16),edge,-1,cv2.LINE_AA,4)
    dim=tuple(c*.74 for c in body) if who!='it' else body
    line(limbs['aR'],dim,w);line(limbs['lR'],dim,w);line(limbs['lL'],body,w)
    line((hip,top),tor,int(w*1.5))
    line(limbs['aL'],edge,w+2*e);line(limbs['aL'],body,w)
    if who!='it': line((sh,limbs['aL'][1]),tor,int(w*1.1))
    cv2.circle(img,q(hd),int(r*16),hc,-1,cv2.LINE_AA,4)
    if who=='friend': line((hd+np.array([-face*.075*U,-.05*U]),hd+np.array([-face*.135*U,.0]),hd+np.array([-face*.125*U,.08*U])),tuple(c*lit for c in(92,58,40)),int(w*.9))
    # face, turned with the head
    tl=math.radians(face*(p['lean'] if abs(p['lean'])>60 else p['head']))
    R=np.array([[math.cos(tl),-math.sin(tl)],[math.sin(tl),math.cos(tl)]])
    F=lambda a,b:hd+R@np.array([a*r,b*r])
    c=face*p['look']*.32 if p['look']>=0 else face*p['look']*.38
    c+=face*.12
    er=.135 if p['eyes']=='open' else .19
    if who=='it': er=.17
    for s in(-.3,.3):
        z=F(c+s,-.08)
        if p['eyes']=='shut' and who!='it': line((F(c+s-.13,-.05),F(c+s+.13,-.05)),ec,max(2,int(w*.22)))
        else:
            if p['eyes']=='wide' and who!='it':
                cv2.circle(img,q(z),int(r*.25*16),tuple(255*lit for _ in range(3)),-1,cv2.LINE_AA,4);cv2.circle(img,q(z),int(r*.25*16),ec,max(2,int(w*.13)),cv2.LINE_AA,4);er=.09
            cv2.circle(img,q(z),int(r*er*16),ec,-1,cv2.LINE_AA,4)
    if who!='it' and p['eyes']=='wide':
        for s in(-1,1): line((F(c+s*.48,-.5),F(c+s*.16,-.6)),ec,max(2,int(w*.17)))
    m=p['mouth']
    if who=='it' and m=='open': m='grin'
    if m=='open': cv2.ellipse(img,tuple(int(k) for k in(F(c,.46)+o)),(max(2,int(r*.15)),max(2,int(r*.21))),0,0,360,ec,-1,cv2.LINE_AA)
    elif m=='flat' and who!='it': line((F(c-.16,.42),F(c+.16,.42)),ec,max(2,int(w*.2)))
    elif m in('smile','grin'):
        n=.5 if m=='grin' else .24
        line([F(c+n*math.cos(a),.18+n*.75*math.sin(a)) for a in np.linspace(.25,math.pi-.25,12)],ec,max(2,int(w*.2)))
    if p['phone']>.5:
        h=limbs['aL'][2];a=face*.035*U
        cv2.rectangle(img,tuple(int(k) for k in(h+o-[.022*U,.075*U])),tuple(int(k) for k in(h+o+[.022*U,.02*U])),(150,205,255),-1,cv2.LINE_AA)
        return h+o
# ---------------- sets ----------------
def blur(im,r): return im.filter(ImageFilter.GaussianBlur(r))
def A(im): return np.asarray(im.convert('RGB')).astype(np.float32)
_y,_x=np.mgrid[0:H,0:W].astype(np.float32)
def glow(cx,cy,rx,ry): return np.exp(-(((_x-cx)/rx)**2+((_y-cy)/ry)**2))[...,None]
def new(c): im=Image.new('RGB',(W,H),c);return im,ImageDraw.Draw(im)
def room(wall,floor):
    im,d=new(wall);d.rectangle((0,1240,W,H),fill=floor);d.rectangle((0,1222,W,1242),fill=tuple(int(c*1.35) for c in wall));return im,d
def window(d,x,y,w=250,h=360):
    d.rectangle((x-14,y-14,x+w+14,y+h+14),fill=(44,42,50));d.rectangle((x,y,x+w,y+h),fill=(58,80,124));d.ellipse((x+w*.55,y+40,x+w*.55+62,y+102),fill=(214,220,232))
    d.line((x+w/2,y,x+w/2,y+h),fill=(44,42,50),width=12);d.line((x,y+h/2,x+w,y+h/2),fill=(44,42,50),width=12)
def s_dorm():
    im,d=room((40,44,62),(30,27,33));window(d,690,330)
    d.rectangle((120,360,330,640),fill=(66,48,60));d.ellipse((175,430,275,530),fill=(128,72,72))
    d.rectangle((40,1130,640,1215),fill=(62,50,48));d.rectangle((40,960,72,1290),fill=(74,58,52));d.rectangle((612,1090,640,1290),fill=(74,58,52))
    d.rounded_rectangle((66,1080,634,1150),26,fill=(104,112,142));d.rounded_rectangle((80,1040,220,1096),24,fill=(150,158,184))
    return A(blur(im,1.2))*(.5+.75*glow(700,760,640,720))
def s_door():
    im,d=room((46,44,56),(32,28,32));d.rectangle((640,470,1000,1240),fill=(62,54,54));d.rectangle((664,494,976,1240),fill=(92,66,54))
    for q in((700,540,800,830),(840,540,940,830),(700,890,800,1180),(840,890,940,1180)): d.rectangle(q,fill=(76,54,45))
    d.ellipse((684,868,722,906),fill=(206,176,112));d.ellipse((810,640,830,660),fill=(220,200,140))
    a=A(blur(im,1.2))*(.45+.7*glow(700,900,620,700));a[1232:1242,664:976]=(255,206,130)
    return a+glow(820,1262,260,60)*np.float32([110,82,44])
def s_hall():
    im,d=new((60,60,56));f=(440,640,640,960)
    d.polygon([(0,0),(W,0),(f[2],f[1]),(f[0],f[1])],fill=(78,78,70));d.polygon([(0,H),(W,H),(f[2],f[3]),(f[0],f[3])],fill=(58,44,46))
    d.polygon([(0,0),(f[0],f[1]),(f[0],f[3]),(0,H)],fill=(92,90,74));d.polygon([(W,0),(f[2],f[1]),(f[2],f[3]),(W,H)],fill=(84,82,68));d.rectangle(f,fill=(16,16,18))
    for s in(0,1):
        for u in(.0,.38,.64,.82):
            u2=u+(1-u)*.24;X=lambda u:(f[0]*u if not s else W-(W-f[2])*u);lo=lambda u:H-(H-f[3])*u;hi=lambda u:lo(u)-(lo(u)-f[1]*u)*.72
            d.polygon([(X(u),lo(u)),(X(u),hi(u)),(X(u2),hi(u2)),(X(u2),lo(u2))],fill=(70,48,40),outline=(34,24,22))
    for u in(.25,.55,.76,.9): y=f[1]*u;w=210*(1-u)+12;d.ellipse((540-w,y-34*(1-u)-3,540+w,y+34*(1-u)+3),fill=(255,250,224))
    a=A(blur(im,1.4));return a*(.3+.75*glow(540,700,620,900))+A(blur(im,40))*.12
def s_woods():
    im,d=new((22,32,44));d.ellipse((730,250,880,400),fill=(206,214,222));rng=np.random.default_rng(4)
    for L,(n,c,w) in enumerate(((13,(30,42,54),34),(8,(20,28,37),62),(4,(10,14,20),110))):
        for x in np.linspace(-40,W+40,n)+rng.uniform(-40,40,n):
            if L==2 and 260<x<820: continue
            ww=w*rng.uniform(.7,1.2);d.polygon([(x-ww/2,1290+L*30),(x-ww*.3,0),(x+ww*.3,0),(x+ww/2,1290+L*30)],fill=c)
            for _ in range(4):
                y=rng.uniform(150,850);s=rng.choice([-1,1]);d.line((x,y,x+s*ww*2.2,y-ww*1.3),fill=c,width=int(max(5,ww*.16)))
        if L<2: im=blur(im,5-3*L);d=ImageDraw.Draw(im)
    d.rectangle((0,1250,W,H),fill=(17,22,24));a=A(blur(im,1.5))
    return a*(.6+.6*glow(700,600,700,900))+glow(540,1200,900,170)*np.float32([30,40,48])
def s_street():
    im,d=new((20,22,36))
    for x,w,h in((-20,300,420),(300,260,330),(780,340,480)):
        d.rectangle((x,1240-h,x+w,1240),fill=(13,14,22));d.polygon([(x-20,1240-h),(x+w/2,1240-h-130),(x+w+20,1240-h)],fill=(13,14,22))
    d.rectangle((840,900,900,980),fill=(196,150,70));d.rectangle((0,1240,W,H),fill=(30,30,36));d.rectangle((0,1340,W,1352),fill=(20,20,25))
    d.rectangle((560,430,576,1250),fill=(52,54,62));d.rectangle((440,424,576,440),fill=(52,54,62));d.ellipse((420,430,500,466),fill=(255,232,170))
    a=A(blur(im,1.2));cone=(np.clip(1-np.abs(_x-460)/(40+np.maximum(_y-450,0)*.42),0,1)*(_y>450))[...,None]
    return a*(.75+.4*cone)+cone*np.float32([64,54,30])+glow(460,1300,360,70)*np.float32([52,44,24])
def s_stairs():
    im,d=new((44,42,52));d.rectangle((0,1290,W,H),fill=(28,26,30))
    for i in range(9):
        x=300+i*92;y=1290-(i+1)*82;d.rectangle((x,y,W,1290),fill=(66-3*i,54-2*i,52-2*i));d.rectangle((x,y,W,y+12),fill=(98-5*i,80-4*i,74-4*i))
    d.line((300,1010,1080,316),fill=(110,88,72),width=20)
    for i in range(9): x=330+i*92;d.line((x,1290-(i+1)*82,x,983-i*82),fill=(84,68,60),width=8)
    return A(blur(im,1.2))*(.28+.85*glow(320,1150,620,620))
def s_library():
    im,d=room((38,34,38),(34,28,28));rng=np.random.default_rng(7);C=[(110,54,48),(52,82,88),(120,98,58),(62,58,88),(76,92,62)]
    for x0,x1 in((0,300),(780,W)):
        d.rectangle((x0,240,x1,1250),fill=(54,38,32))
        for r in range(6):
            y=270+r*163;d.rectangle((x0+14,y,x1-14,y+138),fill=(18,14,16));x=x0+18
            while x<x1-44: w=int(rng.integers(16,34));h=int(rng.integers(88,130));d.rectangle((x,y+138-h,x+w,y+138),fill=C[rng.integers(5)]);x+=w+3
    d.rectangle((330,500,750,1230),fill=(22,20,25))
    for i in range(4): d.rectangle((370+i*24,560+i*20,392+i*24,1230-i*20),fill=(34,28,28));d.rectangle((688-i*24,560+i*20,710-i*24,1230-i*20),fill=(34,28,28))
    return A(blur(im,1.2))*(.35+.95*glow(540,880,460,620))
def s_bathroom():
    im,d=room((62,76,78),(42,46,50))
    for x in range(0,W,108): d.line((x,0,x,1230),fill=(50,62,64),width=4)
    for y in range(0,1230,108): d.line((0,y,W,y),fill=(50,62,64),width=4)
    d.rectangle((560,400,960,900),fill=(136,142,140));d.rectangle((580,420,940,880),fill=(26,34,40));d.polygon([(600,440),(680,440),(610,640),(600,640)],fill=(44,56,62))
    d.rounded_rectangle((540,985,980,1070),30,fill=(176,184,184));d.rectangle((720,1070,800,1250),fill=(150,158,158));d.rectangle((748,930,768,990),fill=(170,176,176));d.rectangle((640,330,880,352),fill=(250,250,235))
    return A(blur(im,1.2))*(.35+.85*glow(740,650,560,700))
def s_desk():
    im,d=room((36,38,54),(28,25,31));window(d,110,340,230,330)
    d.rectangle((560,1010,1040,1036),fill=(96,70,54))
    for x in(590,1000): d.rectangle((x,1036,x+22,1290),fill=(70,52,42))
    d.polygon([(716,1008),(760,850),(772,850),(730,1008)],fill=(120,190,235));d.rectangle((716,1000,860,1012),fill=(60,62,72))
    d.rectangle((330,1092,480,1112),fill=(82,60,50));d.rectangle((330,860,346,1290),fill=(70,52,42));d.rectangle((464,1112,480,1290),fill=(70,52,42))
    return A(blur(im,1.2))*(.45+.4*glow(640,900,600,700))+glow(650,900,250,250)*np.float32([26,52,76])
def s_black(): return np.zeros((H,W,3),np.float32)+np.float32([6,7,10])
def s_car():
    im,d=new((14,17,28))
    for x,h in((60,520),(230,640),(420,560),(700,660),(880,540),(1030,620)): d.polygon([(x-70,1130),(x,1130-h),(x+70,1130)],fill=(10,13,20))
    d.rectangle((0,1130,W,H),fill=(26,27,33));return A(blur(im,2))
def car_front(img,t):
    """car body drawn over the actors; seats at x .36 (back) and .56 (front)"""
    for i in range(-1,4):
        x=int(i*420-(t*900)%420);cv2.rectangle(img,(x,1400),(x+190,1414),(120,112,84),-1)
    b=int(3*S(t,2.2));c=(58,30,36);e=(104,60,64)
    pts=np.array([(60,1130),(70,960),(230,935),(1000,950),(1035,1130),(1030,1230),(60,1230)])+[0,b]
    cv2.fillPoly(img,[pts.astype(np.int32)],c,cv2.LINE_AA)
    roof=np.array([(215,945),(300,640),(700,620),(850,950)])+[0,b];cv2.polylines(img,[roof.astype(np.int32)],False,c,26,cv2.LINE_AA);cv2.line(img,(505,630+b),(505,940+b),c,20,cv2.LINE_AA)
    cv2.line(img,(505,950+b),(505,1215+b),e,4,cv2.LINE_AA)
    for x in(260,840): cv2.circle(img,(x,1235),98,(10,10,12),-1,cv2.LINE_AA);cv2.circle(img,(x,1235),48,(84,86,94),-1,cv2.LINE_AA)
    cv2.ellipse(img,(1010,1030+b),(26,36),0,0,360,(255,236,180),-1,cv2.LINE_AA)
SETS={k[2:]:v for k,v in list(globals().items()) if k.startswith('s_')}
