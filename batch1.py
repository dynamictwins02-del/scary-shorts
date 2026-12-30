"""Writes the stories of batch 1 into stories/ and batch1.json (titles and descriptions)."""
import json
MIR=[580,420,940,880];GAP=[680,420,850,1240];WIN=[325,445,755,1015];LIFT=[250,340,830,1240];CUR=[420,348,1050,1110]
T=lambda v:v.replace('e','end',1) if isinstance(v,str) else v
def A(who,do,x,y=0,s=.8,f=1,then='',**k):
    c=dict(who={'h':'hero','f':'friend','o':'other','i':'it','c':'copy','s':'shade'}[who],do=do,x=x,y=y,size=s,face=f)
    if then: c['then']=[[T(t) if t[0]=='e' else float(t),a] for a,t in(z.split('@') for z in then.split())]
    for a,b in k.items(): c[{'to':'to_x','ts':'to_size','fr':'from','un':'until','en':'enter','ex':'exit','ty':'to_y'}.get(a,a)]=T(b)
    return c
def B(set,say,*cast,g=.35,**k):
    b=dict(set=set,say=say,cast=list(cast),gap=g)
    if 'm' in k: b['msgs']=[[('me' if z[0]=='>' else 'typing' if z=='...' else 'them'),'' if z=='...' else z.lstrip('>')] for z in k.pop('m')]
    if 'fx' in k: b['sfx']=[[a,T(t) if t[0]=='e' else float(t)] for a,t in(z.split('@') for z in k.pop('fx').split())]
    if 'L' in k: b['labels']=[dict(text=t,x=x,y=y,size=s,at=T(at),color=c) for t,x,y,s,at,c in k.pop('L')]
    for q in('blackout','still','pop'):
        if q in k: k[q]=T(k[q])
    if 'v' in k: k['voice']=k.pop('v')
    b.update(k);return b
W=[235,232,220];RED=[235,70,60]
Lb=lambda t,x,y,s=70,at=0,c=W:(t,x,y,s,at,c)
S=[]
def story(slug,title,teaser,voice,*beats,speed=1.0): S.append((slug,title,teaser,voice,speed,list(beats)))
H,F,M,G,E,N='af_heart','af_bella','am_michael','bm_george','bf_emma','am_fenrir'
BED=dict(y=-205,s=.62)

story('someone-is-in-your-house','My thermostat says 2 people are home. I live alone.','My smart thermostat counts who is home.',M,
B('living',"My thermostat app shows how many people are home. Tonight, it said two.",A('h','phone',540),m=["People home: 2"],pop=2.2,fx='buzz@2.2'),
B('living',"I live alone.",A('h','look',540,then='scared@e-0.2'),g=.6,light='dim'),
B('closet',"I checked every closet. Every lock. Under every bed.",A('h','creep',120,to=480),fx='steps@0.1'),
B('living',"Then the number changed. People home. One.",A('h','phone',430),m=["People home: 1"],pop=1.4,fx='buzz@1.4'),
B('living',"I was so relieved. It had left.",A('h','stand',430),g=.5),
B('street',"I texted my sister about it, while I took out the trash.",A('h','walk',850,f=-1,to=600,un='e',then='phone@e-0.6'),g=.3),
B('street',"And then I realized. I'm outside.",A('h','phone',600,f=-1,then='scared@e-0.3'),fx='heart@e-0.6',g=1.1),
B('building',"So who's the one?",A('i','loom',540,-120,.8,clip=WIN),fx='sting@e+0.2',g=2.0,blackout='e+1.7',still='e+1.2'))

story('never-enter-the-elevator-alone','Hospital janitors have a rule about elevator B','The weight sensor knows how many people are inside.',G,
B('hall',"I clean a hospital at night. Rule one. Never ride the elevator alone.",A('h','walk',420,90,to=560)),
B('elevator',"It isn't haunted, they said. It's just that the scale is never wrong.",A('h','stand',400),L=[Lb('1',540,258,60,0,RED)]),
B('elevator',"The screen counts passengers. With me, it reads one.",A('h','look',400),L=[Lb('1',540,258,60,0,RED)]),
B('elevator',"Last night, between floors, it read four.",A('h','stand',400,then='scared@e-0.2'),L=[Lb('4',540,258,60,'e-0.6',RED)],fx='heart@e-0.4',g=1.0),
B('elevator',"Then seven.",A('h','crouch',400),L=[Lb('7',540,258,60,0,RED)],light='flicker',g=.7),
B('elevator',"Then it said, maximum capacity.",A('h','scared',420),L=[Lb('FULL',540,258,56,.6,RED)],light='flicker',g=.6),
B('elevator',"And I felt them all, breathe out.",A('i','loom',170,-20,1.0),A('i','loom',930,-20,1.0,-1),A('i','loom',700,-40,.95,-1),A('h','scared',470),L=[Lb('FULL',540,258,56,0,RED)],light='dim',fx='wind@e-0.8 sting@e+0.4',g=1.9,blackout='e+1.6',still='e+0.8'))

