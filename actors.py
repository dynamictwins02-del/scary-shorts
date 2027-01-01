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
def a_read(t): return P(lean=4+S(t,.25),aL=(30,104+2*S(t,.3)),aR=(20,100),head=18,look=.6,phone=2)
def a_readup(t): k=ease((t-.1)/.5);p=a_read(t);p.update(head=18-26*k,look=.6-1.4*k,eyes='wide');return p
def a_readscared(t): p=a_read(t);p.update(lean=-6+1.4*S(t,9),eyes='wide',mouth='open',dx=.004*S(t,11));return p
def a_runbook(t): p=a_run(t);p.update(aL=(38,112),phone=2);return p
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
 'copy':((232,226,214),(196,52,48),(12,12,16),(240,234,222),(0,0,0)),
 'shade':((14,16,22),(14,16,22),(14,16,22),(14,16,22),(14,16,22)),
 'it':((5,5,7),(5,5,7),(74,82,104),(5,5,7),(250,250,240))}
def book(img,x,y,U,face,lit=1.):
    """open book; x,y = bottom of the spine"""
    k=lambda pts:np.array([(int(x+a*U),int(y+b*U)) for a,b in pts],np.int32)
    for s in(-1,1):
        cv2.fillPoly(img,[k([(0,.008),(s*.118,-.03),(s*.118,-.118),(0,-.08)])],tuple(c*lit for c in(112,34,34)),cv2.LINE_AA)
        cv2.fillPoly(img,[k([(0,-.006),(s*.104,-.04),(s*.104,-.122),(0,-.088)])],tuple(c*lit for c in(236,226,196)),cv2.LINE_AA)
        for j in range(3): a=k([(s*.018,-.024-j*.019),(s*.088,-.047-j*.019)]);cv2.line(img,tuple(map(int,a[0])),tuple(map(int,a[1])),(120,108,92),max(1,int(.005*U)),cv2.LINE_AA)
