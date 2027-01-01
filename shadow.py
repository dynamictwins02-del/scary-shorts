"""Scenes for "My Shadow Stopped Following Me": one continuous picture driven by film time T."""
import math,numpy as np,cv2
from PIL import Image,ImageDraw
import actors as AC
W,H=1080,1920
E,P,S=AC.ease,AC.P,AC.S
K=lambda t,a,b:E((t-a)/max(.01,b-a))
xx,yy=AC._x,AC._y
def mask(who,p,size,face=1):
    """silhouette of an actor, feet at (540,1700)"""
    im=np.zeros((H,W,3),np.uint8)
    if who=='it': AC.draw(im,'it',p,540,1700,size,face); m=(im.sum(2)>0).astype(np.uint8)*255; m[AC_fill(im)]=255
    else:
        im[:]=255;AC.draw(im,'shade',p,540,1700,size,face);m=255-im.min(2)
    return m.astype(np.float32)/255
def AC_fill(im):
    g=(im.sum(2)>0).astype(np.uint8);c,_=cv2.findContours(g,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE);f=np.zeros(g.shape,np.uint8);cv2.drawContours(f,c,-1,1,-1);return f>0
def project(m,x,y,shear,ln,wide=1.,soft=3.):
    """ln>0 lies on the floor toward the viewer, ln<0 stands up the wall"""
    # source (540+dx,1700-h) -> (x+wide*dx+shear*h, y+ln*h)
    M=np.float32([[wide,-shear,x-540*wide+shear*1700],[0,-ln,y+ln*1700]])
    r=cv2.warpAffine(m,M,(W,H),flags=cv2.INTER_LINEAR);return cv2.GaussianBlur(r,(0,0),soft) if soft else r
pt=lambda dx,h,x,y,shear,ln,wide=1.:(x+wide*dx+shear*h,y+ln*h)
def dark(img,m,a): img*=(1-m*a)[...,None]
def eyes(img,c,d,r,k,sq=1.):
    if k<=.02: return
    for s in(-1,1):
        q=(int(c[0]+s*d),int(c[1]+s*d*.05));cv2.ellipse(img,q,(int(r*1.9),int(r*1.9*sq*k)+1),0,0,360,(26,10,12),-1,cv2.LINE_AA);cv2.ellipse(img,q,(int(r),max(1,int(r*sq*k))),0,0,360,(250,250,238),-1,cv2.LINE_AA);cv2.circle(img,q,max(2,int(r*.24)),(8,6,8),-1,cv2.LINE_AA)
_c={}
def street():
    if 's' in _c: return _c['s']
    im,d=AC.new((22,24,38))
    for x,w,h in((-40,300,420),(270,280,340),(560,230,300),(800,340,500)):
        d.rectangle((x,1240-h,x+w,1240),fill=(13,14,23));d.polygon([(x-20,1240-h),(x+w/2,1240-h-130),(x+w+20,1240-h)],fill=(13,14,23))
    d.rectangle((880,880,930,960),fill=(170,128,62))
    d.rectangle((0,1236,W,1700),fill=(112,106,98));d.rectangle((0,1236,W,1246),fill=(140,132,120));d.rectangle((0,1700,W,1722),fill=(70,68,66));d.rectangle((0,1722,W,H),fill=(34,34,40))
    for x in range(-500,1500,270): d.line((540+(x-540)*.9,1246,540+(x-540)*1.35,1700),fill=(84,80,74),width=5)
    d.line((0,1440,W,1440),fill=(88,84,78),width=4)
    for px in(330,1010): d.rectangle((px,400,px+16,1242),fill=(54,56,66));d.rectangle((px-110,392,px+16,408),fill=(54,56,66));d.ellipse((px-140,396,px-60,432),fill=(255,234,176))
    _c['s']=AC.A(AC.blur(im,1.1));return _c['s']
def lit_street(f1,f2):
    R=street();a=np.zeros((H,W),np.float32)
    for cx,f in((230,f1),(910,f2)):
        cone=np.clip(1.15-np.abs(xx-cx)/(50+np.maximum(yy-410,0)*.52),0,1)*(yy>405)*np.where(yy<1240,.30,1.0);a+=f*cone
    gl=(f1*AC.glow(230,1460,520,330)+f2*AC.glow(910,1460,520,330))[...,0]
    a=np.minimum(1.1,a*.6+gl*.75)[...,None]
    sky=np.where(yy<1236,1.,.30)[...,None]
    return R*(.55*sky+.95*a)*np.float32([1.06,.98,.86])+np.where(yy<1236,a[...,0],0)[...,None]*np.float32([34,28,14])
