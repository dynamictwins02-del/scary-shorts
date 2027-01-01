"""Longer, scarier versions of batch 1 (45 to 58 seconds). Same premises and endings, more dread. Writes stories/*.json."""
import json,sys
exec(open('batch1.py').read().split("\nstory('someone-is-in-your-house'")[0])
kid=lambda x,do='stand',w='o',s=.46:A(w,do,x,-60,s)
drv=lambda do='drive',w='h',**k:A(w,do,620,-95,.62,**k)
bk=lambda do='sit',w='f',**k:A(w,do,385,-95,.66,**k)
far=lambda do='stand',s=.3,y=-290:A('i',do,540,y,s)
# something at the window of each room
DK=lambda do='stand':A('i',do,225,-410,.5,clip=[110,340,340,670])
DW=lambda do='stand':A('i',do,815,-400,.5,-1,clip=[690,330,940,690])
LW=lambda do='stand':A('i',do,190,-410,.5,clip=[80,360,300,680])
NO=A('s','stand',0,s=.01)
SLP=lambda do='sleep':A('h',do,380,**BED)
END=dict(g=1.8,blackout='e+1.5',still='e+0.7')

story('never-answer-your-own-voice','Fire lookouts are told never to answer this radio call','It is your own voice on the radio.',M,
B('woods',"I work in a fire lookout. Alone. Forty miles from the nearest road.",A('h','stand',430)),
B('desk',"Every night at two, the radio clicks on by itself. And I hear my own voice.",A('h','type',410),fx='static@1.9'),
B('desk',"Hello? Is anyone there? Please. It's so dark in here.",A('h','scared',410),fx='static@0.0',light='dim',speed=.85),
B('desk',"It knows things. The scar on my knee. The song my dad used to hum.",A('h','look',410),light='dim'),
B('desk',"There's an old logbook in the drawer. Every page has one rule, pressed so hard it tore the paper. Don't answer yourself.",A('h','look',410)),
B('desk',"For fifty nine nights, I covered the radio with a pillow. I could still hear it crying.",A('h','crouch',410),light='dim',fx='static@e-0.5'),
B('desk',"On night sixty, it stopped crying. It just breathed. Slow. Like it was right against the glass.",DK(),A('h','scared',430),light='dim',fx='breath@1.6',g=.9,cam='zoom'),
B('desk',"I was so lonely. I picked it up, and I said, I'm here.",A('h','talk',410),g=.8),
B('desk',"It said, finally. Now it's your turn to ask.",A('c','type',410,then='look@e-0.3'),light='flicker',fx='static@0.0',g=.7,speed=.85),
B('woods',"That was nine years ago. I can't find the stairs down anymore.",A('h','stand',540,s=.8,ts=.5),light='dim',cam='pull',g=.6),
B('black',"Hello? Is anyone there?",A('h','talk',540,-100,.8,lit=.55),fx='static@0.0 static@e+0.5',g=1.3,blackout='e+1.0',speed=.85))

story('dont-look-behind-the-shower-curtain','I clean rental houses. One has a strange note.','The host left one instruction about the bathroom.',H,
B('aptdoor',"I clean vacation rentals. One house always comes with a handwritten note.",A('h','walk',150,to=430)),
B('shower',"Do not open the shower curtain. Just spray, and leave.",A('h','phone',230),L=[Lb('DO NOT OPEN',740,700,58,.2,[120,30,30])]),
B('shower',"The room was so cold, I could see my breath. And the curtain was dripping. But the tap was off.",A('h','look',230)),
B('shower',"Then I saw a shape behind it. Standing very straight. Not moving at all.",A('s','stand',740,-150,.82,clip=CUR),A('h','scared',230),fx='heart@0.8',cam='zoom'),
B('shower',"I told myself it was a towel. Then it turned its head.",A('s','stand',740,-150,.82,clip=CUR,then='loom@e-0.9'),A('h','scared',230),fx='creak@e-0.6',g=.9),
B('shower',"I backed up to the door. It whispered. Are you the new cleaner?",A('s','talk',740,-150,.82,-1,clip=CUR),A('h','back',300,to=220)),
B('shower',"I said yes. Her fingers pressed into the plastic. One at a time.",A('s','reachout',740,-150,.82,-1,clip=CUR),A('h','talk',230),light='dim',fx='scratch@e-1.2',g=.7),
B('shower',"She said, the last one looked. So please. Don't look. Just run.",A('s','point',740,-150,.82,-1,clip=CUR),A('h','scared',230),speed=.88),
B('shower',"But there were four feet in the tub.",A('s','loom',880,-150,.88,-1,clip=CUR),A('s','scared',640,-150,.68,-1,clip=CUR),A('h','look',230),fx='riser@e-1.6',g=1.1),
B('shower',"She wasn't the one talking. It was standing behind her. Doing her voice.",A('s','loom',830,-150,.87,-1,clip=CUR),A('s','scared',610,-150,.64,-1,clip=CUR),A('h','scared',220),light='flicker',fx='sting@e-0.2 bang@e+1.3',speed=.88,**END),speed=.97)

story('the-last-bus','The campus shuttle driver asked if my friend was getting off too','I was the only one on the bus.',M,
B('bus',"The last campus shuttle leaves at one fifteen. I'm always the only rider.",A('h','sit',430)),
B('bus',"Tonight the windows were fogged up. Someone had drawn a smile in the glass. From the outside.",A('h','look',430,s=.72)),
B('bus',"And the driver kept checking his mirror. Not me. The seat behind me.",A('h','sit',430,then='look@e-0.8'),g=.5),
B('bus',"He asked, is your friend getting off too?",A('h','sit',430),g=.5),
B('bus',"I said, what friend?",A('h','talk',430),fx='heart@e-0.2',g=1.0),
B('bus',"He stopped smiling. His hands were shaking. He said, don't turn around. Just get off. Now.",A('i','sit',160,s=.85,en='e-1.8'),A('h','scared',430,s=.7),light='flicker',fx='riser@e-2.2'),
B('bus',"And something cold let go of my sleeve.",A('i','reachout',190,s=.85),A('h','scared',470,s=.7),light='dim',g=.6,cam='zoom'),
B('street',"I ran. I watched the bus drive away, with every seat empty.",A('h','run',300,to=620,un=1.4,then='look@1.4'),fx='steps@0.0'),
B('street',"I bent over to catch my breath. In. Out. And I heard someone breathing with me.",A('h','crouch',620),A('i','stand',340,s=.95,en='e-0.9'),light='dim',fx='breath@1.4',g=1.0),
B('street',"A little slower than me. Right by my ear.",A('i','loom',430,s=1.0),A('h','scared',640),light='dim',g=.7,cam='zoom'),
B('street',"I hate that driver.",A('i','loom',470,s=1.15),A('h','scared',680),v=G,fx='sting@0.0',g=1.4,blackout='e+1.1',still='e+0.5',speed=.8))