story('your-closet-just-moved','My closet moves one inch closer every night','I started measuring my closet.',E,
B('closet',"My landlord sent me the listing photos. In his, my closet is on the far wall.",A('h','phone',330)),
B('closet',"In my room, it's right beside the bed.",A('h','look',330,f=-1)),
B('closet',"So I started measuring. Every morning, it was one inch closer.",A('h','reach',400)),
B('closet',"I pushed it back. It was warm.",A('h','reach',470,then='back@1.2 scared@e'),g=.7),
B('dorm',"Last night I set an alarm for every hour.",A('h','sleep',380,**BED),light='dim'),
B('dorm',"At four, I woke up, and it was gone. Just an empty wall.",A('h','situp',380,**BED),light='dim',g=.6),
B('black',"I reached for the lamp. And I felt coats.",A('h','reach',400,lit=.4,then='scared@e-0.1'),fx='creak@e+0.2 bang@e+1.3',g=1.9,still='e+0.5'))

story('the-security-camera-is-watching-you','My pet camera keeps turning to look at a blank wall','I bought a pet camera to watch my cat.',F,
B('desk',"I bought a pet camera, so I could watch my cat from work.",A('h','type',410)),
B('living',"I turned it left. It turned itself back.",A('s','stand',0,s=.01),cctv='PET CAM',cam='shake'),
B('desk',"It kept staring at the same blank wall. So I turned on the microphone, and said hello.",A('h','type',410)),
B('living',"My cat looked up. Not at the camera.",A('s','stand',0,s=.01),cctv='PET CAM',g=.4),
B('living',"Above it.",A('i','reachout',870,-230,.7,-1),cctv='PET CAM',light='flicker',fx='static@0.0',g=.8),
B('desk',"Then the app sent me a notification.",A('h','phone',410),m=["2 people are viewing this camera"],pop=.8,fx='buzz@0.8',g=.9),
B('living',"One was me. The other was already in the room.",A('i','walk',900,0,.9,-1,to=600,ts=1.35,un='e+1',then='loom@e+0.8'),cctv='PET CAM',fx='sting@e+0.6',g=1.8,blackout='e+1.5',still='e+0.9'))

story('never-answer-your-own-voice','Fire lookouts are told never to answer this radio call','It is your own voice on the radio.',M,
B('woods',"I work in a fire lookout. Alone. Forty miles from anyone.",A('h','stand',430)),
B('desk',"Every night at two, the radio clicks on. And I hear my own voice.",A('h','type',410),fx='static@1.9'),
B('desk',"Hello? Is anyone there?",A('h','scared',410),fx='static@0.0',light='dim'),
B('desk',"The logbook only has one rule, on every page. Don't answer yourself.",A('h','look',410)),
B('desk',"But on night sixty, I was so lonely, I answered.",A('h','talk',410),g=.5),
B('desk',"It said, finally. Now it's your turn to ask.",A('c','type',410,then='look@e-0.3'),light='flicker',fx='static@0.0',g=.7),
B('woods',"That was nine years ago.",A('h','stand',540,s=.8,ts=.55),light='dim',cam='pull',g=.7),
B('black',"Hello? Is anyone there?",A('h','talk',540,-100,.8,lit=.55),fx='static@0.0 static@e+0.5',g=1.3,blackout='e+1.0'))

story('dont-look-behind-the-shower-curtain','I clean rental houses. One has a strange note.','The host left one instruction about the bathroom.',H,
B('aptdoor',"I clean vacation rentals. One house comes with a note.",A('h','walk',150,to=430)),
B('shower',"Do not open the shower curtain. Just spray, and leave.",A('h','phone',230),L=[Lb('DO NOT OPEN',740,700,58,.2,[120,30,30])]),
B('shower',"Today, there was a shadow behind it.",A('s','stand',740,-150,.82,clip=CUR),A('h','scared',230),fx='heart@0.8'),
B('shower',"I said sorry, and turned to go. It whispered. Are you the new cleaner?",A('s','talk',740,-150,.82,-1,clip=CUR),A('h','look',230,f=-1)),
B('shower',"I said yes.",A('s','stand',740,-150,.82,-1,clip=CUR),A('h','talk',240),g=.6),
B('shower',"She said, then don't look. Just run. I looked.",A('s','point',740,-150,.82,-1,clip=CUR),A('h','scared',230,then='reach@e-0.5'),g=.4),
B('shower',"It was behind her.",A('s','loom',880,-150,.88,-1,clip=CUR),A('s','scared',640,-150,.68,-1,clip=CUR),A('h','scared',220),light='flicker',fx='sting@e-0.2 bang@e+1.3',g=1.7,blackout='e+1.3',still='e+0.7'),speed=.97)

story('the-last-bus','The campus shuttle driver asked if my friend was getting off too','I was the only one on the bus.',M,
B('bus',"The last campus shuttle leaves at one fifteen. I'm always the only rider.",A('h','sit',430)),
B('bus',"Tonight the driver asked me, is your friend getting off too?",A('h','sit',430,then='look@e-0.8')),
B('bus',"I said, what friend?",A('h','talk',430),g=.5),
B('bus',"He checked his mirror. He stopped smiling. He said, get off. Now.",A('i','sit',160,s=.85,en='e-1.6'),A('h','sit',430),light='flicker',fx='heart@e-1.4'),
B('street',"So I ran. I watched it drive away, with every seat empty.",A('h','run',300,to=620,un=1.4,then='look@1.4'),fx='steps@0.0'),
B('street',"And right beside me, someone sighed.",A('h','stand',620),A('i','stand',380,s=.95,en='e-0.2'),g=.5),
B('street',"I hate that driver.",A('i','loom',400,s=1.05),A('h','scared',680),v=G,fx='sting@0.0',g=1.4,blackout='e+1.1',still='e+0.5'))