def bed():
    if 'b' in _c: return _c['b']
    im,d=AC.room((92,88,104),(74,60,56))
    d.rectangle((0,1240,W,H),fill=(82,66,60))
    for y in(1290,1362,1460,1590): d.line((0,y,W,y),fill=(66,52,48),width=4)
    d.rectangle((30,470,290,1240),fill=(70,56,50));d.rectangle((50,490,270,1240),fill=(112,80,62))
    for q in((78,540,242,800),(78,860,242,1180)): d.rectangle(q,fill=(94,66,52))
    d.ellipse((226,838,256,868),fill=(214,182,112))
    d.rectangle((770,440,1060,1240),fill=(76,66,68));d.rectangle((790,462,1040,1240),fill=(5,5,8));d.rectangle((850,462,1040,1240),fill=(116,104,104))
    for y in range(490,1210,38): d.rectangle((868,y,1022,y+20),fill=(96,86,88))
    d.ellipse((858,836,876,854),fill=(206,176,112))
    d.line((540,0,540,250),fill=(30,28,32),width=5);d.polygon([(480,300),(600,300),(566,246),(514,246)],fill=(64,62,70));d.ellipse((516,284,564,332),fill=(255,244,206))
    d.polygon([(0,1760),(1080,1720),(1080,1920),(0,1920)],fill=(58,62,86));d.polygon([(0,1760),(1080,1720),(1080,1744),(0,1786)],fill=(84,90,118))
    _c['b']=AC.A(AC.blur(im,1.1));return _c['b']
def lit_bed(k):
    R=bed();l=.16+1.0*AC.glow(540,700,620,820)+.25*AC.glow(540,1400,700,300)
    o=R*(.07*np.float32([.8,.95,1.3])+k*l*np.float32([1.08,1,.86]));o+=k*AC.glow(540,310,150,130)*np.float32([110,96,60]);return o