story('the-night-guard','I guard 412 mannequins. Tonight I counted 411.','The night guard counts the mannequins every hour.',G,
B('guard',"I guard a mannequin warehouse. Four hundred and twelve of them. None of them have faces.",A('h','type',410),L=[Lb('412',780,390,64)]),
B('garage',"Every hour, I walk the rows, and I count. It's always four hundred and twelve.",A('s','stand',660,-90,.62),A('s','stand',800,-90,.62),A('s','stand',940,-90,.62),A('h','walk',150,to=400)),
B('garage',"At one, they were all facing the wall. At two, some of them weren't.",A('s','stand',660,-90,.62),A('s','look',800,-90,.62,-1),A('s','look',940,-90,.62,-1),A('h','look',400),light='dim',g=.6),
B('garage',"At three, I counted four hundred and eleven.",A('s','stand',660,-90,.62),A('s','stand',940,-90,.62),A('h','scared',400),L=[Lb('411',540,340,90,'e-0.6',RED)],fx='heart@e-0.6',g=.8),
B('garage',"There was a gap in the back row. And two footprints in the dust. Bare feet. With toes.",A('s','stand',660,-90,.62),A('s','stand',940,-90,.62),A('h','crouch',430)),
B('guard',"I radioed my boss. One's missing, I said.",A('h','talk',410),fx='static@0.0'),
B('guard',"He went quiet. Then he said. Missing? We only own four hundred.",A('h','scared',410),fx='static@0.0 heart@e-0.8',g=.9),
B('garage',"Behind me, something dragged its foot. I stopped. It stopped.",A('i','stand',170,-20,.92),A('h','scared',520),light='dim',fx='scratch@0.3 breath@e',g=1.1),
B('garage',"So I turned off my flashlight. I held my breath. And I stood very, very still.",A('s','stand',660,-90,.62),A('s','stand',800,-90,.62),A('s','stand',940,-90,.62),A('h','stand',400),light='dim',g=.6,speed=.86),
B('garage',"So did they.",A('i','stand',900,-40,.85,-1),A('i','stand',720,-20,.92,-1),A('i','stand',180,-20,.92),A('h','scared',430),light='dim',fx='sting@e+0.1',speed=.85,**END))

story('the-babysitter','The baby monitor has a second channel','Channel one was the nursery.',F,
B('living',"I was babysitting for a new family. The monitor had two channels. The mother said, only use one.",A('h','sit',480)),
B('dorm',"Channel one was the nursery. Fast asleep.",A('o','sleep',330,-205,.36),cctv='CH 1'),
B('living',"By eleven, the house was making noises. Slow creaks. Right above me. I told myself it was the pipes.",A('h','look',480),fx='creak@1.8',light='dim',g=.6),
B('living',"I got bored. I switched to channel two.",A('h','phone',480),fx='static@e-0.3'),
B('living',"It was another babysitter. On another couch. Staring at a monitor.",A('h','phone',480),cctv='CH 2',cam='still'),
B('living',"She had my sweater. She had my hair. I laughed, and I waved. She waved too.",A('h','wave',480,then='stand@e+0.2'),cctv='CH 2',cam='still',g=.6),
B('living',"So there was a camera in the room with me. I put my hand down. I sat on it.",A('h','look',480,then='sit@e-0.8'),fx='heart@e-0.8',g=.7),
B('living',"She was still waving.",A('c','wave',480),cctv='CH 2',cam='zoom',fx='static@0.0',g=1.0,speed=.85),
B('living',"Then she stopped. She looked past the camera. And she slowly pointed, at something behind me.",A('c','stand',480,then='point@e-1.6'),cctv='CH 2',cam='zoom',fx='riser@e-1.8',g=.8),
B('living',"And it felt like someone else, had just sat down on the couch.",A('i','sit',250,s=1.15,en='e-1.0'),A('h','scared',560),light='dim',fx='creak@e-1.0 sting@e+0.2',speed=.88,**END))

story('the-empty-classroom','I erase the same chalkboard every night in a locked classroom','Room 214 has been closed for years.',E,
B('hall',"I'm a school janitor. Room two fourteen has been locked since before I started.",A('h','walk',430,90,to=560)),
B('hall',"Nobody will tell me why. But the air under that door is always ice cold.",A('h','crouch',560,90)),
B('classroom',"Every night, the board is full of names. All in the same small handwriting.",A('h','look',230),L=[Lb('Anna\nPeter\nRuth',400,560,64),Lb('Tom\nElla\nJune',690,560,64)]),
B('classroom',"So every night, I wipe it clean. And every night, I hear somebody crying. Very quietly.",A('h','wave',430,then='look@e-0.9'),light='dim',g=.5),
B('classroom',"Last night there was only one sentence.",A('h','scared',230),L=[Lb('please stop\nerasing us',540,560,78,.7)],fx='scratch@0.0 creak@1.6',g=1.6),
B('classroom',"I dropped the sponge. I said I was sorry. And behind me, every chair scraped the floor at once.",A('s','stand',860,s=.6,en='e-0.6'),A('s','stand',700,s=.6,en='e-0.6'),A('h','back',560,to=240),L=[Lb('please stop\nerasing us',540,560,78)],light='flicker',fx='creak@e-0.9 bang@e',g=.9),
B('classroom',"Tonight the names were back. With one more at the bottom.",A('h','look',230),L=[Lb('Anna\nPeter\nRuth',400,510,64),Lb('Tom\nElla\nJune',690,510,64),Lb('ME',545,700,84,'e-0.5',RED)],fx='heart@e-0.4',g=.9),
B('hall',"I called my wife. She was very polite. She asked me who I was.",A('h','phone',540,90,then='scared@e'),g=.9,cam='zoom',speed=.88),
B('classroom',"I looked down at my name tag. The ink was gone.",A('h','scared',300),A('s','stand',700,s=.6),A('s','stand',860,s=.6),L=[Lb('Anna\nPeter\nRuth',400,510,64),Lb('Tom\nElla\nJune',690,510,64),Lb('ME',545,700,84,0,RED)],light='flicker',fx='sting@e-0.2',speed=.88,**END))