story('the-night-guard','I guard 412 mannequins. Tonight I counted 411.','The night guard counts the mannequins every hour.',G,
B('guard',"I guard a mannequin warehouse. Four hundred and twelve of them.",A('h','type',410),L=[Lb('412',780,390,64)]),
B('garage',"Every hour, I count. Four hundred and twelve. Four hundred and twelve.",A('s','stand',660,-90,.62),A('s','stand',800,-90,.62),A('s','stand',940,-90,.62),A('h','walk',150,to=400)),
B('garage',"At three a.m., four hundred and eleven.",A('s','stand',660,-90,.62),A('s','stand',940,-90,.62),A('h','look',400,then='scared@e-0.2'),L=[Lb('411',540,340,90,'e-0.6',RED)],g=.6),
B('guard',"I radioed my boss. One's missing, I said.",A('h','talk',410),fx='static@0.0'),
B('guard',"He went quiet. Then he said. Missing? We only own four hundred.",A('h','scared',410),fx='static@0.0 heart@e-0.8',g=.9),
B('garage',"So I turned off my flashlight. And stood very still.",A('s','stand',660,-90,.62),A('s','stand',800,-90,.62),A('s','stand',940,-90,.62),A('h','stand',400),light='dim',g=.4),
B('garage',"So did they.",A('i','stand',900,-40,.85,-1),A('i','stand',720,-20,.92,-1),A('i','stand',180,-20,.92),A('h','scared',430),light='dim',fx='sting@e+0.1',g=1.7,blackout='e+1.4',still='e+0.7'))

story('the-babysitter','The baby monitor has a second channel','Channel one was the nursery.',F,
B('living',"I was babysitting for a new family. The baby monitor had two channels.",A('h','sit',480)),
B('dorm',"Channel one was the nursery. Fast asleep.",A('o','sleep',330,-205,.36),cctv='CH 1'),
B('living',"I got bored. I switched to channel two.",A('h','phone',480),fx='static@e-0.3'),
B('living',"It was another babysitter, on another couch, watching a monitor.",A('h','phone',480),cctv='CH 2',cam='still'),
B('living',"I laughed, and I waved. She waved too.",A('h','wave',480,then='stand@e+0.2'),cctv='CH 2',cam='still',g=.7),
B('living',"Then she kept waving.",A('h','scared',480),g=.6),
B('living',"I wasn't waving anymore.",A('c','wave',480,ts=1.25),cctv='CH 2',cam='still',fx='sting@e-0.1',g=1.7,blackout='e+1.4',still='e+0.6'))

story('the-empty-classroom','I erase the same chalkboard every night in a locked classroom','Room 214 has been closed for years.',E,
B('hall',"I'm a school janitor. Room two fourteen has been locked since before I started.",A('h','walk',430,90,to=560)),
B('classroom',"But every night, the board is full of names. Same handwriting.",A('h','look',230),L=[Lb('Anna\nPeter\nRuth',400,560,64),Lb('Tom\nElla\nJune',690,560,64)]),
B('classroom',"So every night, I wipe it clean.",A('h','wave',430),g=.4),
B('classroom',"Last night there was only one sentence.",A('h','scared',230),L=[Lb('please stop\nerasing us',540,560,78,.7)],fx='creak@0.6',g=1.3),
B('classroom',"I put down the sponge. I said I was sorry. I locked the door.",A('h','back',600,to=240),L=[Lb('please stop\nerasing us',540,560,78)]),
B('classroom',"Tonight the names were back. With one more at the bottom.",A('h','look',230),L=[Lb('Anna\nPeter\nRuth',400,540,64),Lb('Tom\nElla\nJune',690,540,64)],g=.4),
B('classroom',"And the ink on my name tag was gone.",A('h','scared',300),A('s','stand',700,s=.6),A('s','stand',860,s=.6),L=[Lb('Anna\nPeter\nRuth',400,510,64),Lb('Tom\nElla\nJune',690,510,64),Lb('ME',545,700,84,'e-0.3',RED)],light='flicker',fx='sting@e-0.2',g=1.7,blackout='e+1.4',still='e+0.9'))

mir=lambda do,**k:A('c' if k.pop('c',0) else 'h',do,770,-70,.8,-1,clip=MIR,**k)
story('your-reflection-is-delayed','I edit videos, so I noticed my reflection has lag','My reflection is four frames late.',M,
B('desk',"I edit videos for a living. So I notice lag.",A('h','type',410)),
B('bathroom',"My reflection was four frames late.",mir('stand'),A('h','look',330,then='stand@1.5')),
B('bathroom',"By Friday, it was two whole seconds. I'd wave. Wait. Then it would wave.",mir('stand',then='wave@3.4'),A('h','wave',330,then='stand@3.0'),g=.5),
B('bathroom',"On Sunday I waved, and it just watched me.",mir('stand',c=1),A('h','wave',330,then='scared@e-0.2'),fx='heart@e-0.6',g=.8),
B('bathroom',"This morning, there was no lag at all.",mir('stand',c=1),A('h','stand',330),g=.5),
B('bathroom',"It raised its hand first.",mir('wave',c=1),A('h','stand',330),g=.7),
B('bathroom',"And mine followed.",mir('wave',c=1),A('h','wave',330),light='flicker',fx='sting@e-0.2',g=1.7,blackout='e+1.4',still='e+0.7'))