def monster(img,p,limbs,hd,sh,hip,o,q,line,U,r,w,e,edge,body,ec,face):
    """claws, ribs, stretched head, sunken eyes and a mouth full of teeth"""
    for n in('aR','aL'):
        _,el,ha=limbs[n];d=(ha-el)/max(1e-6,np.linalg.norm(ha-el));a0=math.atan2(d[1],d[0])
        for k,(sp,ln) in enumerate(((-.5,.085),(-.18,.12),(.12,.125),(.42,.1))):
            a1=a0+sp;a2=a0+sp*.35-.25*face;m=ha+np.array([math.cos(a1),math.sin(a1)])*ln*.5*U;z=m+np.array([math.cos(a2),math.sin(a2)])*ln*.62*U
            for c,ww in((edge,max(2,int(.009*U))+2),(body,max(2,int(.009*U)))): cv2.polylines(img,[np.array([q(ha),q(m),q(z)],np.int32)],False,c,ww,cv2.LINE_AA,4)
    ax=(hip-sh);px=np.array([-ax[1],ax[0]])/max(1e-6,np.linalg.norm(ax))
    for k in range(4):
        c=sh+ax*(.16+.15*k);h=(.046-.005*k)*U
        cv2.polylines(img,[np.array([q(c-px*h+ax*.035),q(c-ax*.01),q(c+px*h+ax*.035)],np.int32)],False,tuple(v*.8 for v in edge),max(1,int(.007*U)),cv2.LINE_AA,4)
    tl=math.radians(face*(p['lean'] if abs(p['lean'])>60 else p['head']));R=np.array([[math.cos(tl),-math.sin(tl)],[math.sin(tl),math.cos(tl)]])
    hd=hd+R@np.array([0,-.12*r]);F=lambda a,b:hd+R@np.array([a*r,b*r])
    th=np.linspace(0,2*math.pi,44,endpoint=False)
    def skull(g):  # wide brow, long narrow jaw
        return np.array([q(F((.98+g)*math.cos(t)*(1-.24*max(0,math.sin(t))),(1.14+g)*math.sin(t)*(1.22 if math.sin(t)>0 else 1))) for t in th],np.int32)
    cv2.fillPoly(img,[skull(e/r)],edge,cv2.LINE_AA,4);cv2.fillPoly(img,[skull(0)],body,cv2.LINE_AA,4)
    for k,a in enumerate((-.8,-.55,-.2,.25,.6,.85)):  # lank hair
        cv2.polylines(img,[np.array([q(F(a*.8,-1.0+.25*abs(a))),q(F(a*1.25,-.2)),q(F(a*1.3+.08*(-1)**k,.75+.2*(k%3)))],np.int32)],False,edge if abs(a)>.5 else body,max(1,int(.007*U)),cv2.LINE_AA,4)
    c=face*.10;ex=(.34,.27)
    for s,rad in((-1,ex[0]),(1,ex[1])):  # uneven eyes
        z=F(c+s*.37,-.16+.05*s)
        cv2.circle(img,q(z),int(r*(rad+.09)*16),(44,16,18),-1,cv2.LINE_AA,4)
        cv2.circle(img,q(z),int(r*rad*16),ec,-1,cv2.LINE_AA,4)
        cv2.circle(img,q(F(c+s*.37+.05*face,-.12+.05*s)),max(16,int(r*.075*16)),(8,4,6),-1,cv2.LINE_AA,4)
        for a in(.5,1.15,1.9,2.6): cv2.line(img,q(z+np.array([math.cos(a),math.sin(a)])*rad*r),q(z+np.array([math.cos(a),math.sin(a)])*rad*.62*r),(150,40,40),max(1,int(.003*U)),cv2.LINE_AA,4)
    if p['mouth']=='flat':  # shut, but far too wide, and stitched
        L=[F(c+x,.52+.16*x*x*-1) for x in np.linspace(-.66,.66,11)];cv2.polylines(img,[np.array([q(z) for z in L],np.int32)],False,ec,max(1,int(.008*U)),cv2.LINE_AA,4)
        for x in np.linspace(-.54,.54,7): cv2.line(img,q(F(c+x,.38-.1*x*x)),q(F(c+x+.03,.62-.14*x*x)),ec,max(1,int(.005*U)),cv2.LINE_AA,4)
        return
    op=.52;xs=np.linspace(-.72,.72,13);up=lambda x:.34-.30*(x/.72)**2;lo=lambda x:up(x)+.06+(op+.22)*(1-(abs(x)/.72)**2.2)
    cv2.fillPoly(img,[np.array([q(F(c+x,up(x))) for x in xs]+[q(F(c+x,lo(x))) for x in xs[::-1]],np.int32)],(96,14,18),cv2.LINE_AA,4)
    for i in range(12):
        a,b=xs[i],xs[i+1];m=(a+b)/2;hh=(lo(m)-up(m))
        u=.5+.16*((i*7)%3-1);l=.36+.14*((i*5)%3-1)
        cv2.fillPoly(img,[np.array([q(F(c+a,up(a))),q(F(c+b,up(b))),q(F(c+m,up(m)+hh*u))],np.int32)],(238,232,206),cv2.LINE_AA,4)
        cv2.fillPoly(img,[np.array([q(F(c+a,lo(a))),q(F(c+b,lo(b))),q(F(c+m,lo(m)-hh*l))],np.int32)],(226,218,190),cv2.LINE_AA,4)