story('you-keep-waking-up-at-333','A sleep study filmed me at 3:33 a.m.','I joined a sleep study to find out why I wake up.',H,
B('dorm',"I kept waking up at three thirty three. Every night. So I joined a sleep study.",SLP('situp'),L=[Lb('3:33',540,260,120,1.2,RED)]),
B('dorm',"And every morning, my jaw was sore. Like I'd been smiling for hours.",A('h','sit',420,-60)),
B('hall',"After a week, the nurse said, you've never woken up. Not once.",A('f','talk',640,90,f=-1),A('h','stand',400,90)),
B('dorm',"She showed me the tape. I sleep right through. I don't even turn over.",SLP(),cctv='BED 4  03:32'),
B('dorm',"But at three thirty three, someone sits up. Out of me.",SLP(),A('i','situp',380,-205,.62,en='e-0.9'),cctv='BED 4  03:33',fx='static@e-1.0 creak@e-0.6',g=1.0),
B('dorm',"It walks right up to the camera. It touches its face. And it practices my smile.",SLP(),A('i','walk',560,0,.7,ts=1.25,to=660,un='e',then='loom@1.8'),cctv='BED 4  03:33',g=.5),
B('dorm',"Then it practices my voice. Hi. I'm fine. I slept great.",SLP(),A('i','talk',660,0,1.25),cctv='BED 4  03:41',fx='static@1.6',speed=.85,g=.6),
B('dorm',"On the last night, it stood over me until sunrise. And it never got back in.",SLP(),A('i','loom',660,20,1.2,-1),cctv='BED 4  05:58',cam='zoom',fx='breath@1.5',g=.9),
B('hall',"I looked up at the nurse. She'd backed all the way to the door.",A('f','back',600,90,f=-1,to=740),A('h','look',400,90,then='stand@.8')),
B('hall',"She asked, very softly. Which one am I talking to?",A('f','scared',760,90,f=-1),A('c','stand',400,90,ts=.95),light='flicker',fx='sting@e-0.1',speed=.85,**END))

story('your-shadow-is-missing','I count my shadows on the walk home. Tonight there were 2.','There are eleven street lights on my way home.',N,
B('street',"There are eleven street lights between my job and my house.",A('h','walk',150,to=420)),
B('street',"Under every one, my shadow catches up with me. I count them. It's a habit.",A('s','stand',300,30,.7),A('h','walk',420,to=520)),
B('street',"Under the fifth, it was a little behind. I stopped walking. It took one more step.",A('s','walk',200,30,.75,to=300),A('h','stand',520,then='look@1.6'),fx='step@e+0.2',g=.9),
B('street',"Under the sixth, I didn't have one at all.",A('h','look',470,then='scared@e-0.1'),fx='heart@e-0.3',g=.8),
B('street',"Seventh. Nothing. Eighth. Nothing. I ran. And I could hear two people running.",A('h','run',250,to=650),fx='steps@0.0 steps@2.6'),
B('street',"Under the ninth, it was back. I was so happy, I almost cried.",A('s','stand',330,20,.85),A('h','stand',500),g=.4),
B('street',"I was so happy, that I didn't check the shape.",A('s','loom',300,10,1.05),A('h','stand',520),fx='heart@1.0',g=.7),
B('street',"The neck was too long. And it was bent sideways. Like it was listening to me.",A('s','loom',300,0,1.2),A('h','scared',560),light='dim',cam='zoom',fx='breath@1.5',g=.6),
B('street',"I lifted my hand, just to test it. It didn't lift anything. It was already reaching.",A('s','reachout',300,0,1.2),A('h','wave',560,then='scared@e-1.0'),light='dim',fx='riser@e-2.2',g=.6),
B('street',"I don't have fingers that long.",A('i','reachout',300,0,1.3),A('h','scared',590),light='dim',fx='sting@e-0.2',speed=.85,**END))

story('a-text-from-tomorrow','I got a text from my own number, dated tomorrow','The warning came from me.',F,
B('lobby',"I got a text from my own number. It was dated tomorrow.",A('h','phone',500,-30),fx='buzz@0.2',m=["don't take the stairs"],pop=2.2,g=.5),
B('stairs',"I looked into the stairwell. The lights were off. And something was breathing, about one floor down.",A('h','look',230),light='dim',fx='breath@2.2',g=.7),
B('elevator',"So I took the elevator. The doors closed. And my phone buzzed again.",A('h','phone',400),fx='buzz@e-0.5'),
B('elevator',"Also me. Also tomorrow.",A('h','phone',400),m=["don't listen to that","it has my phone"],pop=.9,g=1.3),
B('elevator',"I pressed every button. It kept going down. Past the lobby. Past the basement.",A('h','reach',700),light='flicker',L=[Lb('-9',540,258,60,1.2,RED)]),
B('elevator',"My ears popped. The walls were wet. And the speaker was playing my own voice, counting floors.",A('h','scared',400),light='dim',L=[Lb('-41',540,258,60,0,RED)],fx='static@1.8',cam='zoom',g=.5),
B('elevatoropen',"Then it stopped. The doors opened, onto nothing. Just black.",A('h','scared',300),fx='creak@0.0',g=.8),
B('elevatoropen',"Something in there was holding a phone. Same case. Same crack in the screen.",A('i','phone',540,-60,.7,-1,clip=LIFT,en=.8),A('h','scared',280),light='dim',fx='heart@1.6',g=.7),
B('elevatoropen',"I watched it type. And mine buzzed.",A('i','phone',540,-60,.75,-1,clip=LIFT),A('h','phone',270),light='dim',fx='buzz@e',g=1.0),
B('elevatoropen',"See you yesterday.",A('i','loom',560,-60,.85,-1,ts=1.05,clip=LIFT),A('h','scared',260),m=["see you yesterday"],pop=.1,fx='sting@e',v=G,speed=.8,**END))