story('you-keep-waking-up-at-333','A sleep study filmed me at 3:33 a.m.','I joined a sleep study to find out why I wake up.',H,
B('dorm',"I kept waking up at three thirty three. So I joined a sleep study.",A('h','situp',380,**BED),L=[Lb('3:33',540,260,120,1.2,RED)]),
B('hall',"After a week, the nurse said, you've never woken up. Not once.",A('f','talk',640,90,f=-1),A('h','stand',400,90)),
B('dorm',"She showed me the tape. I sleep right through.",A('h','sleep',380,**BED),cctv='BED 4  03:32'),
B('dorm',"But at three thirty three, someone sits up. Out of me.",A('h','sleep',380,**BED),A('i','situp',380,-205,.62,en='e-0.9'),cctv='BED 4  03:33',fx='static@e-1.0',g=.8),
B('dorm',"It walks to the camera. It fixes its hair. It practices my smile.",A('h','sleep',380,**BED),A('i','walk',560,0,.7,ts=1.2,to=660,un='e',then='loom@1.8'),cctv='BED 4  03:33'),
B('hall',"I looked up at the nurse. She'd stepped back.",A('f','back',600,90,f=-1,to=720),A('h','look',400,90,then='stand@.8')),
B('hall',"She asked, which one am I talking to?",A('f','scared',760,90,f=-1),A('c','stand',400,90,ts=.95),light='flicker',fx='sting@e-0.1',g=1.7,blackout='e+1.4',still='e+0.7'))

story('your-shadow-is-missing','I count my shadows on the walk home. Tonight there were 2.','There are eleven street lights on my way home.',N,
B('street',"There are eleven street lights between my job and my house.",A('h','walk',150,to=420)),
B('street',"Under every one, my shadow catches up with me. I count them. It's a habit.",A('s','stand',300,30,.7),A('h','walk',420,to=520)),
B('street',"Under the sixth, I didn't have one.",A('h','look',470,then='scared@e-0.1'),g=.7),
B('street',"Seventh. Nothing. Eighth. Nothing.",A('h','run',250,to=650),fx='steps@0.0'),
B('street',"Ninth. It was back.",A('s','stand',330,20,.85),A('h','stand',500),g=.5),
B('street',"I was so happy to see it, that I didn't check the shape.",A('s','loom',300,10,1.05),A('h','stand',520),fx='heart@1.0',g=.5),
B('street',"I don't have fingers that long.",A('i','reachout',290,0,1.2),A('h','scared',560),light='dim',fx='sting@e-0.2',g=1.7,blackout='e+1.4',still='e+0.8'))

story('a-text-from-tomorrow','I got a text from my own number, dated tomorrow','The warning came from me.',F,
B('lobby',"I got a text from my own number. It was dated tomorrow.",A('h','phone',500,-30),fx='buzz@0.2',m=["don't take the stairs"],pop=2.2,g=.5),
B('stairs',"Don't take the stairs. So I didn't.",A('h','look',230),light='dim'),
B('elevator',"I got in the elevator instead. And my phone buzzed again.",A('h','phone',400),fx='buzz@e-0.5'),
B('elevator',"Also me. Also tomorrow.",A('h','phone',400),m=["don't listen to that","it has my phone"],pop=.9,g=.9),
B('elevator',"I pressed every button. The elevator kept going down.",A('h','reach',700),light='flicker',L=[Lb('-9',540,258,60,1.2,RED)]),
B('elevatoropen',"The doors opened. One last text.",A('h','scared',300),fx='creak@0.0',g=.5),
B('elevatoropen',"See you yesterday.",A('i','loom',560,-60,.8,-1,ts=1.0,clip=LIFT),A('h','scared',280),m=["see you yesterday"],pop=.1,fx='buzz@0.0 sting@e',g=1.7,blackout='e+1.4',still='e+0.7'))

story('the-last-person-awake','One viewer never leaves my 24-hour study stream','They are always awake when I am.',H,
B('desk',"I run a late night study stream. By four a.m., there's always one viewer left.",A('h','type',410),L=[Lb('1 watching',790,330,48,0,RED)]),
B('desk',"Same name. Every night. So tonight I asked. Why are you always awake?",A('h','talk',410),m=[">why are you always awake?"],pop=2.6),
B('desk',"They wrote back. I'm not. I'm asleep.",A('h','type',410),m=[">why are you always awake?","i'm not. i'm asleep"],pop=.6,fx='buzz@0.6',g=.8),
B('desk',"I laughed. I asked, then how are you typing?",A('h','type',410)),
B('desk',"You're my dream. Please don't log off.",A('h','look',410,then='scared@e'),m=["you're my dream","please don't log off"],pop=1.2,light='dim',fx='heart@e-0.6',g=.8),
B('desk',"I tried to remember yesterday. I couldn't. I tried to remember my mom's name.",A('h','scared',410),cam='shake',g=.7),
B('desk',"Then they typed. Oh no. My alarm.",A('h','scared',410),m=["oh no","my alarm"],pop=1.5,light='flicker',fx='buzz@e+0.2',g=1.5,blackout='e+0.8',still='e+0.3'))