def scared(t): return AC.a_scared(t)
def film(T):
    z,tx,ty,dx,dy=1.02,540,960,0,0;g=1.
    if T<22:   # ------------------------------------------------ street
        fl1=1-.75*((T%2.7)<.07 or .15<(T%2.7)<.2);fl2=1-.8*((T%3.9)>3.75)
        if 18.9<T<19.5: fl1=fl2=.25+.75*(int(T*18)%2)
        img=lit_street(fl1,fl2);hx=60+350*min(1,T/5.0);walk=T<5.0
        hp=AC.a_walk(T) if walk else AC.mix(AC.a_walk(5.0),AC.a_stand(T-5),E((T-5)/.25))
        sx=hx;sp=hp
        if T>5.0:   # two more steps, on its own
            k=min(1,max(0,(T-5.75)/1.06));sx=410+185*k
            sp=AC.a_walk(5.0+(T-5.75)) if 5.75<T<6.81 else AC.mix(AC.a_walk(6.06),AC.a_stand(1),E((T-6.81)/.3)) if T>=6.81 else AC.mix(AC.a_walk(5.),AC.a_stand(0),E((T-5)/.25))
            if 6.2<T<10: hp=AC.a_look(T-6.2);hp['look']=.9;hp['head']=10*K(T,6.2,7)
        if T>10: hp=AC.a_stand(T);hp.update(eyes='wide',look=.7,head=8)
        if T>12.4: hp=AC.mix(hp,P(aL=(168,176),eyes='wide',look=.7,head=6),K(T,12.4,13.0))
        if T>14.9: w_=S(T,1.25);hp=AC.mix(hp,P(aL=(140+14*w_,168+20*w_),aR=(-140+14*w_,-168+20*w_),eyes='wide',mouth='open',look=.6),K(T,14.9,15.3))
        if T>18.2: hp=AC.mix(hp,AC.a_stand(T)|dict(eyes='wide',look=.7),K(T,18.2,18.7))
        if T>19.9: hp=AC.mix(hp,scared(T),K(T,19.9,20.2))
        turn=K(T,18.3,19.7);sz=.8;shear,ln=.24,.54
        if T>10: sp=dict(AC.a_stand(0),head=-34*turn,aL=(8,12),aR=(-8,-3))
        m=project(mask('shade',sp,sz),sx,1290,shear,ln);dark(img,m,.90)
        if T<5.6: cv2.ellipse(img,(int(hx),1293),(64,9),0,0,360,(16,15,18),-1,cv2.LINE_AA)
        img=np.ascontiguousarray(np.clip(img,0,255).astype(np.uint8));AC.draw(img,'hero',hp,hx,1290,sz,1,.72+.25*max(fl1,fl2)*.9);img=np.ascontiguousarray(img.astype(np.float32))
        if T>18.9:
            c=pt(-30*turn,.895*860*sz,sx,1290,shear,ln);eyes(img,c,21,12,K(T,19.35,19.75),.8)
        if T<5: z=1.03+.03*T/5;tx,ty=400,1300
        elif T<10: k=K(T,5.6,9);z=1.06+.13*k;tx,ty=560,1240
        elif T<18.3: k=(T-10)/8.3;z=1.10+.05*k;tx,ty=520,1400
        else: k=K(T,18.8,21.6);z=1.15+1.25*k;tx,ty=520+200*k,1400+205*k;dx=(540-720)*k+math.sin(T*47)*4*k;dy=(1010-1605)*k
    elif T<25.3:   # ------------------------------------------------ locking the door
        t=T-22
        if 'd' not in _c: _c['d']=AC.SETS['door']()
        img=_c['d']*1.15
        p=AC.a_back(t) if t<.0 else AC.mix(AC.a_walk(t),AC.a_reach(t-.6),K(t,.5,.9)) if t<2.3 else AC.mix(AC.a_reach(2),AC.a_look(t-2.3),E((t-2.3)/.3))
        x=420+90*K(t,0,.7);m=project(mask('shade',AC.a_stand(0),1.0),x-210,1236,0,-1,1,7);dark(img,m,.62)
        img=np.ascontiguousarray(np.clip(img,0,255).astype(np.uint8));AC.draw(img,'hero',p,x,1290,.8,1,.9);img=img.astype(np.float32);z=1.02+.07*t/3.3;tx,ty=690,880
        if t>2.5: c=(x-210+10,1236-.895*860);eyes(img:=np.ascontiguousarray(img),c,24,11,K(t,2.6,2.8)*(1-K(t,3.05,3.2)))
    elif T<48:   # ------------------------------------------------ bedroom
        fk=1.
        if T>35: q=(T-35);fk=1 if (q*1.37)%1>.22 else .25+.5*(int(T*23)%2)
        if 30.9<T<31.0 or 34.5<T<34.58: fk=.3
        if T>47.55: fk=0
        img=lit_bed(fk)
        hx=620;hp=AC.a_stand(T)|dict(eyes='wide',look=-.6);face=1
        if 27.9<T<31.2: hp=dict(hp,look=.9)
        if 31.9<T<35.2: hp=dict(hp,look=-.9,head=-4)
        if T>35.2: hp=scared(T);face=-1
        if T>38.5: k=K(T,38.5,46);hx=620+150*k;hp=AC.a_back(T) if T<45.6 else scared(T)
        down=K(T,37.2,40.0);out=K(T,39.8,46.8)
        # the shadow on the wall
        size=1.0
        if T<28.0: sp=AC.a_stand(0);sf=1
        elif T<31.45: sp=AC.mix(AC.a_stand(0),P(aL=(88,90)),K(T,28.0,28.9));sf=1
        elif T<31.9: sp=AC.mix(P(aL=(88,90)),AC.a_stand(0),K(T,31.45,31.9));sf=1
        elif T<35.3: sp=AC.mix(AC.a_stand(0),P(aL=(88,90)),K(T,31.9,32.7));sf=-1
        else: sp=AC.mix(P(aL=(88,90)),AC.a_stand(0),K(T,35.3,36.0));sf=-1 if T<36 else 1
        sx=430
        if T<36.6 or down<.999 and out<=0:
            if T>35.6:   # it leans off the wall before it falls
                j=math.sin(T*33)*6*K(T,35.8,37);sh=.10*K(T,35.9,37.2)*math.sin(T*3)
            else: j=sh=0
            ln=-(1-down) if down<1 else -.001
            m=project(mask('shade',sp,size,sf),sx+j,1240,sh,ln,1+.25*down,5+3*down)
            if T>36.4:   # lifting: a gap of light opens under its edge
                lift=K(T,36.4,37.6);m2=np.roll(m,(int(-14*lift),int(18*lift)),(0,1));img+= (np.clip(m-m2,0,1)*40*lift*fk)[...,None]
                m=m2
            dark(img,m,.80)
            if T>34.2:
                c=(sx+j+sh*.895*860+8,1240+ln*.895*860);eyes(img:=np.ascontiguousarray(img),c,26,12,K(T,35.9,36.2)*(1-.97*K(T,39.3,39.9)),max(.15,1-down))
        if out>0 or down>.9:   # crawling over the floor, no longer shaped like him
            o=max(.03,out);mo=K(T,40.6,42.6);rp=AC.a_reachout(1.8*K(T,40.5,44));rp['lean']=6+5*S(T,.7);rp['head']=14*S(T,.5)
            a=mask('shade',sp if mo<.02 else AC.mix(AC.a_stand(0),AC.a_reachout(1.8),mo),1.0) if mo<1 else 0;b_=mask('it',rp,1.0) if mo>0 else 0
            m=a*(1-mo)+b_*mo;sh,ln=.47*o,.30*o
            m=project(m,430,1246,sh,ln,1.1,2.5);img*=1;dark(img,m,.95)
            hc=(.895+.0)*860;ln_=math.radians(rp['lean'])*mo;c=pt(math.sin(ln_)*.45*860+10,hc,430,1246,sh,ln,1.1);eyes(img:=np.ascontiguousarray(img),c,27,13,K(T,41.8,42.2)*(1 if T%2.3>.1 else .1),.62)
        if T<37: cv2.ellipse(img:=np.ascontiguousarray(img),(hx,1334),(52,8),0,0,360,tuple(float(v) for v in np.float32([28,22,22])*fk),-1,cv2.LINE_AA)
        img=np.ascontiguousarray(np.clip(img,0,255).astype(np.uint8));AC.draw(img,'hero',hp,hx,1332,.62,face,.18+.78*fk);img=img.astype(np.float32)
        if T<28: z=1.03+.04*(T-25.3)/2.7
        elif T<31.45: z=1.07+.10*K(T,28.3,31);tx,ty=660,800
        elif T<35: z=1.07+.10*K(T,32.2,34.8);tx,ty=230,800
        elif T<40: z=1.06+.12*K(T,35,40);tx,ty=430,1000;dx=3*math.sin(T*41)
        else: z=1.18+.34*K(T,40,47.4);tx,ty=620+90*K(T,40,47),1290;dx=3*math.sin(T*41)*K(T,42,46)-130*K(T,42,47)
    else:   # ------------------------------------------------ the replacement
        on=0. if T<50.3 else .35 if T<50.38 else 0. if T<50.5 else 1.
        if 53.3<T<53.38 or 53.5<T<53.56: on=.2
        if 57.15<T<57.22 or 57.34<T<57.4 or 57.5<T<57.55: on=.06
        img=lit_bed(on);rise=K(T,53.6,55.6);gone=T>57.34
        u=max(0,T-57.75)/.62;lg=min(1,u)**2.2
        if rise>0:
            # it stands up behind him: a flat shadow first, then a thing
            p=dict(AC.a_loom(max(0,T-54.6)),mouth='grin' if gone else 'flat');tw=22 if (T*.9)%1.3<.06 and T>55.8 else 0;p['head']=p['head']*.5+tw;sz=1.36
            if not gone:
                m=project(mask('it',p,1.36),565,1262,0,-max(.01,rise),1,4*(1-rise)+1.6);dark(img,m,.97)
                c=(565+12,1262-.935*860*1.36*rise);eyes(img:=np.ascontiguousarray(img),c,38,20,K(T,55.7,55.95),.9)
            else:
                i8=np.ascontiguousarray(np.clip(img,0,255).astype(np.uint8));AC.draw(i8,'it',p,565,1262,sz,1,.95);img=i8.astype(np.float32)
        # no shadow under him, and he does not move
        img=np.ascontiguousarray(np.clip(img,0,255).astype(np.uint8));still=P(lean=0,aL=(5,6),aR=(-5,-4),lL=(4,3),lR=(-4,-5),eyes='open' if T<51.2 else 'open',look=0,mouth='flat')
        AC.draw(img,'copy' if gone else 'hero',still,540,1350,.64,1,.05+.92*on);img=img.astype(np.float32)
        if T<53.4: z=1.30-.10*K(T,50.5,53.4);tx,ty=540,1300
        else: k=K(T,53.4,55.6);z=1.20-.18*k+1.9*lg;tx,ty=540+30*lg,1300*(1-k)+190*k;dx=-25*lg+math.sin(T*90)*14*lg;dy=(840-190)*lg+math.sin(T*71)*14*lg
        if gone and T>57.6: img*=1+.25*lg
        if T>58.5: img*=0
        if T<50.3: img*=.55
    M=np.float32([[z,0,(1-z)*tx+dx],[0,z,(1-z)*ty+dy]])
    return cv2.warpAffine(img.astype(np.float32),M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)*(1-.5*np.clip(np.hypot((xx-540)/900,(yy-900)/1250)-.35,0,1)[...,None])
SC=dict(shadowfilm=lambda b:lambda t,dur:film(b['_t0']+t))
if __name__=='__main__':
    import sys
    G=[float(v) for v in sys.argv[2:]];o=Image.new('RGB',(9*214,380*((len(G)+8)//9)))
    for i,t in enumerate(G):
        o.paste(Image.fromarray(np.clip(film(t),0,255).astype(np.uint8)).resize((212,377)),(i%9*214,i//9*380));ImageDraw.Draw(o).text((i%9*214+4,i//9*380+3),str(t),fill='yellow')
    o.save(sys.argv[1])