story('the-last-person-awake','One viewer never leaves my 24-hour study stream','They are always awake when I am.',H,
B('desk',"I run a late night study stream. By four a.m., there's always one viewer left.",A('h','type',410),L=[Lb('1 watching',790,330,48,0,RED)]),
B('desk',"Same name. Every single night. They never type. They just watch. So I asked.",A('h','talk',410),m=[">why are you always awake?"],pop='e-0.3',g=.8),
B('desk',"They wrote back. I'm not. I'm asleep.",A('h','type',410),m=[">why are you always awake?","i'm not. i'm asleep"],pop=.6,fx='buzz@0.6',g=.8),
B('desk',"I laughed. But my room felt wrong. I couldn't hear the fridge. I couldn't hear the street. I couldn't hear anything.",A('h','look',410),light='dim',g=.9),
B('desk',"I asked, then how are you typing?",A('h','type',410)),
B('desk',"You're my dream. Please don't log off.",A('h','look',410,then='scared@e'),m=["you're my dream","please don't log off"],pop=1.2,light='dim',fx='heart@e-0.6',g=.9,speed=.88),
B('door',"I ran to my door. The handle didn't turn. It was painted on.",A('h','reach',480),fx='scratch@1.4',g=.6),
B('desk',"I tried to remember my mom's face. There was just a smooth, empty place.",A('h','scared',410),cam='zoom',light='dim',g=.9),
B('desk',"Then they typed. Oh no. My alarm.",A('h','scared',410),m=["oh no","my alarm"],pop=1.5,light='flicker',fx='riser@0.0 buzz@e+0.2',g=1.5,blackout='e+0.8',still='e+0.3'))

story('your-camera-caught-something','My trail camera took 5 photos. The last one was inside.','I put a trail camera out for deer.',N,
B('woods',"I put up a trail camera behind my cabin. For deer.",A('h','reach',470)),
B('woods',"When I went to get it, there were no deer. No birds. No bugs. The whole woods had gone quiet.",A('h','look',470),light='dim'),
B('woods',"Photo one. Trees. Photo two. The same trees. But one of them had moved.",A('s','stand',700,-60,.9,en=2.2),cctv='PHOTO 2',cam='still',g=.7),
B('woods',"Photo three. It wasn't a tree. It was standing with its back to me. Taller than the branches.",A('s','stand',620,-20,1.25),cctv='PHOTO 3',cam='zoom',fx='heart@1.5',g=.6),
B('woods',"Photo four. It had found the camera.",A('i','loom',560,60,1.5),cctv='PHOTO 4',cam='still',fx='sting@0.4',g=1.1),
B('dorm',"Photo five was me. In bed. Asleep. Taken from about a foot above my face.",SLP(),cctv='PHOTO 5',cam='still',fx='static@0.0 breath@e-1.0',g=1.0),
B('dorm',"There was mud on my floor. And long wet handprints, all the way up the wall.",A('h','scared',470),light='dim',g=.5),
B('living',"I checked the time stamp. Eleven forty, tonight.",A('h','phone',480),L=[Lb('11:40 PM',540,260,90,1.4,RED)],g=.5),
B('living',"I looked at the clock. It's only nine.",LW(),A('h','phone',520,then='scared@e+0.1'),light='dim',fx='riser@e-0.8',g=1.5),
B('living',"And right behind me, I heard the camera click.",A('i','loom',220,s=1.15),A('h','scared',560),light='dim',fx='knock1@e sting@e+0.2',speed=.87,**END))

Z=[Lb('0',760,580,110)]
story('the-man-in-apartment-0','I deliver food to apartment 0. It always orders for one.','The best tipper on my route lives in apartment 0.',M,
B('street',"I deliver food at night. My best tipper lives in apartment zero.",A('h','walk',250,to=600)),
B('aptdoor',"There isn't supposed to be an apartment zero. But there's the door. And it's always warm.",A('h','reach',400),L=Z),
B('aptdoor',"Same order every night. One soup. Leave it, and don't knock.",A('h','crouch',430),L=Z,m=["leave it. don't knock"],pop=1.4),
B('hall',"I always hear the door open behind me. Then something drags the bag inside. Slowly. Along the floor.",far(),A('h','look',340,110),fx='creak@1.0 scratch@e-1.0',light='dim',g=.9),
B('aptdoor',"Tonight, the order was for two. I was glad. I figured he'd finally made a friend.",A('h','phone',400),L=Z,m=["2 soups"],pop=.8,fx='buzz@0.8',g=.4),
B('aptdoor',"Then I read the note.",A('h','phone',400,then='scared@e+0.9'),L=Z,m=["come in. yours is getting cold"],pop='e',fx='heart@e+0.3',g=1.9),
B('aptdoor',"The door was already open. I could see a table. Two bowls. And a chair, with my name scratched into it.",A('h','scared',360),L=Z,light='dim',cam='zoom',fx='creak@0.0 scratch@e-0.8',g=.6),
B('hall',"I turned around to run. There were no other doors in the hallway anymore.",A('h','run',540,110,.8,then='scared@1.3'),light='flicker',fx='riser@e-2.2',g=.5),
B('hall',"And behind me, a chair slid out from the table.",A('i','loom',540,-60,.75,ts=1.05),A('h','scared',330,90,.8),light='flicker',fx='creak@e-0.4 sting@e+0.3',speed=.88,**END))