story('your-camera-caught-something','My trail camera took 5 photos. The last one was inside.','I put a trail camera out for deer.',N,
B('woods',"I put up a trail camera behind my cabin. For deer.",A('h','reach',470)),
B('woods',"Photo one. Trees. Photo two. Trees.",A('s','stand',0,s=.01),cctv='PHOTO 2',cam='still'),
B('woods',"Photo three. Something tall. Facing away.",A('s','stand',620,-60,1.0),cctv='PHOTO 3',cam='still',g=.6),
B('woods',"Photo four. It had found the camera.",A('i','loom',560,60,1.45),cctv='PHOTO 4',cam='still',fx='sting@0.4',g=.9),
B('dorm',"Photo five was me. In bed. Asleep.",A('h','sleep',380,**BED),cctv='PHOTO 5',cam='still',fx='static@0.0',g=.6),
B('living',"I checked the time stamp. Eleven forty, tonight.",A('h','phone',480),L=[Lb('11:40 PM',540,260,90,1.4,RED)],g=.5),
B('living',"It's only nine.",A('i','stand',190,s=1.0,en='e+0.5'),A('h','phone',520,then='scared@e+0.1'),light='dim',fx='sting@e+0.5',g=1.9,blackout='e+1.6',still='e+1.0'))

story('the-man-in-apartment-0','I deliver food to apartment 0. It always orders for one.','The best tipper on my route lives in apartment 0.',M,
B('street',"I deliver food at night. My best tipper lives in apartment zero.",A('h','walk',250,to=600)),
B('aptdoor',"There isn't supposed to be an apartment zero. But there's the door.",A('h','stand',360),L=[Lb('0',760,580,110)]),
B('aptdoor',"Same order every night. One soup. Leave it, and don't knock.",A('h','crouch',430),L=[Lb('0',760,580,110)],m=["leave it. don't knock"],pop=1.4),
B('aptdoor',"Tonight, the order was for two.",A('h','phone',400),L=[Lb('0',760,580,110)],m=["2 soups"],pop=.6,fx='buzz@0.6',g=.6),
B('aptdoor',"I was glad. I figured he'd finally made a friend.",A('h','talk',400),L=[Lb('0',760,580,110)]),
B('aptdoor',"Then I read the note.",A('h','phone',400,then='scared@e+0.9'),L=[Lb('0',760,580,110)],m=["come in. yours is getting cold"],pop='e',fx='heart@e+0.3',g=1.9),
B('hall',"There were no other doors in the hallway anymore.",A('i','loom',540,-60,.75,ts=1.0),A('h','scared',330,90,.8),light='flicker',fx='sting@e-0.2',g=1.7,blackout='e+1.4',still='e+0.7'))

story('the-voice-in-your-head','My earbuds read me a text I never got','My earbuds read my messages out loud.',E,
B('bus',"My earbuds read my texts to me, on the ride home.",A('h','sit',430)),
B('bus',"Message from Mom. Buy milk.",A('h','sit',430),m=["buy milk"],pop=.5,v=G,fx='buzz@0.0'),
B('bus',"Message from unknown. Don't get off at your stop.",A('h','sit',430,then='look@e-0.3'),v=G,g=.6),
B('bus',"I checked my phone. There was no message.",A('h','phone',430),g=.5),
B('bus',"So I took the earbuds out.",A('h','sit',430),g=.7),
B('bus',"Good. Now we don't need those.",A('h','scared',430),light='flicker',v=G,fx='heart@e-0.2',g=1.2),
B('bus',"Everyone on the bus was looking at me. Every mouth was moving.",A('i','sit',160,s=.85),A('i','sit',700,s=.85,f=-1),A('i','sit',950,s=.85,f=-1),A('h','scared',430),light='dim',fx='sting@e-0.5',g=1.5,blackout='e+1.2',still='e+0.5'))

story('someone-is-watching-you-sleep','My snoring app recorded 42 clips. I listened to all of them.','It only records when it hears a sound.',M,
B('dorm',"I have an app that records me when I snore. Last night, forty two clips.",A('h','sleep',380,**BED),L=[Lb('42 clips',760,820,56,2.6)]),
B('desk',"Clip one. Me, snoring. Clip two. Me, snoring.",A('h','type',410)),
B('desk',"Clip nine. Someone else, saying. Shhh.",A('h','type',410,then='scared@e'),fx='static@0.6',g=.8),
B('dorm',"Clip twenty. Humming. Right next to the phone.",A('h','sleep',380,**BED),A('i','loom',760,s=1.0,f=-1),light='dim',g=.6),
B('dorm',"Clip forty one. A whisper. He's going to wake up soon.",A('h','sleep',380,**BED),A('i','crouch',720,s=1.0,f=-1),light='dim',g=.5),
B('dorm',"Clip forty two was my own voice, saying good morning.",A('h','situp',380,**BED),g=.5),
B('desk',"Then I heard it answer.",A('h','scared',410),A('i','loom',150,s=1.1,en='e+0.2'),light='dim',fx='sting@e+0.3',g=1.9,blackout='e+1.6',still='e+0.9'))