def draw(img,who,p,x,y,size,face,lit=1.):
    """x,y = feet position in pixels, size 1 = 860 px tall"""
    if who=='book': return book(img,x,y,860*size,face,lit)
    U=860*size;body,tor,edge,hc,ec=[tuple(float(c)*lit for c in q) for q in LOOK[who]]
    if who=='it': edge=LOOK[who][2]; ec=LOOK[who][4]
    v=lambda a,l:np.array([face*math.sin(math.radians(a)),math.cos(math.radians(a))])*l*U
    al=1.34 if who=='it' else 1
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
    if who=='it': w=max(3,int(.021*U))
    def line(pts,c,w):
        cv2.polylines(img,[np.array([q(z) for z in pts],np.int32)],False,c,w,cv2.LINE_AA,4)
        for z in pts: cv2.circle(img,q(z),int(w*8),c,-1,cv2.LINE_AA,4)
    e=max(3,int(.011*U))
    # soft shadow on the ground
    for n in('aR','lR','lL'): line(limbs[n],edge,w+2*e)
    line((hip,top),edge,int(w*1.5)+2*e)
    if who!='it': cv2.circle(img,q(hd),int((r+e)*16),edge,-1,cv2.LINE_AA,4)
    dim=tuple(c*.74 for c in body) if who!='it' else body
    line(limbs['aR'],dim,w);line(limbs['lR'],dim,w);line(limbs['lL'],body,w)
    line((hip,top),tor,int(w*1.5))
    line(limbs['aL'],edge,w+2*e);line(limbs['aL'],body,w)
    if who=='it': return monster(img,p,limbs,hd,sh,hip,o,q,line,U,r,w,e,edge,body,ec,face)
    if who!='it': line((sh,limbs['aL'][1]),tor,int(w*1.1))
    cv2.circle(img,q(hd),int(r*16),hc,-1,cv2.LINE_AA,4)
    if who=='friend': line((hd+np.array([-face*.075*U,-.05*U]),hd+np.array([-face*.135*U,.0]),hd+np.array([-face*.125*U,.08*U])),tuple(c*lit for c in(92,58,40)),int(w*.9))
    if who=='shade': return
    if who=='copy': p=dict(p,mouth='grin',eyes='open')
    # face, turned with the head
    tl=math.radians(face*(p['lean'] if abs(p['lean'])>60 else p['head']))
    R=np.array([[math.cos(tl),-math.sin(tl)],[math.sin(tl),math.cos(tl)]])
    F=lambda a,b:hd+R@np.array([a*r,b*r])
    c=face*p['look']*.32 if p['look']>=0 else face*p['look']*.38
    c+=face*.12
    er=.135 if p['eyes']=='open' else .19
    if who in('it','copy'): er=.17 if who=='it' else .2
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
    if who=='copy':
        xs=np.linspace(-.66,.66,9);g=lambda x:.30-.20*(x/.66)**2;h=lambda x:g(x)+.05+.34*(1-(abs(x)/.66)**2)
        cv2.fillPoly(img,[np.array([q(F(c+x,g(x))) for x in xs]+[q(F(c+x,h(x))) for x in xs[::-1]],np.int32)],(250,250,244),cv2.LINE_AA,4)
        cv2.polylines(img,[np.array([q(F(c+x,g(x))) for x in xs]+[q(F(c+x,h(x))) for x in xs[::-1]],np.int32)],True,ec,max(2,int(w*.16)),cv2.LINE_AA,4)
        for x in np.linspace(-.5,.5,8): cv2.line(img,q(F(c+x,g(x))),q(F(c+x,h(x))),ec,max(1,int(w*.1)),cv2.LINE_AA,4)
        m='none'
    if m=='open': cv2.ellipse(img,tuple(int(k) for k in(F(c,.46)+o)),(max(2,int(r*.15)),max(2,int(r*.21))),0,0,360,ec,-1,cv2.LINE_AA)
    elif m=='flat' and who!='it': line((F(c-.16,.42),F(c+.16,.42)),ec,max(2,int(w*.2)))
    elif m in('smile','grin'):
        n=.5 if m=='grin' else .24
        line([F(c+n*math.cos(a),.18+n*.75*math.sin(a)) for a in np.linspace(.25,math.pi-.25,12)],ec,max(2,int(w*.2)))
    if p['phone']>1.5: h=limbs['aL'][2]+o;return book(img,h[0]+face*.03*U,h[1]+.02*U,U,face,lit)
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
def s_elevator(op=0):
    im,d=new((58,60,66));d.rectangle((0,1240,W,H),fill=(34,32,36));d.rectangle((0,0,W,150),fill=(40,42,46));d.rectangle((330,40,750,96),fill=(255,250,226))
    for x in(40,960): d.rectangle((x,170,x+80,1240),fill=(50,52,58))
    d.rectangle((230,320,850,1240),fill=(38,40,45))
    if op: d.rectangle((250,340,830,1240),fill=(8,8,11))
    else:
        d.rectangle((250,340,536,1240),fill=(92,96,104));d.rectangle((544,340,830,1240),fill=(92,96,104));d.rectangle((536,340,544,1240),fill=(20,20,24))
    d.rectangle((430,215,650,300),fill=(14,10,12));d.rectangle((890,640,945,900),fill=(28,30,34))
    for i in range(5): d.ellipse((906,660+i*46,930,684+i*46),fill=(210,170,90))
    return A(blur(im,1.2))*(.35+.75*glow(540,620,620,800))