story('the-voice-in-your-head','My earbuds read me a text I never got','My earbuds read my messages out loud.',E,
B('bus',"My earbuds read my texts to me, on the ride home.",A('h','sit',430)),
B('bus',"Message from Mom. Buy milk.",A('h','sit',430),m=["buy milk"],pop=.5,v=G,fx='buzz@0.0'),
B('bus',"Message from unknown. Don't get off at your stop.",A('h','sit',430,then='look@e-0.3'),v=G,g=.6),
B('bus',"I checked my phone. There was no message. So I laughed it off. And my stop went by. The bus didn't slow down.",A('h','phone',430),g=.5),
B('bus',"Message from unknown. She's checking her phone. She's getting scared.",A('h','scared',430),v=G,light='dim',fx='static@0.0 heart@e-0.6',g=.9,speed=.9),
B('bus',"I pulled the earbuds out. I put them in my bag. I zipped it shut. And it was finally quiet.",A('h','sit',430),g=1.2),
B('bus',"Good. Now we don't need those.",A('h','scared',430),light='flicker',v=G,fx='riser@0.0',g=1.2,speed=.8),
B('bus',"It wasn't in my ears. It was coming from the seats.",A('i','sit',160,s=.85,en='e-0.8'),A('h','look',430),light='dim',fx='breath@e-0.5',g=.9),
B('bus',"Everyone on the bus had turned around. Every mouth was moving. At the same time.",A('i','sit',160,s=.9),A('i','sit',700,s=.9,f=-1),A('i','sit',950,s=.9,f=-1),A('h','scared',430),light='dim',cam='zoom',fx='sting@e-0.5',g=.9),
B('bus',"This is your stop.",A('i','loom',200,s=1.05),A('i','loom',720,s=1.05,f=-1),A('i','loom',960,s=1.05,f=-1),A('h','scared',450),light='flicker',v=G,fx='sting@e',g=1.5,blackout='e+1.2',still='e+0.5',speed=.8))

story('someone-is-watching-you-sleep','My snoring app recorded 42 clips. I listened to all of them.','It only records when it hears a sound.',M,
B('dorm',"I have an app that records me when I snore. Last night, forty two clips.",SLP(),L=[Lb('42 clips',760,820,56,2.6)]),
B('desk',"Clip one. Me, snoring. Clip two. Me, snoring.",A('h','type',410)),
B('desk',"Clip six. My bedroom door. Opening very, very slowly.",A('h','look',410),fx='creak@1.2',g=.8),
B('desk',"Clip nine. Me, snoring. And someone else, saying. Shhh.",A('h','type',410,then='scared@e'),fx='static@0.6',g=.9),
B('dorm',"Clip twenty. Humming. Soft, like a lullaby. Right next to the phone.",SLP(),A('i','loom',760,s=1.0,f=-1),light='dim',cam='zoom',g=.6),
B('dorm',"Clip thirty. Breathing. Two people. One of them was me.",SLP(),A('i','crouch',720,s=1.05,f=-1),light='dim',fx='breath@1.2',g=1.0),
B('dorm',"Clip forty one. A whisper. He's going to wake up soon. Hide.",SLP(),A('i','crouch',720,s=1.05,f=-1,ex='e+0.2'),light='dim',g=.7,speed=.88),
B('dorm',"Clip forty two was my own voice. Good morning.",SLP('situp'),g=.5),
B('desk',"I live alone. I say it every day, to nobody.",A('h','sit',410),fx='heart@1.0',g=.7),
B('dorm',"But this time, on the recording, something under the bed, said it back.",A('i','hide',380,0,.5),SLP('situp'),light='dim',fx='static@0.4 sting@e+0.3',speed=.88,**END))

story('you-werent-alone-in-your-room','My robot vacuum mapped my bedroom. It marked 4 feet.','It draws a map of everything it bumps into.',F,
B('living',"My robot vacuum makes a map of everything it bumps into.",A('h','sit',480)),
B('desk',"Bed. Desk. Chair. And two small ovals, by the wall.",A('h','phone',420),L=[Lb('0 0',250,860,90,2.2,RED)]),
B('closet',"I checked. There was nothing there. But that spot on the floor was warm.",A('h','crouch',360),g=.5),
B('desk',"The map updates every night. And every night, the ovals were closer to my bed.",A('h','phone',420),L=[Lb('0 0',250,860,90,0,RED)]),
B('dorm',"Then I started hearing it. Two a.m. The vacuum, bumping into something. Backing up. Bumping it again.",SLP('hide'),light='dim',fx='knock1@2.2 knock1@3.6 knock1@5.0',g=.7),
B('desk',"It took me a week to understand the shape. They weren't ovals. They were feet.",A('h','phone',420,then='scared@e-0.1'),L=[Lb('0 0',250,860,90,0,RED)],fx='heart@e-0.5',g=1.0),
B('dorm',"Last night I kept my eyes shut. I heard the vacuum bump. And I heard something, step politely out of the way.",A('i','walk',800,20,.95,-1,to=730),SLP(),light='dim',cam='zoom',fx='knock1@2.6 step@e-0.3',g=.9),
B('dorm',"This morning, there were four feet, beside my bed.",A('h','sit',470),fx='riser@e-1.8',g=.6),
B('dorm',"Two of them were mine.",A('i','sit',250,s=.95),A('h','scared',760,20,.9),light='dim',fx='sting@e-0.1',speed=.85,**END))

story('never-check-camera-13','We have 12 cameras. Never check camera 13.','The storage unit night shift has one rule.',G,
B('guard',"I watch the cameras at a storage facility. There are twelve.",A('h','type',410)),
B('guard',"The training sheet has one rule, underlined three times. Never check camera thirteen.",A('h','look',410),L=[Lb('NEVER CHECK 13',620,330,50,1.6,RED)]),
B('guard',"At two a.m., the lights on the other screens went out. One by one. And thirteen turned itself on.",A('h','scared',410),light='flicker',fx='static@e-0.6',g=.6),
B('guard',"It showed this room. My desk. My coffee. My chair. Empty.",NO,cctv='CAM 13',cam='still',g=.6),
B('guard',"But I was sitting in it. I waved at the screen. Nothing waved back.",A('h','sit',410,then='wave@2.0'),g=.6),
B('guard',"Then, on the screen, the door behind my desk began to open.",NO,cctv='CAM 13',cam='zoom',fx='creak@e-1.0',g=.9),
B('guard',"I looked at the real door. It was closed. I could hear breathing on the other side.",A('h','look',410),light='dim',fx='breath@1.8',g=.8),
B('guard',"On the screen, someone walked in, wearing my uniform. He was smiling straight at me.",A('c','walk',60,to=380,un='e'),cctv='CAM 13',cam='still',fx='steps@0.3'),
B('guard',"He sat down. And I felt the chair sink.",A('i','sit',330,s=1.2,en='e-0.5'),A('h','sit',430,then='scared@e-0.4'),light='flicker',fx='creak@e-0.5 sting@e+0.3',speed=.85,**END))