story('you-werent-alone-in-your-room','My robot vacuum mapped my bedroom. It marked 4 feet.','It draws a map of everything it bumps into.',F,
B('living',"My robot vacuum makes a map of everything it bumps into.",A('h','sit',480)),
B('desk',"Bed. Desk. Chair. And two small ovals, by the wall.",A('h','phone',420),L=[Lb('0 0',250,860,90,2.2,RED)]),
B('closet',"I checked. There's nothing by the wall.",A('h','look',360),g=.5),
B('desk',"The map updates every night. Every night, the ovals were closer to the bed.",A('h','phone',420),L=[Lb('0 0',250,860,90,0,RED)]),
B('desk',"It took me a week to see it. They're feet.",A('h','phone',420,then='scared@e-0.1'),fx='heart@e-0.5',g=1.0),
B('dorm',"This morning there were four, beside the bed.",A('h','sit',470),L=[Lb('0 0  0 0',540,1400,1,0,RED)],g=.5),
B('dorm',"Two of them were mine.",A('i','sit',250,s=.9),A('h','scared',760,20,.9),light='dim',fx='sting@e-0.1',g=1.7,blackout='e+1.4',still='e+0.7'))

story('never-check-camera-13','We have 12 cameras. Never check camera 13.','The storage unit night shift has one rule.',G,
B('guard',"I watch the cameras at a storage facility. There are twelve.",A('h','type',410)),
B('guard',"The training sheet has one rule. Never check camera thirteen.",A('h','look',410),L=[Lb('NEVER CHECK 13',620,330,50,1.6,RED)]),
B('guard',"At two a.m., it turned itself on.",A('h','scared',410),fx='static@e-0.6',g=.5),
B('guard',"It showed this room. My desk. My chair. Empty.",A('s','stand',0,s=.01),cctv='CAM 13',cam='still',g=.6),
B('guard',"But I was sitting in it.",A('h','sit',410),g=.6),
B('guard',"On the screen, someone walked in, wearing my uniform.",A('c','walk',60,to=380,un='e'),cctv='CAM 13',cam='still'),
B('guard',"He sat down. And I felt the chair sink.",A('i','sit',330,s=1.2,en='e-0.5'),A('h','sit',430,then='scared@e-0.4'),light='flicker',fx='creak@e-0.5 sting@e+0.3',g=1.8,blackout='e+1.5',still='e+0.8'))

kid=lambda x,do='stand',w='o',s=.46:A(w,do,x,-60,s)
story('never-count-the-children-after-midnight','Camp counselors never count the kids after midnight','There are twelve kids in my cabin.',H,
B('woods',"I'm a camp counselor. There are twelve kids in my cabin.",A('h','walk',200,to=400)),
B('dorm',"The old counselors have a rule. Never count them after midnight.",A('h','stand',830,20),A('o','sleep',330,-205,.36)),
B('living',"Last night, I counted. Thirteen.",kid(120),kid(300,w='f'),kid(690),A('h','point',500,30),L=[Lb('13',540,260,120,'e-0.5',RED)],g=.7),
B('living',"So I whispered. If you don't belong here, raise your hand.",kid(120),kid(300,w='f'),kid(690),A('h','talk',500,30),light='dim',g=.7),
B('living',"Twelve hands went up.",kid(120,'wave'),kid(300,'wave','f'),kid(690,'wave'),kid(880,'stand','f'),A('h','scared',500,30),light='dim',fx='sting@e-0.3',g=1.3),
B('living',"And the last kid whispered. Can you please take me home?",kid(120,'wave','i'),kid(300,'wave','i'),kid(690,'wave','i'),kid(880,'scared','f'),A('h','scared',500,30),light='flicker',fx='heart@e-0.2',g=1.9,blackout='e+1.6',still='e+0.6'))

story('never-answer-the-hotel-phone-after-2-am','Never answer the front desk phone after 2 a.m.','Room 309 keeps calling. We have two floors.',M,
B('lobby',"I work the night desk at a hotel. Never answer the phone after two a.m.",A('h','stand',520,-30)),
B('lobby',"It's always the same room. Three oh nine.",A('h','look',520,-30),L=[Lb('309',540,330,100,'e-0.7',RED)],fx='buzz@0.0'),
B('lobby',"We only have two floors.",A('h','stand',520,-30),g=.7),
B('lobby',"Last night I was new, and I was bored. I picked up.",A('h','phone',620,-30),fx='buzz@0.2'),
B('lobby',"A man said. Hi, this is the front desk. We've had complaints about the screaming.",A('h','phone',620,-30),fx='static@0.4'),
B('lobby',"I said, sir, nobody's screaming.",A('h','talk',620,-30),g=.6),
B('lobby',"He said, sorry. I'm early.",A('i','loom',300,-30,1.1,en='e-0.3'),A('h','phone',640,-30,then='scared@e'),light='flicker',fx='sting@e+0.1',g=1.7,blackout='e+1.4',still='e+0.8'))

story('never-look-through-your-neighbors-window','I looked in my neighbor\'s window and saw my apartment','Her curtains had never been open before.',E,
B('dorm',"My neighbor's window faces mine. In two years, her curtains have never been open.",A('h','stand',620)),
B('building',"Tonight, they were.",A('s','stand',0,s=.01),g=.6),
B('building',"I shouldn't have looked. It was the same couch. The same lamp. The same crooked picture.",A('s','stand',0,s=.01)),
B('building',"It was my apartment. And I was in it, looking out.",A('h','stand',540,-120,.8,clip=WIN),fx='heart@1.0',g=.6),
B('building',"I waved. She didn't wave back.",A('h','stand',540,-120,.8,clip=WIN),g=.5),
B('building',"She pointed. Behind me.",A('h','point',470,-120,.8,clip=WIN),g=.8),
B('building',"And then I saw what was behind her.",A('i','loom',640,-120,.82,-1,clip=WIN),A('h','point',440,-120,.8,clip=WIN),fx='sting@e-0.2',g=1.7,blackout='e+1.4',still='e+0.7'))