def s_elevatoropen(): return s_elevator(1)
def s_bus():
    im,d=new((46,50,60));d.rectangle((0,1250,W,H),fill=(28,28,33));d.rectangle((0,0,W,210),fill=(60,64,74))
    for x in(100,620): d.rectangle((x,120,x+360,150),fill=(240,244,236))
    for x in(20,380,740): d.rounded_rectangle((x,400,x+320,820),26,fill=(12,15,28));d.ellipse((x+210,520,x+240,550),fill=(214,170,90))
    for x in(60,330,600,870): d.rounded_rectangle((x,900,x+56,1180),20,fill=(38,62,104));d.rounded_rectangle((x,1130,x+200,1180),18,fill=(46,74,122));d.rectangle((x+30,1180,x+50,1290),fill=(30,30,34));d.rectangle((x+150,1180,x+170,1290),fill=(30,30,34))
    for x in(300,840): d.rectangle((x,210,x+14,1290),fill=(170,150,70))
    return A(blur(im,1.2))*(.4+.7*glow(540,600,700,800))
def s_classroom():
    im,d=room((62,62,56),(44,38,36));d.rectangle((110,330,970,800),fill=(96,70,48));d.rectangle((130,350,950,780),fill=(28,48,42));d.rectangle((110,800,970,822),fill=(110,82,56))
    d.ellipse((490,190,590,290),fill=(214,210,196));d.line((540,240,540,205),fill=(20,20,20),width=6);d.line((540,240,566,252),fill=(20,20,20),width=6)
    for x in(40,400,760): d.rectangle((x,1080,x+270,1104),fill=(120,88,58));d.rectangle((x+14,1104,x+28,1290),fill=(60,60,66));d.rectangle((x+240,1104,x+254,1290),fill=(60,60,66))
    return A(blur(im,1.2))*(.35+.65*glow(540,640,640,760))
def s_closet():
    im,d=room((44,42,58),(30,27,33));d.rectangle((520,400,1010,1240),fill=(84,78,84));d.rectangle((540,420,990,1240),fill=(5,5,8))
    d.rectangle((540,420,680,1240),fill=(112,104,104));d.rectangle((850,420,990,1240),fill=(112,104,104))
    for x in(552,862):
        for y in range(450,1220,34): d.rectangle((x,y,x+116,y+20),fill=(94,88,90))
    d.rectangle((60,400,230,640),fill=(60,66,60));return A(blur(im,1.2))*(.42+.7*glow(420,820,600,720))
def s_shower():
    a=s_bathroom_wall();return a
def s_bathroom_wall():
    im,d=room((62,76,78),(42,46,50))
    for x in range(0,W,108): d.line((x,0,x,1230),fill=(50,62,64),width=4)
    for y in range(0,1230,108): d.line((0,y,W,y),fill=(50,62,64),width=4)
    d.rectangle((400,330,1060,348),fill=(170,174,174));d.rectangle((420,348,1050,1110),fill=(150,164,160))
    for x in range(420,1050,42): d.line((x,348,x-6,1110),fill=(126,142,140),width=9)
    d.rounded_rectangle((390,1100,1075,1285),40,fill=(188,194,192));return A(blur(im,1.4))*(.4+.75*glow(730,740,600,700))
def s_guard():
    im,d=room((30,33,40),(24,23,27))
    for r in range(2):
        for c in range(2):
            x=560+c*235;y=440+r*200;d.rectangle((x,y,x+220,y+180),fill=(12,12,15));d.rectangle((x+10,y+10,x+210,y+165),fill=(46,72,66));d.polygon([(x+10,y+165),(x+90,y+80),(x+130,y+80),(x+210,y+165)],fill=(62,92,84))
    d.rectangle((540,1010,1050,1036),fill=(82,72,66))
    for x in(560,1010): d.rectangle((x,1036,x+22,1290),fill=(52,48,48))
    d.rectangle((330,1092,480,1112),fill=(48,50,58));d.rectangle((330,860,346,1290),fill=(40,42,50));d.rectangle((464,1112,480,1290),fill=(40,42,50))
    return A(blur(im,1.2))*(.5+.5*glow(780,700,560,600))+glow(780,700,330,300)*np.float32([12,34,28])