story('never-answer-the-hotel-phone-after-2-am','Never answer the front desk phone after 2 a.m.','Room 309 keeps calling. We have two floors.',M,
B('lobby',"I work the night desk at a hotel. Never answer the phone after two a.m.",A('h','stand',520,-30)),
B('lobby',"It's always the same room. Three oh nine.",A('h','look',520,-30),L=[Lb('309',540,330,100,'e-0.7',RED)],fx='buzz@0.0'),
B('lobby',"We only have two floors.",A('h','stand',520,-30),g=.8),
B('hall',"But some nights, I hear footsteps. Above the second floor. Walking in circles.",A('h','look',540,110),light='dim',fx='steps@1.0',g=.6),
B('lobby',"Last night it rang for an hour. I was tired. I was new. I picked up.",A('h','phone',620,-30),fx='buzz@0.2 buzz@1.4'),
B('lobby',"First, just breathing. Then a man said. Hi. This is the front desk.",A('h','phone',620,-30),fx='breath@0.3',light='dim',g=.5),
B('lobby',"We've had some complaints about the screaming.",A('h','phone',620,-30),v=G,fx='static@0.0',light='dim',g=.7,speed=.88),
B('lobby',"I looked around the empty lobby. I said, sir, nobody's screaming.",A('h','talk',620,-30),g=.9),
B('lobby',"I heard him turn a page. He said, oh. I'm so sorry.",A('h','phone',640,-30),light='dim',cam='zoom',fx='scratch@0.6',g=.8),
B('lobby',"I'm early.",A('i','loom',300,-30,1.15),A('h','scared',640,-30),light='flicker',v=G,fx='sting@e+0.1',speed=.75,**END))

story('never-look-through-your-neighbors-window','I looked in my neighbor\'s window and saw my apartment','Her curtains had never been open before.',E,
B('dorm',"My neighbor's window faces mine. In two years, her curtains have never been open.",A('h','stand',620)),
B('dorm',"But some nights, I could see them breathe. In, and out. Like something was pressed against them.",A('h','look',560),light='dim',fx='breath@1.6',g=.5),
B('building',"Tonight, they were open.",NO,g=.7),
B('building',"It was the same couch as mine. The same lamp. The same crooked picture I keep meaning to fix.",NO),
B('building',"It was my apartment. And I was in it, looking out.",A('h','stand',540,-120,.8,clip=WIN),fx='heart@1.0',g=.8),
B('building',"I waved. She didn't wave back. She was crying. And she was shaking her head. No. No. No.",A('h','scared',540,-120,.8,clip=WIN),g=.5,cam='zoom'),
B('building',"She wrote something on the glass, with her finger.",A('h','reach',500,-120,.8,clip=WIN),L=[Lb("DON'T\nMOVE",640,930,58,'e-0.4',[120,20,20])],fx='scratch@0.8',g=1.3),
B('building',"Then she pointed. Behind me.",A('h','point',470,-120,.8,clip=WIN),L=[Lb("DON'T\nMOVE",640,930,58,0,[120,20,20])],fx='riser@0.0',g=1.0),
B('dorm',"I could feel it breathing on my neck. So I kept my eyes on her window.",A('h','scared',620),light='dim',fx='breath@0.6',g=.7),
B('building',"And that's when I saw what was behind her.",A('i','loom',640,-120,.85,-1,clip=WIN),A('h','scared',430,-120,.8,clip=WIN),fx='sting@e-0.2',speed=.87,**END))

story('if-you-hear-footsteps-matching-yours','Nurses learn this rule before they use the tunnel','If you hear footsteps matching yours, stop walking.',F,
B('hall',"There's a tunnel under our hospital. Every new nurse learns one rule.",A('f','walk',430,90,to=560)),
B('hall',"If you hear footsteps matching yours, stop walking.",A('f','walk',540,90,then='stand@e-0.3'),fx='steps@0.2'),
B('hall',"If they stop too, you're fine. That's just an echo.",A('f','look',540,90),g=.4),
B('hall',"If they take one more step, don't turn around.",A('f','stand',540,90),fx='step@e+0.4',g=1.1),
B('hall',"Last night, I was halfway through when the lights went out behind me. One. At. A time.",A('f','look',540,90),light='flicker',fx='knock1@e-1.6 knock1@e-0.9 knock1@e-0.2',g=.7),
B('hall',"I walked faster. So did they. I stopped. They stopped.",far(),A('f','walk',740,110,then='stand@2.4'),light='dim',fx='steps@0.1',g=1.0),
B('hall',"I waited. Ten seconds. Twenty. No extra step. I was so relieved, I laughed.",A('f','stand',540,90),g=.5),
B('hall',"And my echo laughed.",far('loom',.45,-200),A('f','stand',770,110,then='scared@e'),light='dim',fx='heart@e',g=1.1),
B('hall',"Then I remembered something. I hadn't heard my laugh, until after I heard the echo.",A('i','stand',420,-60,.7),A('f','scared',620,110),light='dim',cam='zoom',fx='riser@e-2.2',g=.7),
B('hall',"It laughed first.",A('i','loom',400,40,1.05),A('f','scared',640,110),light='flicker',fx='sting@e-0.1',speed=.82,**END))