story('if-you-hear-footsteps-matching-yours','Nurses learn this rule before they use the tunnel','If you hear footsteps matching yours, stop walking.',F,
B('hall',"There's a tunnel under our hospital. Every new nurse learns one rule.",A('f','walk',430,90,to=560)),
B('hall',"If you hear footsteps matching yours, stop walking.",A('f','walk',540,90,then='stand@e-0.3'),fx='steps@0.2'),
B('hall',"If they stop too, you're fine. That's just an echo.",A('f','look',540,90),g=.4),
B('hall',"If they take one more step, don't turn around.",A('f','stand',540,90),fx='step@e+0.4',g=1.1),
B('hall',"Last night, I stopped. They stopped. I was so relieved, I laughed.",A('f','walk',540,90,then='stand@1.2')),
B('hall',"And my echo laughed.",A('f','stand',540,90,then='scared@e'),g=.9),
B('hall',"It laughed first.",A('i','loom',400,40,.95),A('f','scared',620,100),light='flicker',fx='sting@e-0.1',g=1.7,blackout='e+1.4',still='e+0.7'))

drv=lambda do='drive',w='h',**k:A(w,do,620,-95,.62,**k)
bk=lambda do='sit',w='f',**k:A(w,do,385,-95,.66,**k)
story('never-sit-in-the-empty-front-seat','I drive rideshare at night. Nobody sits up front.','It is the only rule in my car.',N,
B('car',"I drive rideshare at night. I only have one rule. Nobody sits up front.",drv()),
B('car',"People think I'm rude. I'm not. That seat is taken.",bk(),drv()),
B('car',"Every night at three, the seatbelt light comes on. For the empty seat.",drv(),L=[Lb('FASTEN SEATBELT',540,330,58,1.6,RED)],fx='buzz@1.6'),
B('car',"So I buckle it. The light goes off. We drive.",drv('drive'),g=.4),
B('car',"Last night a passenger got in the front, before I could stop her.",drv(),A('f','sit',745,-95,.6,-1),g=.4),
B('car',"The light came on again. For the back seat.",drv('look'),L=[Lb('FASTEN SEATBELT',540,330,58,.4,RED)],fx='buzz@0.4',g=.8),
B('car',"It said, thank you. I couldn't see your face from up there.",A('i','loom',385,-45,.66,clip=[0,0,1080,1130]),drv('scared'),light='flicker',fx='sting@e-0.2',g=1.7,blackout='e+1.4',still='e+0.7'))

story('if-someone-answers-attendance-twice','A substitute teacher\'s note: if someone answers twice, leave','The regular teacher left one instruction.',G,
B('classroom',"I'm a substitute teacher. The note on the desk had one line.",A('h','phone',300)),
B('classroom',"If someone answers attendance twice, leave.",A('h','look',300),L=[Lb('IF SOMEONE\nANSWERS TWICE\nLEAVE',540,560,74,.3)],g=.5),
B('classroom',"I thought it was a prank. Adams? Here. Baker? Here.",A('h','talk',300),kid(600),kid(760,w='f'),kid(920)),
B('classroom',"Miller? Here.",A('h','talk',300),kid(600),kid(760,'wave','f'),kid(920),g=.5),
B('classroom',"Here.",A('h','scared',300),kid(600),kid(760,'look','f'),kid(920,'look'),v=E,light='dim',g=1.0),
B('hall',"I closed the book. I picked up my bag. I walked out.",A('h','walk',540,90),fx='steps@0.2'),
B('hall',"Down the hall, the principal called my name. And I said, here.",A('h','talk',540,90,then='stand@e'),g=.8),
B('hall',"So did something behind me.",A('i','loom',400,40,.98),A('h','scared',640,100),light='flicker',fx='sting@e-0.1',g=1.7,blackout='e+1.4',still='e+0.7'))

story('never-open-the-door-at-1111','RAs tell every freshman: don\'t open your door at 11:11','Every night, one knock on every door.',M,
B('hall',"I'm an R.A. I tell every freshman the same thing. Don't open your door at eleven eleven.",A('h','talk',540,90),L=[Lb('11:11',540,1560,1,0,RED)]),
B('hall',"Because every night, something knocks. One knock. Every door. All at once.",A('h','stand',540,90),light='flicker',fx='bang@e-0.2',g=.7),
B('door',"There are eighteen doors on my floor. I always count eighteen knocks.",A('h','stand',430)),
B('door',"Last night, I counted nineteen.",A('h','look',430),L=[Lb('19',820,350,110,'e-0.6',RED)],fx='bang@e+0.2',g=1.0),
B('door',"I checked the whole hall. I counted the doors again. Eighteen.",A('h','creep',300,to=520)),
B('closet',"Then I remembered. My closet has a door.",A('h','stand',330,then='scared@e-0.1'),fx='heart@e-0.4',g=1.2),
B('closet',"It wasn't knocking to get in.",A('i','loom',765,-30,.95,-1,clip=GAP),A('h','scared',300),light='dim',fx='creak@0.2 sting@e+0.2',g=1.8,blackout='e+1.5',still='e+0.8'))