def s_garage():
    im,d=new((44,45,48));d.rectangle((0,1150,W,H),fill=(36,36,39));d.rectangle((0,0,W,260),fill=(30,31,34))
    for x in(90,520,950): d.rectangle((x-50,200,x+50,1200),fill=(66,67,70));d.rectangle((x-50,980,x+50,1040),fill=(150,122,50))
    for x in(200,640): d.rectangle((x,214,x+240,236),fill=(236,246,232))
    for x in(180,470,760): d.line((x,1160,x-120,1700),fill=(120,118,104),width=10)
    return A(blur(im,1.4))*(.25+.85*glow(420,700,560,800))
def s_lobby():
    im,d=room((66,50,44),(38,28,28));d.rectangle((300,400,800,780),fill=(48,32,28))
    for r in range(4):
        for c in range(6): x=316+c*80;y=414+r*90;d.rectangle((x,y,x+66,y+74),fill=(22,15,14));d.ellipse((x+26,y+30,x+40,y+44),fill=(190,150,70))
    d.rectangle((90,440,210,600),fill=(120,96,54));d.rectangle((104,454,196,586),fill=(36,44,52));d.ellipse((880,440,1000,560),fill=(226,218,196));d.line((940,500,940,456),fill=(20,20,20),width=7);d.line((940,500,966,516),fill=(20,20,20),width=7)
    return A(blur(im,1.2))*(.4+.75*glow(540,760,600,640))
def s_living():
    im,d=room((48,44,50),(36,28,28));window(d,80,360,220,320)
    d.rounded_rectangle((330,960,800,1230),40,fill=(70,84,74));d.rounded_rectangle((310,1130,820,1250),34,fill=(84,100,88));d.rectangle((350,1250,376,1290),fill=(30,24,24));d.rectangle((760,1250,786,1290),fill=(30,24,24))
    d.rectangle((930,760,940,1290),fill=(60,54,50));d.polygon([(880,770),(990,770),(966,640),(904,640)],fill=(240,206,140));d.rectangle((480,460,720,640),fill=(70,56,50));d.rectangle((496,476,704,624),fill=(88,104,112))
    return A(blur(im,1.2))*(.4+.4*glow(500,900,700,700))+glow(935,780,330,380)*np.float32([70,52,26])
def s_building():
    im,d=new((40,30,32))
    for r in range(0,H,46):
        for x in range(-60,W,120): d.rectangle((x+(r//46%2)*60,r,x+112+(r//46%2)*60,r+40),fill=(50,36,36))
    for x,y in((40,120),(780,120),(40,1330),(780,1330)): d.rectangle((x,y,x+260,y+330),fill=(14,16,24))
    d.rectangle((300,420,780,1040),fill=(90,84,80));d.rectangle((325,445,755,1015),fill=(214,170,96));d.rectangle((280,1040,800,1066),fill=(110,102,96))
    return A(blur(im,1.2))*(.35+.8*glow(540,740,520,620))
def s_aptdoor():
    im,d=room((58,60,54),(40,32,34));d.rectangle((560,430,960,1240),fill=(44,40,38));d.rectangle((584,454,936,1240),fill=(54,72,66))
    for q in((620,700,900,900),(620,940,900,1190)): d.rectangle(q,fill=(44,60,55))
    d.ellipse((600,900,636,936),fill=(206,176,112));a=A(blur(im,1.2))*(.45+.7*glow(620,820,600,700));a[1232:1242,584:936]=(255,206,130);return a
def lobby_front(img,t):
    cv2.rectangle(img,(110,985),(970,1290),(74,48,38),-1);cv2.rectangle(img,(90,960),(990,1000),(120,84,60),-1)
    for x in(140,420,700): cv2.rectangle(img,(x,1040),(x+240,1250),(60,38,31),-1)
    cv2.rectangle(img,(790,905),(900,960),(24,24,28),-1);cv2.rectangle(img,(776,882),(914,908),(34,34,40),-1);cv2.ellipse(img,(230,960),(38,28),0,180,360,(200,166,84),-1,cv2.LINE_AA)
FRONT={'car':lambda i,t:car_front(i,t),'lobby':lobby_front}
SETS={k[2:]:v for k,v in list(globals().items()) if k.startswith('s_')}