SB=[Lb('FASTEN SEATBELT',540,330,58,.4,RED)]
story('never-sit-in-the-empty-front-seat','I drive rideshare at night. Nobody sits up front.','It is the only rule in my car.',N,
B('car',"I drive rideshare at night. I only have one rule. Nobody sits up front.",drv()),
B('car',"People think I'm rude. I'm not. That seat is taken.",bk(),drv()),
B('car',"Every night at three, the seatbelt light comes on. For the empty seat.",drv(),L=[Lb('FASTEN SEATBELT',540,330,58,1.6,RED)],fx='buzz@1.6'),
B('car',"So I buckle it. And the belt pulls tight. Around something.",drv('look'),light='dim',fx='creak@1.4',g=.7),
B('car',"Some nights the window fogs up on that side. Some nights, it hums along to the radio.",drv(),light='dim',fx='breath@0.8',g=.4),
B('car',"Last night a passenger jumped in the front, before I could stop her. She said, why is this seat so wet?",drv('look'),A('f','sit',745,-95,.6,-1),g=.6),
B('car',"Nothing happened. I dropped her off. I was alone again. And the light came back on.",drv(),L=[Lb('FASTEN SEATBELT',540,330,58,'e-0.4',RED)],fx='buzz@e-0.4',g=.8),
B('car',"But not for the front seat. For the one behind me.",drv('scared'),L=SB,light='dim',cam='zoom',fx='riser@e-2.0',g=.9),
B('car',"Thank you. I couldn't see your face, from up there.",A('i','loom',385,-45,.66,clip=[0,0,1080,1130]),drv('scared'),v=G,light='flicker',fx='sting@e-0.2',speed=.8,**END))

story('if-someone-answers-attendance-twice','A substitute teacher\'s note: if someone answers twice, leave','The regular teacher left one instruction.',G,
B('classroom',"I'm a substitute teacher. The note on the desk had one line.",A('h','phone',300)),
B('classroom',"If someone answers attendance twice, leave.",A('h','look',300),L=[Lb('IF SOMEONE\nANSWERS TWICE\nLEAVE',540,560,74,.3)],g=.5),
B('classroom',"I thought it was a prank. Adams? Here. Baker? Here.",A('h','talk',300),kid(600),kid(760,w='f'),kid(920)),
B('classroom',"Miller? Here.",A('h','talk',300),kid(600),kid(760,'wave','f'),kid(920),g=.9),
B('classroom',"Here.",A('h','scared',300),kid(600),kid(760,'look','f'),kid(920,'look'),v=E,light='dim',fx='heart@e',g=1.2,speed=.8),
B('classroom',"Nobody laughed. Nobody moved. Every student was staring at the floor. Like they'd practiced this.",A('h','look',300),kid(600),kid(760,w='f'),kid(920),light='dim',g=.6),
B('classroom',"It came from the back corner. From a desk, that wasn't there this morning.",A('s','stand',960,-40,.75),A('h','scared',280),kid(560),kid(700,w='f'),light='dim',fx='creak@e-0.6',g=.7),
B('hall',"I closed the book. I didn't run. I walked out.",A('h','walk',540,90),fx='steps@0.2'),
B('hall',"At the end of the hall, the principal called my name. And I said, here.",A('h','talk',540,90,then='stand@e'),g=1.0),
B('hall',"And right behind me, in my voice. Here.",A('i','loom',400,40,1.05),A('h','scared',640,100),light='flicker',fx='riser@e-2.0 sting@e-0.1',speed=.85,**END))

story('never-open-the-door-at-1111','RAs tell every freshman: don\'t open your door at 11:11','Every night, one knock on every door.',M,
B('hall',"I'm an R.A. I tell every freshman the same thing. Don't open your door at eleven eleven.",A('h','talk',540,90)),
B('hall',"Because every night, something knocks. One knock. Every door. All at once.",A('h','stand',540,90),light='flicker',fx='bang@e-0.2',g=.7),
B('door',"If you look under the door, there are no feet. But the light in the hall goes out.",A('h','crouch',430),light='dim',g=.5),
B('door',"There are eighteen doors on my floor. I always count eighteen knocks.",A('h','stand',430)),
B('door',"Last night, I counted nineteen.",A('h','look',430),L=[Lb('19',820,350,110,'e-0.6',RED)],fx='bang@e+0.2',g=1.1),
B('hall',"I checked every room. I counted the doors again, with my hand on each one. Eighteen.",A('h','creep',540,100),light='dim'),
B('closet',"I went back to my room. I locked myself in. And then I remembered. My closet has a door.",A('h','stand',330,then='scared@e-0.1'),fx='heart@e-0.4',g=1.2),
B('closet',"Something inside was breathing. Slowly. Like it had been holding it for a long time.",A('h','scared',320),light='dim',cam='zoom',fx='breath@0.5 scratch@e-0.8',g=.8),
B('closet',"It wasn't knocking to get in.",A('i','loom',765,-30,.95,-1,clip=GAP),A('h','scared',300),light='dim',fx='creak@0.2 sting@e+0.2',speed=.85,**END))

story('never-follow-someone-into-the-forest','Search and rescue rule: never follow the one walking away','They always wear what the missing person wore.',N,
B('woods',"I do search and rescue. If you see someone walking into the trees, don't follow them.",A('s','walk',560,-60,.5,to=650)),
B('woods',"They always wear what the missing person was wearing.",A('h','stand',400)),
B('woods',"They walk a little too smooth. And they never step on a branch.",A('c','walk',560,-60,.5,to=700),light='dim',g=.5),
B('woods',"Tonight we were looking for a red jacket.",A('h','phone',400),m=["MISSING: red jacket"],pop=.8),
B('woods',"I saw it. Forty feet ahead. I called out. And my own voice called back, from the wrong direction.",A('c','walk',680,-60,.45,to=730),A('h','point',330),fx='wind@e-1.0',g=.6),
B('woods',"It stopped. It turned around. It looked so relieved to see me.",A('c','wave',720,-60,.5,-1),A('h','stand',330),g=.5),
B('woods',"It said, thank God. I've been following you for days.",A('c','talk',700,-50,.55,-1),A('h','scared',330),light='dim',fx='heart@e-0.8',g=.8,speed=.88),
B('woods',"My feet hurt. I didn't know why. My flashlight was dead. I didn't know since when.",A('h','look',480),light='dim',cam='zoom',g=.6),
B('woods',"Then I looked down at my own jacket. It was red.",A('h','scared',480),fx='riser@e-2.2',g=1.0),
B('woods',"And my radio said. Day nine. Still no sign of him.",A('h','scared',480,ts=.45,ty=-80),light='dim',cam='pull',fx='static@0.4 static@e+0.3',g=1.6,blackout='e+1.3',speed=.9))