story('never-follow-someone-into-the-forest','Search and rescue rule: never follow the one walking away','They always wear what the missing person wore.',N,
B('woods',"I do search and rescue. If you see someone walking into the trees, don't follow them.",A('s','walk',560,-60,.5,to=650)),
B('woods',"They always wear what the missing person was wearing.",A('h','stand',400)),
B('woods',"Tonight we were looking for a red jacket.",A('h','phone',400),m=["MISSING: red jacket"],pop=.8),
B('woods',"I saw it. Forty feet ahead. I yelled, stop!",A('c','walk',680,-60,.45,to=730),A('h','point',330),g=.5),
B('woods',"It stopped. It turned around. It looked so relieved to see me.",A('c','wave',720,-60,.5,-1),A('h','stand',330)),
B('woods',"Then I looked down at my own jacket.",A('h','scared',480),fx='heart@0.8',g=1.0),
B('woods',"And my radio said. Day nine. Still no sign of him.",A('h','scared',480,ts=.45,ty=-80),light='dim',cam='pull',fx='static@0.4 static@e+0.3',g=1.6,blackout='e+1.3'))

story('never-look-behind-you','At my coffee shop, never turn around if you hear your name','I call out names all day long.',H,
B('lobby',"I call out names all day at a coffee shop. Anna. Marcus. Lee.",A('h','talk',480,-30),A('f','stand',830,-30,f=-1)),
B('lobby',"My manager has one rule for closing. If you hear your own name, don't turn around.",A('h','stand',480,-30)),
B('lobby',"At nine fifty eight, I heard mine.",A('h','stand',520,-30,then='scared@e'),light='dim',g=.7),
B('lobby',"I kept wiping the counter.",A('h','reach',480,-30),g=.4),
B('lobby',"It said it again. Closer. In my mom's voice.",A('i','stand',220,-30,1.0,en='e-1.0'),A('h','stand',560,-30),fx='heart@e-0.9',g=.7),
B('lobby',"I didn't turn around. It sighed. And it tried the next name on the schedule.",A('i','loom',240,-30,1.05),A('h','scared',560,-30)),
B('lobby',"Behind me, I heard my coworker say. Yeah?",A('i','reachout',330,-30,1.15),A('f','stand',620,-30),A('h','scared',850,-30),light='flicker',fx='sting@e',g=1.7,blackout='e+1.4',still='e+0.7'))

story('the-copycat','The Copycat learns one thing about you every night','Monster file: The Copycat.',E,
B('door',"The Copycat learns one thing a night. First, it learned my knock.",A('c','knock',560),L=[Lb('THE COPYCAT',540,260,76,0,RED)],fx='knock@e'  ,g=2.4),
B('hall',"Night two, my laugh.",A('c','talk',540,90),light='dim',g=.5),
B('hall',"Night three, the way I walk.",A('c','walk',420,90,to=600),light='flicker',fx='steps@0.0',g=.5),
B('door',"My roommate texted me. Why do you keep standing outside my door?",A('f','phone',430),m=[">why do you keep standing outside my door?"],pop=.6,fx='buzz@0.6'),
B('bus',"I wrote back. I moved out in August.",A('h','phone',400,s=.72),m=["why do you keep standing outside my door?",">i moved out in august"],pop=.9,g=1.0),
B('door',"She didn't answer for a long time. Then she sent me one text.",A('f','scared',430),light='dim',g=.5),
B('door',"It's okay. I let you in.",A('c','loom',560,s=.95,f=-1),A('f','back',420,f=1),m=["it's okay. i let you in"],pop=.1,v=F,fx='buzz@0.0 sting@e+0.1',g=1.8,blackout='e+1.5',still='e+0.8'))

story('the-hallway-man','The Hallway Man always stands at the far end of your hall','Monster file: The Hallway Man.',G,
B('hall',"The Hallway Man always stands at the far end of your hallway. That's all he does.",A('i','stand',540,-290,.3),L=[Lb('THE HALLWAY MAN',540,500,1,0,RED)]),
B('hall',"If your hallway is long, you're safe. He can't come any closer than the end.",A('i','stand',540,-290,.3),A('h','look',420,110)),
B('hall',"That's why he likes small apartments.",A('i','loom',540,-200,.45,ts=.6),g=.7),
B('living',"I learned that in a one bedroom. He was nine feet away.",A('i','stand',900,-10,1.0,-1),A('h','scared',330),light='dim'),
B('dorm',"So last week, I moved. I got the cheapest place I could find.",A('h','walk',250,to=600)),
B('dorm',"A studio. No hallway at all. I thought that was the trick.",A('h','sit',470,s=.75),g=.7),
B('dorm',"But he still has to stand at the end of it.",A('h','sleep',380,**BED),A('i','loom',660,30,1.45,-1),light='dim',fx='sting@e-0.2',g=1.9,blackout='e+1.6',still='e+0.8'))

out=[]
for slug,title,teaser,v,sp,b in S:
    t=title if len(title)<=88 else title[:88]
    json.dump(dict(slug=slug,title=t+' #shorts',voice=v,speed=sp,beats=b),open(f'stories/{slug}.json','w'),indent=1)
    out.append(dict(slug=slug,title=t+' #shorts',teaser=teaser))
json.dump(out,open('batch1.json','w'),indent=1);print(len(out),max(len(o['title']) for o in out))