story('never-look-behind-you','At my coffee shop, never turn around if you hear your name','I call out names all day long.',H,
B('lobby',"I call out names all day at a coffee shop. Anna. James. Lee.",A('h','talk',480,-30),A('f','stand',830,-30,f=-1)),
B('lobby',"My manager has one rule for closing. If you hear your own name, don't turn around.",A('h','stand',480,-30)),
B('lobby',"At nine fifty eight, the door was locked. The chairs were up. And I heard mine.",A('h','stand',520,-30,then='scared@e'),light='dim',g=.8),
B('lobby',"I kept wiping the counter. Same spot. Over and over.",A('h','reach',480,-30),fx='heart@1.0',g=.4),
B('lobby',"It said it again. Closer. In my mom's voice.",A('i','stand',220,-30,1.0,en='e-1.0'),A('h','stand',560,-30),light='dim',g=.7),
B('lobby',"Sweetie? Why won't you look at me?",A('i','loom',230,-30,1.05),A('h','scared',560,-30),v=E,light='dim',fx='static@0.0',speed=.82,g=.8),
B('lobby',"I could see it in the side of the coffee machine. Tall. Bent over. Its mouth wasn't moving.",A('i','loom',260,-30,1.15),A('h','scared',580,-30),light='dim',cam='zoom',fx='breath@1.5',g=.7),
B('lobby',"I didn't turn around. It sighed. And I heard a paper crinkle. It was reading the schedule.",A('i','loom',240,-30,1.05),A('h','scared',560,-30),light='dim',fx='scratch@e-1.4',g=.8),
B('lobby',"It said the next name. And my coworker said. Yeah?",A('i','reachout',330,-30,1.15),A('f','stand',620,-30),A('h','scared',850,-30),light='flicker',fx='sting@e',speed=.88,**END))

story('the-copycat','The Copycat learns one thing about you every night','Monster file: The Copycat.',E,
B('door',"The Copycat learns one thing a night. First, it learned my knock.",A('c','knock',560),L=[Lb('THE COPYCAT',540,260,76,0,RED)],fx='knock@-1',g=2.4),
B('hall',"Night two, my laugh. It practiced for hours. It kept laughing in the wrong places.",A('c','talk',540,90),light='dim',g=.5),
B('hall',"Night three, the way I walk.",A('c','walk',420,90,to=600),light='flicker',fx='steps@0.0',g=.6),
B('hall',"Night four, it learned how I breathe when I'm asleep. It had to stand very close for that one.",A('i','loom',540,90,.95),light='dim',cam='zoom',fx='breath@1.2',g=.7),
B('door',"Then my roommate texted me.",A('f','phone',430),m=[">why do you keep standing outside my door?"],pop=.6,fx='buzz@0.6',g=1.3),
B('bus',"I wrote back. I moved out in August.",A('h','phone',400,s=.72),m=["why do you keep standing outside my door?",">i moved out in august"],pop=.9,g=1.0),
B('door',"She didn't answer for a long time. I watched the dots appear. And stop. And appear.",A('f','scared',430),light='dim',fx='heart@1.5',g=.6),
B('bus',"I called her. I heard it ring. I heard someone pick up. And I heard my own voice say, hello?",A('h','phone',400,s=.72,then='scared@e-0.4'),light='dim',fx='static@e-0.8',g=.9),
B('door',"Then she sent me one last text.",A('f','stand',430),light='dim',fx='riser@0.0',g=.8),
B('door',"It's okay. I let you in.",A('c','loom',560,s=.95,f=-1),A('f','back',420,f=1),m=["it's okay. i let you in"],pop=.1,v=F,fx='buzz@0.0 sting@e+0.1',speed=.85,**END))

story('the-hallway-man','The Hallway Man always stands at the far end of your hall','Monster file: The Hallway Man.',G,
B('hall',"The Hallway Man always stands at the far end of your hallway. That's all he does.",far()),
B('hall',"He doesn't blink. He doesn't knock. He just waits for you to get up for a glass of water.",far(),A('h','creep',420,110),light='dim'),
B('hall',"If your hallway is long, you're safe. He can't come any closer than the end.",far(),A('h','look',420,110)),
B('hall',"That's why he likes small apartments.",A('i','loom',540,-200,.45,ts=.65),light='flicker',g=.8),
B('living',"I learned that in a one bedroom. He was nine feet away. I could hear his teeth.",A('i','stand',900,-10,1.0,-1),A('h','scared',330),light='dim',fx='scratch@e-0.8',g=.6),
B('dorm',"So last week, I moved. A studio. No hallway at all. I thought that was the trick.",A('h','walk',250,to=600)),
B('dorm',"The first night was quiet. I slept with the lights on. Then around three, they went out.",SLP('hide'),light='flicker',fx='knock1@e',g=.9),
B('dorm',"I kept my eyes shut. And I did the math. No hallway. So where's the far end?",SLP(),light='dim',cam='zoom',fx='breath@1.6',g=.9),
B('dorm',"He still has to stand at the end of it.",SLP('hide'),A('i','loom',660,30,1.5,-1),light='dim',fx='sting@e-0.2',speed=.85,**END))

only=sys.argv[1:]
for slug,title,teaser,v,sp,b in S:
    if only and slug not in only: continue
    sp=.95 if sp==1.0 else sp*.97
    w=sum(len(x['say'].split()) for x in b);print(slug,w,'words')
    json.dump(dict(slug=slug,title=title+' #shorts',voice=v,speed=sp,beats=b),open(f'stories/{slug}.json','w'),indent=1)
print(len(S))
