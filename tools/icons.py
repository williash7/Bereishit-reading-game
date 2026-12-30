exec(open('/home/claude/bl/kit.py').read())
import os,time
G='6CC45A';WD='B87445';YL='FFC928';RD='FF5D5D';BL='4FA9F0';NV='2F4A8A';PK='FF8FB0';CR='FFF7E6';PU='9B7BEF'
def E(loc=(0,0,0),rot=(0,0,0),s=1,p=None):
    e=empty('e',loc,p);e.rotation_euler=rot;e.scale=(s,s,s);return e
def poly(pts,d,c,p=None,bev=.06,**k):
    cu=bpy.data.curves.new('p','CURVE');cu.dimensions='2D';cu.fill_mode='BOTH';cu.extrude=d;cu.bevel_depth=bev;cu.bevel_resolution=5
    sp=cu.splines.new('POLY');sp.points.add(len(pts)-1);sp.use_cyclic_u=True
    for a,q in zip(sp.points,pts):a.co=(q[0],q[1],0,1)
    cu.materials.append(mat(c,**k));o=bpy.data.objects.new('p',cu);o.rotation_euler.x=math.pi/2;return link(o,p)
def star(R1,R2,n=5):return [((R1 if i%2==0 else R2)*math.sin(i*math.pi/n),(R1 if i%2==0 else R2)*math.cos(i*math.pi/n)) for i in range(2*n)]
def win(p,x,y,z,s=.34):box(s*1.3,.06,s*1.3,'FFFFFF',(x,y+.01,z),p,bev=.04);box(s,.08,s,'8FDCFF',(x,y-.01,z),p,bev=.03,ro=.1)
def eyes(p,x,y,z,s=1):
    for q in(-1,1):ball(.2*s,'FFFFFF',(x+q*.24*s,y,z),p,ro=.1);ball(.1*s,'14213D',(x+q*.22*s,y-.15*s,z),p,ro=.05);ball(.03*s,'FFFFFF',(x+q*.22*s+.05*s,y-.24*s,z+.05*s),p,emit=1)
def smile(p,x,y,z,s=1):tube([(x-.2*s,y,z+.05*s),(x-.1*s,y-.02,z-.07*s),(x+.1*s,y-.02,z-.07*s),(x+.2*s,y,z+.05*s)],.035*s,'7A2B20',p)
def tree(p,x,y,s,fr=None):
    e=E((x,y,0),s=s,p=p);cone(.17,.13,1,WD,(0,0,.45),e)
    for a in((0,0,1.6,.75),(.45,-.05,1.25,.5),(-.45,-.05,1.3,.52)):ball(a[3],'5CBB4C',a[:3],e,ro=.6)
    if fr:
        for a in((-.3,-.68,1.75),(.35,-.62,1.55),(-.62,-.42,1.2),(.1,-.55,1.05),(.62,-.4,1.15)):ball(.15,fr,a,e,ro=.2)
def loco(p):
    box(2.5,1.2,.28,NV,(0,0,.5),p,bev=.08);o=cone(.56,.56,1.5,BL,(.42,0,1.15),p);o.rotation_euler.y=math.pi/2;ball(.56,BL,(1.17,0,1.15),p,(.45,1,1))
    box(1,1.25,1.5,'FF7F8F',(-.75,0,1.35),p,bev=.16);box(1.3,1.5,.2,YL,(-.75,0,2.18),p,bev=.09);win(p,-.75,-.63,1.6,.4);cone(.15,.2,.6,NV,(.75,0,1.85),p);cone(.3,.2,.24,YL,(.75,0,2.2),p);ball(.17,'FFF3B0',(1.42,0,1.2),p,emit=3)
    for x in(-.8,0,.8):
        w=cone(.36,.36,.18,'39435E',(x,-.62,.36),p);w.rotation_euler.x=math.pi/2;w=cone(.17,.17,.22,YL,(x,-.62,.36),p);w.rotation_euler.x=math.pi/2
    for a in((.95,0,2.75,.26),(.6,0,3.1,.34),(.1,0,3.35,.27)):ball(a[3],'FFFFFF',a[:3],p,ro=.9)
def house(p,c='FFE3B8',roof=RD):
    box(1.9,1.4,1.4,c,(0,0,.7),p,bev=.14);poly([(-1.25,0),(1.25,0),(0,1.15)],.78,roof,p,bev=.1).location=(0,0,1.42);box(.3,.3,.7,'C9743F',(.6,.1,2.2),p,bev=.05);box(.55,.1,.9,WD,(0,-.72,.46),p,bev=.09);ball(.05,YL,(.16,-.8,.46),p);win(p,-.6,-.71,.85,.34);win(p,.6,-.71,.85,.34)
def kid(p,x,girl):
    e=E((x,0,0),p=p);ball(.62,'FFD9B3',(0,0,1.55),e);eyes(e,0,-.52,1.62,.62);smile(e,0,-.6,1.34,.8)
    for q in(-.4,.4):ball(.1,'FFA9B8',(q,-.46,1.4),e,(1,.5,.8))
    if girl:
        ball(.69,'7A4A28',(0,.13,1.62),e,(1,.95,1.02));ball(.3,'7A4A28',(-.66,.1,1.3),e,(.8,.8,1.3));ball(.3,'7A4A28',(.66,.1,1.3),e,(.8,.8,1.3));ball(.63,'FFD9B3',(0,-.03,1.52),e)
        ball(.13,PK,(-.6,-.2,1.65),e);ball(.13,PK,(.6,-.2,1.65),e);cone(.8,.32,1,PK,(0,0,.5),e)
    else:
        ball(.6,'5A3A1E',(0,.1,1.68),e);ball(.5,NV,(0,.02,2.1),e,(1,1,.52));cone(.55,.4,1,BL,(0,0,.5),e)
        for q in(-.6,.6):tube([(q,-.12,1.45),(q*1.05,-.15,1.2),(q,-.15,1)],.06,'5A3A1E',e)
def fish(p,c=('FF9A3D','FFD34D')):
    ball(1,c[0],(0,0,0),p,(1,.5,.72),ro=.2);t=poly([(-.1,0),(.75,.6),(.55,0),(.75,-.6)],.08,c[1],p,bev=.07);t.location=(.85,0,0);poly([(-.4,0),(.4,0),(.25,.42)],.05,c[1],p,bev=.05).location=(.05,0,.6)
    ball(.2,'FFFFFF',(-.55,-.38,.15),p,ro=.1);ball(.1,'14213D',(-.58,-.54,.15),p,ro=.05);smile(p,-.72,-.42,-.18,.6);ball(.18,c[1],(.1,-.46,-.05),p,(1,.4,.7))
def flower(p,x,c,h=1.2,s=1):
    tube([(x,0,0),(x+.05,0,h*.5),(x,0,h)],.06,'4FAE4A',p)
    for q in(-1,1):o=ball(.3,'5CBB4C',(x+q*.28,0,.45),p,(1,.3,.4));o.rotation_euler.y=-q*.6
    for i,a in enumerate((-.26,0,.26)):o=ball(.3*s,c,(x+a,-.08 if i==1 else 0,h+.3),p,(.72,.72,1.3),ro=.3);o.rotation_euler.y=a*.8
def speaker(p,c=BL):
    box(.5,.7,.8,NV,(-.75,0,1),p,bev=.14);o=cone(.3,1,1.1,c,(-.05,0,1),p);o.rotation_euler.y=math.pi/2;o=cone(1.02,1.02,.14,CR,(.52,0,1),p);o.rotation_euler.y=math.pi/2
    for r in(.55,.95,1.35):tube([(.75+r*math.cos(a)*.75,-.1,1+r*math.sin(a)) for a in(-.8,-.4,0,.4,.8)],.085,YL,p)
def card(p,x,c,t,rot):
    e=E((x,0,1.1),(0,rot,0),p=p);box(1.25,.16,1.7,CR,(0,0,0),e,bev=.14);box(1.02,.2,1.46,c,(0,-.02,0),e,bev=.1);text(t,1.05,'FFFFFF',(0,-.2,0),e,depth=.04)
def d_letter(p):text('א',2.7,'FFB52E',(0,0,1.25),p,depth=.12,bevel=.045,ro=.25)
def d_nikud(p):text('אָ',2.3,'FF6F9C',(0,0,1.25),p,depth=.12,bevel=.045,ro=.25)
def d_city(p):
    cone(1.75,1.85,.25,G,(0,0,-.05),p,seg=48);e=E((-.55,.1,.05),s=.85,p=p);cone(.95,.9,1.1,CR,(0,0,.55),e);ball(1,'3E62B8',(0,0,1.05),e,(1,1,.75));tube([(math.cos(a*math.pi/12)*.99,math.sin(a*math.pi/12)*.99,1.07) for a in range(25)],.06,YL,e);box(.45,.1,.7,WD,(0,-.93,.36),e,bev=.07)
    e=E((.85,.2,.05),s=.7,p=p);house(e,'FFD9E4','8F7BF0');tree(p,1.35,-.75,.55);tree(p,-1.45,-.5,.5)
def d_train(p):loco(p)
def d_shop(p):
    box(2.3,1,.85,'E0955A',(0,0,.43),p,bev=.1);
    for q in(-1,1):cone(.07,.07,2.2,WD,(q,-.35,1.1),p)
    for i in range(6):o=box(.42,1.5,.14,[RD,'FFFFFF'][i%2],(-1.05+i*.42,-.12,2.2),p,bev=.05);o.rotation_euler.x=.35;ball(.21,[RD,'FFFFFF'][i%2],(-1.05+i*.42,-.82,1.92),p,(1,.4,.9))
    for i,c in enumerate((YL,RD,'7ED06A',PK,'FFA04D')):ball(.24,c,(-.85+i*.42,-.25,1.03),p,ro=.2)
def d_games(p):
    for x,z,c,t,ro in((-.6,.62,RD,'ב',.18),(.68,.6,BL,'ג',-.22),(.02,1.78,YL,'א',.08)):
        e=E((x,0,z),(0,0,ro),p=p);box(1.15,1.15,1.15,c,(0,0,0),e,bev=.17);box(.86,.06,.86,CR,(0,-.57,0),e,bev=.09);text(t,.85,c,(0,-.63,0),e,depth=.03)
def d_home(p):house(p)
def d_fish(p):
    e=E((0,0,.95),(0,.35,0),p=p);fish(e);tube([(-.95,-.1,3),(-.95,-.1,1.9),(-.98,-.1,1.35)],.035,NV,p);ball(.2,RD,(-.95,-.1,2.35),p);ball(.205,'FFFFFF',(-.95,-.1,2.28),p,(1,1,.5))
def d_apple(p):
    ball(1.05,'FF4F4F',(-.0,0,1),p,(1,.95,.95),ro=.15);ball(.35,'E23B3B',(0,-.05,1.95),p,(1,1,.35),ro=.3);tube([(0,0,1.85),(.05,0,2.2),(.2,0,2.45)],.07,WD,p);o=ball(.42,'6CC45A',(.55,0,2.3),p,(1,.2,.45));o.rotation_euler.y=-.45;o=ball(.18,'FFFFFF',(-.45,-.83,1.4),p,(.7,.3,1.1),ro=.1);o.rotation_euler.y=.5
def d_garden(p):flower(p,-.75,PU,1.2);flower(p,.75,YL,1.2);flower(p,0,'FF6F9C',1.75,1.15)
def d_star(p):
    o=poly(star(1.35,.72),.16,YL,p,bev=.17,ro=.2);o.location=(0,0,1.2);eyes(p,0,-.32,1.35,.75);smile(p,0,-.36,.95,.9)
def d_bag(p):
    box(1.9,1,2,'FF7F6B',(0,0,1.05),p,bev=.4);box(1.95,1.05,.75,'E85F57',(0,-.03,1.75),p,bev=.3);box(1.2,.35,.8,YL,(0,-.58,.65),p,bev=.17);box(.3,.16,.4,CR,(0,-.63,1.35),p,bev=.07);tube([(-.35,0,2.05),(-.3,0,2.5),(.3,0,2.5),(.35,0,2.05)],.09,NV,p);text('א',.6,'E85F57',(0,-.8,.65),p,depth=.03)
def d_friend(p):kid(p,-.68,False);kid(p,.68,True)
def d_voice(p):speaker(p)
def d_story(p):
    for q in(-1,1):
        o=box(1.35,1.75,.12,NV,(q*.68,0,.55),p,bev=.05);o.rotation_euler.y=-q*.28;o=box(1.2,1.6,.22,'FFFDF4',(q*.64,-.02,.68),p,bev=.08);o.rotation_euler.y=-q*.28
        for i in range(3):o=box(.8,.09,.03,'BFD3E6',(q*.64,.35-i*.32,.82),p,bev=.01);o.rotation_euler.y=-q*.28
    e=E((0,-.1,1.95),p=p);poly(star(.72,.37),.09,YL,e,bev=.1,ro=.2);ball(.1,PK,(-.95,0,1.75),p);ball(.13,'7ED06A',(.95,0,1.9),p);ball(.08,BL,(.65,0,2.5),p);ball(.09,PU,(-.7,0,2.45),p)
def d_menu(p):house(p,CR,'FF8A3D')
def d_coin(p):
    o=cone(1.2,1.2,.3,'F2A71B',(0,0,1.2),p,seg=64,ro=.2);o.rotation_euler.x=math.pi/2;o.modifiers.new('b','BEVEL').width=.07;o=cone(.98,.98,.36,YL,(0,0,1.2),p,seg=64,ro=.2);o.rotation_euler.x=math.pi/2;text('א',1.3,'F2A71B',(0,-.2,1.2),p,depth=.03)
def d_parent(p):
    e=E((-.62,.3,.25),s=1.12,p=p);ball(.6,'FFD9B3',(0,0,1.6),e);ball(.62,'4A3320',(0,.12,1.72),e);cone(.78,.78,.07,'22283A',(0,0,1.98),e);cone(.5,.46,.42,'22283A',(0,0,2.2),e);ball(.52,'4A3320',(0,-.12,1.28),e,(1,.9,.8));ball(.42,'FFD9B3',(0,-.3,1.62),e,(1,.75,.62));eyes(e,0,-.55,1.7,.5);cone(.62,.45,1,'22283A',(0,0,.5),e)
    e=E((.75,.3,.2),s=1.05,p=p);ball(.62,'FFD9B3',(0,0,1.55),e);ball(.7,'8F5BB8',(0,.16,1.62),e);ball(.2,'8F5BB8',(0,.75,1.3),e);ball(.55,'FFD9B3',(0,-.14,1.52),e);eyes(e,0,-.58,1.6,.5);smile(e,0,-.68,1.32,.7);cone(.85,.35,1.05,'5AA7A0',(0,0,.5),e)
    e=E((.05,-.55,0),s=.72,p=p);kid(e,0,False)
def d_balloon(p):
    ball(1.05,RD,(0,0,1.6),p,(1,1,1.15),ro=.12);cone(.16,.04,.2,RD,(0,0,.36),p);tube([(0,0,.3),(.15,0,0),(-.1,0,-.35),(.05,0,-.7)],.03,NV,p);o=ball(.2,'FFFFFF',(-.42,-.8,2.1),p,(.7,.4,1.2),ro=.1);o.rotation_euler.y=.5;text('ב',1,'FFFFFF',(0.05,-1.08,1.55),p,depth=.03)
def d_memory(p):card(p,-.55,BL,'א',-.16);e=E((.0,-.35,0),p=p);card(e,.6,'FF6F9C','א',.16)
def d_picture(p):
    box(2.4,.2,2,WD,(0,0,1.15),p,bev=.12);box(2,.24,1.6,'9ADCF9',(0,-.02,1.15),p,bev=.05);ball(.24,YL,(.55,-.16,1.6),p,(1,.3,1),ro=.3)
    ball(.85,'5CBB4C',(-.4,-.13,.5),p,(1,.05,.6));ball(.75,'8AD95F',(.45,-.15,.48),p,(.75,.05,.48))
def d_ear(p):
    tube([(math.cos(a)*1.05,0,1.15+math.sin(a)*1.1) for a in [math.pi*i/8 for i in range(9)]],.13,NV,p)
    for q in(-1,1):ball(.5,PK,(q*1.05,0,.85),p,(.6,.8,1),ro=.25);ball(.4,CR,(q*.82,0,.85),p,(.5,.8,1))
    ball(.72,'FFD9B3',(0,0,.95),p);ball(.72,'5A3A1E',(0,.08,1.05),p);ball(.56,NV,(0,-.02,1.56),p,(1,1,.5));eyes(p,0,-.6,1.05,.7);smile(p,0,-.68,.7,.9)
def d_target(p):
    for r,c,y in((1.25,RD,0),(.93,'FFFFFF',-.08),(.62,RD,-.16),(.3,YL,-.24)):o=cone(r,r,.24,c,(0,y,1.2),p,seg=56);o.rotation_euler.x=math.pi/2
def d_scroll(p):
    box(1.7,.12,1.7,'FFF3D0',(0,0,1.2),p,bev=.04)
    for z in(.25,2.15):o=cone(.22,.22,2,'FFE6AE',(0,0,z),p);o.rotation_euler.y=math.pi/2;o=cone(.1,.1,2.6,WD,(0,0,z),p);o.rotation_euler.y=math.pi/2;ball(.16,YL,(-1.32,0,z),p);ball(.16,YL,(1.32,0,z),p)
    for i in range(3):box(1.15,.04,.11,NV,(0,-.08,1.62-i*.36),p,bev=.02)
def d_mic(p):
    ball(.62,'8FA3C8',(0,0,1.95),p,(1,1,1.1),ro=.25);cone(.4,.28,1.4,NV,(0,0,.85),p);cone(.6,.6,.17,YL,(0,0,1.5),p)
def d_ask(p):tube([(-.62,0,2.35),(-.55,0,2.95),(0,0,3.2),(.62,0,2.95),(.66,0,2.3),(.3,0,1.85),(.02,0,1.55),(0,0,1.15)],.27,'FF6F9C',p,ro=.25);ball(.27,'FF6F9C',(-.62,0,2.35),p,ro=.25);ball(.27,'FF6F9C',(0,0,1.12),p,ro=.25);ball(.34,'FF6F9C',(0,0,.35),p,ro=.25)
def d_play(p):poly([(-.8,1.05),(1.05,0),(-.8,-1.05)],.16,'FFFFFF',p,bev=.2).location=(0,0,1.2)
def d_map(p):
    for i,c in enumerate(('9ADB58','7CCBF2','FFE08A')):o=box(.85,.1,1.9,c,(-.82+i*.82,0,1.1),p,bev=.03);o.rotation_euler.z=[.35,-.35,.35][i]
    tube([(-1,-.3,.6),(-.4,-.32,1.2),(.3,-.32,.9),(.7,-.32,1.6)],.05,RD,p);ball(.22,RD,(.75,-.35,1.95),p);cone(.02,.17,.35,RD,(.75,-.35,1.7),p)
def d_bucket(p):
    cone(.72,.98,1.5,BL,(0,0,.85),p);cone(1.05,1.05,.14,'8FCBF5',(0,0,1.6),p);tube([(-1,0,1.6),(-.8,0,2.5),(.8,0,2.5),(1,0,1.6)],.05,NV,p);e=E((.1,-.1,1.75),(0,1.1,0),s=.6,p=p);fish(e)
def d_basket(p):
    cone(.8,1.1,1,'D9A05B',(0,0,.6),p);cone(1.16,1.16,.2,WD,(0,0,1.1),p);tube([(-1.05,0,1.1),(-.9,0,2.4),(.9,0,2.4),(1.05,0,1.1)],.08,WD,p)
    for a,c in(((-.5,-.2,1.35),RD),((.45,-.2,1.35),YL),((0,-.3,1.5),'FFA04D')):ball(.36,c,a,p,ro=.2)
def heart(n=40):return [(16*math.sin(a)**3/14,(13*math.cos(a)-5*math.cos(2*a)-2*math.cos(3*a)-math.cos(4*a))/14) for a in [2*math.pi*(i+.5)/n for i in range(n)]]
def candle(p,x,h=1.2,z=.5):
    cone(.45,.3,.16,YL,(x,0,z-.42),p,ro=.2);cone(.1,.14,.3,YL,(x,0,z-.22),p,ro=.2);cone(.3,.22,.2,YL,(x,0,z),p,ro=.2);cone(.17,.17,h,'FFFFFF',(x,0,z+h/2+.05),p);ball(.2,'FFB52E',(x,0,z+h+.32),p,(1,1,1.7),emit=2.5);ball(.11,'FFF3B0',(x,-.16,z+h+.24),p,(1,1,1.6),emit=4)
def rose(p,x,z,c,s=1):
    e=E((x,0,z),s=s,p=p);ball(.34,c,(0,0,0),e,(1,1,.95))
    for i in range(6):a=i*1.047;ball(.27,c,(math.cos(a)*.24,math.sin(a)*.24-.04,.04),e,(.9,.9,.85))
    tube([(math.cos(t*.7)*(.02+t*.028),-.5+t*.012,math.sin(t*.7)*(.02+t*.028)+.04) for t in range(9)],.03,'B8304F' if c!='FFC928' else 'D99410',e)
def cloud(p,z=1.2,c='FFFFFF'):
    for a in((0,0,.3,.72),(.75,0,0,.55),(-.75,0,0,.58),(.3,-.15,0,.6),(-.3,-.15,-.02,.6)):ball(a[3],c,(a[0],a[1],a[2]+z),p,ro=.8)
def d_closet(p):
    box(1.9,.9,2.6,WD,(0,0,1.45),p,bev=.12);box(2.1,1,.2,'8A5230',(0,0,2.8),p,bev=.07)
    for q in(-.45,.45):box(.8,.1,2.1,'D9985F',(q,-.45,1.45),p,bev=.08);ball(.07,YL,(q*.35,-.55,1.45),p);cone(.12,.08,.3,'8A5230',(q*1.6,0,.05),p)
def d_cup(p):
    cone(.72,.5,.18,'E3EAF2',(0,0,.1),p,ro=.12);cone(.12,.16,.8,'E3EAF2',(0,0,.55),p,ro=.12);ball(.2,YL,(0,0,.62),p,ro=.2);cone(.42,.78,1.2,'E3EAF2',(0,0,1.5),p,ro=.12);cone(.79,.79,.12,YL,(0,0,2.1),p,ro=.2);cone(.68,.68,.13,'8E2A4E',(0,0,2.12),p,ro=.1);text('א',.6,YL,(0,-.68,1.5),p,depth=.03)
def d_door(p):
    box(1.75,.25,2.9,CR,(0,.05,1.45),p,bev=.08);box(1.4,.24,2.65,'E0774F',(0,-.05,1.36),p,bev=.09)
    for z in(.8,1.95):box(.95,.12,.85,'F08E66',(0,-.17,z),p,bev=.07)
    ball(.1,YL,(.5,-.28,1.35),p,ro=.2);o=box(.14,.12,.55,YL,(.8,-.14,1.95),p,bev=.05);o.rotation_euler.y=-.25
def branch(p,x,rot,c):
    e=E((x,0,0),(0,rot,0),p=p);tube([(0,0,0),(0,0,2.5)],.06,'8A6A3A',e)
    for i in range(7):
        for q in(-1,1,0):o=ball(.26,c,(q*.26,-.12 if q==0 else 0,.55+i*.31),e,(.42 if q else .4,.18,1));o.rotation_euler.y=q*.65
def d_hadas(p):branch(p,0,0,'4FAE4A');branch(p,.1,.35,'6CC45A');branch(p,-.1,-.35,'5CBB4C')
def d_rose(p):
    tube([(0,0,0),(.08,0,.9),(0,0,1.7)],.07,'4FAE4A',p)
    for q in(-1,1):o=ball(.34,'5CBB4C',(q*.33,0,.75+q*.15),p,(1,.25,.5));o.rotation_euler.y=-q*.5
    rose(p,0,2,'FF4F6F',1.25)
def d_bouquet(p):
    for x,z,c in((-.55,1.85,PK),(.55,1.85,YL),(0,2.25,RD),(-.25,1.5,'FFFFFF'),(.3,1.5,PU)):rose(p,x,z,c,.85)
    for q in(-.85,.85):ball(.3,'5CBB4C',(q,.05,1.55),p,(1,.4,.6))
    cone(.16,.8,1.25,'8FCBF5',(0,0,.7),p);cone(.36,.36,.16,RD,(0,0,.42),p)
def d_window(p):
    box(2.2,.2,2.3,'FFFFFF',(0,0,1.25),p,bev=.12);box(1.85,.22,1.95,'8FDCFF',(0,-.02,1.25),p,bev=.05,ro=.08);box(.12,.3,1.95,'FFFFFF',(0,-.02,1.25),p,bev=.04);box(1.85,.3,.12,'FFFFFF',(0,-.02,1.25),p,bev=.04)
    for q in(-1,1):
        for i in range(3):cone(.17,.13,2.2,'FF9DB5',(q*(1.02-i*.21),-.26,1.35),p)
    cone(.06,.06,2.7,YL,(0,-.26,2.48),p).rotation_euler.y=math.pi/2;box(2.4,.5,.15,WD,(0,-.12,.05),p,bev=.05)
def d_phone(p):
    box(1.7,1.2,.75,RD,(0,0,.45),p,bev=.22);o=cone(.42,.42,.12,CR,(0,-.62,.5),p);o.rotation_euler.x=math.pi/2
    for i in range(8):a=i*.785;ball(.065,NV,(math.cos(a)*.27,-.7,.5+math.sin(a)*.27),p)
    for q in(-.35,.35):cone(.14,.1,.4,'E23B3B',(q,0,.95),p)
    tube([(-.95,0,1.12),(-.6,0,1.38),(.6,0,1.38),(.95,0,1.12)],.17,'E23B3B',p)
    for q in(-1,1):ball(.32,'E23B3B',(q*.95,0,1.08),p,(1,1,.75))
def d_dove(p):
    ball(.8,'FFFFFF',(0,0,1),p,(1.15,.75,.8));ball(.46,'FFFFFF',(-.85,0,1.6),p);cone(.13,.0,.32,'FFA04D',(-1.38,0,1.55),p,seg=14).rotation_euler.y=-math.pi/2;ball(.07,'14213D',(-1,-.4,1.68),p)
    o=ball(.62,'E6F1FC',(.15,-.5,1.15),p,(1.25,.25,.7));o.rotation_euler.y=-.35;o=ball(.5,'FFFFFF',(1.05,0,1.15),p,(1.1,.5,.3));o.rotation_euler.y=-.3;tube([(-1.35,-.05,1.45),(-1.7,-.05,1.35)],.03,'4FAE4A',p)
    for q in(0,1):o=ball(.14,'5CBB4C',(-1.55-q*.2,-.05,1.5-q*.18),p,(1.2,.4,.6))
def d_chair(p):
    box(1.4,1.3,.22,YL,(0,0,1.05),p,bev=.09);box(1.4,.2,1.5,'FFB13D',(0,.55,1.95),p,bev=.12);ball(.2,CR,(0,.42,2.1),p,(1,.3,1))
    for x in(-.55,.55):
        for y in(-.5,.5):cone(.1,.12,1,WD,(x,y,.5),p)
def d_chala(p):
    for i in range(6):
        x=-1.05+i*.42;s=.62-.13*abs(i-2.5)/1.2
        for q in(-1,1):o=ball(s,'E0954A' if (i+q)%2 else 'EBA95C',(x,q*.18-.05,.62),p,(.62,.72,.92),ro=.25);o.rotation_euler.y=q*.45
        for k in range(4):ball(.035,'FFF3D0',(x-.12+k*.08,-.3+.12*(k%2),1.05-.1*abs(i-2.5)),p,seg=8)
def d_bed(p):
    box(2.6,1.7,.4,WD,(0,0,.5),p,bev=.1);box(2.45,1.6,.35,'FFFFFF',(0,0,.82),p,bev=.14);box(1.6,1.68,.4,BL,(.42,0,.88),p,bev=.17);box(.3,1.72,.42,'BFE4FF',(-.3,0,.9),p,bev=.14);box(.75,1.1,.32,'FFF3C4',(-.85,0,1.08),p,bev=.15);box(.2,1.8,1.5,'8A5230',(-1.32,0,.85),p,bev=.1);box(.2,1.8,.95,'8A5230',(1.32,0,.6),p,bev=.1)
    for a in((.2,-.4),(.8,.1),(.35,.45),(1,-.55)):ball(.12,YL,(a[0],a[1],1.08),p,(1,1,.3))
def d_candles(p):candle(p,-.55);candle(p,.55)
def d_candle(p):candle(p,0,1.4)
def d_sofa(p):
    box(2.6,1.2,.6,PU,(0,0,.5),p,bev=.2);box(2.6,.5,1.35,'8763E0',(0,.45,1),p,bev=.22)
    for q in(-1,1):box(.5,1.3,1,'8763E0',(q*1.3,0,.65),p,bev=.22);box(1,.95,.3,'B79CF7',(q*.52,-.12,.88),p,bev=.13);o=box(.6,.22,.6,[YL,PK][q>0],(q*.7,-.0,1.25),p,bev=.12);o.rotation_euler.x=-.25
def d_plant(p):
    cone(.5,.72,.9,'E0774F',(0,0,.5),p);cone(.78,.78,.18,'F08E66',(0,0,.95),p)
    for i in range(9):a=i*.7;o=ball(.62,['5CBB4C','6CC45A','4FAE4A'][i%3],(math.cos(a)*.42,math.sin(a)*.35,1.75+.18*(i%3)),p,(.32,.14,1));o.rotation_euler=(math.sin(a)*-.6,math.cos(a)*.65,a)
def d_plate(p):
    for r,c,y in((1.15,BL,0),(1.02,'FFFFFF',-.05),(.7,'EAF4FF',-.1)):o=cone(r,r,.12,c,(0,y,1.2),p,seg=56,ro=.15);o.rotation_euler.x=math.pi/2
    for i in range(8):a=i*.785;ball(.1,PK,(math.cos(a)*.86,-.14,1.2+math.sin(a)*.86),p,(1,.3,1))
def d_kettle(p):
    ball(.95,'35C2A0',(0,0,.95),p,(1,.95,.85),ro=.15);cone(.5,.42,.16,'2AA287',(0,0,1.72),p);ball(.14,YL,(0,0,1.9),p);tube([(-.75,0,.85),(-1.2,0,1),(-1.35,0,1.55)],.15,'35C2A0',p);tube([(-.6,0,1.65),(-.5,0,2.55),(.5,0,2.55),(.6,0,1.65)],.09,NV,p);ball(.2,'FFFFFF',(-.1,-.9,.95),p,(1,.2,1))
def d_clock(p):
    o=cone(1.15,1.15,.35,WD,(0,0,1.25),p,seg=56);o.rotation_euler.x=math.pi/2;o=cone(.95,.95,.4,'FFFFFF',(0,-.02,1.25),p,seg=56);o.rotation_euler.x=math.pi/2
    for i in range(12):a=i*math.pi/6;ball(.06 if i%3 else .1,NV,(math.sin(a)*.76,-.23,1.25+math.cos(a)*.76),p)
    tube([(0,-.28,1.25),(-.3,-.28,1.6)],.06,RD,p);tube([(0,-.28,1.25),(.4,-.28,1.75)],.05,NV,p);ball(.1,YL,(0,-.3,1.25),p)
    for q in(-1,1):ball(.33,YL,(q*.7,0,2.35),p,ro=.2);cone(.1,.07,.4,NV,(q*.7,0,.1),p)
def d_cloud(p):cloud(p)
def d_rain(p):
    cloud(p,1.9,'DCEBFA')
    for x,z in((-.8,.85),(-.35,.4),(.1,.9),(.5,.35),(.9,.8)):ball(.16,BL,(x,0,z),p,(1,1,1.4),ro=.08);cone(.12,.0,.3,BL,(x,0,z+.24),p,seg=16,ro=.08)
def d_milk(p):
    cone(.62,.72,1.7,'DDF3FF',(0,0,.9),p,ro=.05);cone(.665,.735,1.35,'FFFFFF',(0,0,.76),p,ro=.3);cone(.74,.74,.08,'BFE4FF',(0,0,1.77),p,ro=.1);tube([(.15,-.1,1),(.45,-.1,2.5)],.07,RD,p)
def d_palm(p):
    tube([(0,0,0),(.18,0,.8),(.05,0,1.8)],.17,WD,p)
    for i in range(8):a=i*.785;tube([(.05,0,1.8),(.05+math.cos(a)*.7,math.sin(a)*.7,2.25),(.05+math.cos(a)*1.3,math.sin(a)*1.3,1.5)],.13,['5CBB4C','4FAE4A'][i%2],p)
    for a in((-.2,-.25),(.25,-.25),(.05,-.35)):ball(.17,'B0602C',(a[0],a[1],1.6),p)
def d_empty(p):
    cone(.8,1.1,1,'D9A05B',(0,0,.6),p);cone(1.16,1.16,.2,WD,(0,0,1.1),p);tube([(-1.05,0,1.1),(-.9,0,2.4),(.9,0,2.4),(1.05,0,1.1)],.08,WD,p)
def d_page(p):
    box(1.6,.1,2.1,'FFFFFF',(0,0,1.15),p,bev=.05)
    for i in range(5):box(1.1 if i%2 else 1.2,.04,.1,'8FB8DE',(0,-.07,1.8-i*.3),p,bev=.02)
def d_spoon(p):ball(.5,'DCE4EE',(0,0,2),p,(.85,.3,1.2),ro=.1);ball(.4,'B9C6D6',(0,-.1,2.02),p,(.85,.2,1.2),ro=.1);tube([(0,0,1.5),(0,0,.1)],.1,'DCE4EE',p,ro=.1);ball(.16,'DCE4EE',(0,0,.05),p,ro=.1)
def d_tree(p):tree(p,0,0,1.3,RD)
def d_heart(p):poly(heart(),.18,'FF4F6F',p,bev=.1,ro=.15).location=(0,0,1.2);o=ball(.17,'FFFFFF',(-.55,-.4,1.65),p,(.8,.3,1.2),ro=.1)
def d_fire(p):
    for q in(-1,1):o=cone(.17,.17,2,WD,(0,q*.08,.2),p);o.rotation_euler.y=math.pi/2+q*.2
    for x,z,s,c in((0,.95,.75,'FF7A2E'),(-.5,.75,.45,'FF7A2E'),(.5,.75,.45,'FF7A2E')):ball(s,c,(x,0,z),p,(.8,.6,1),emit=.5);cone(s*.72,.0,s*1.5,c,(x,0,z+s*1.05),p,emit=.5)
    ball(.45,YL,(0,-.35,.8),p,(.8,.5,1.1),emit=1);cone(.3,.0,.7,YL,(0,-.35,1.35),p,emit=1)
def d_ark(p):
    poly([(-1.4,.75),(1.4,.75),(1,-.1),(-1,-.1)],.5,WD,p,bev=.12).location=(0,0,.3);box(1.5,.8,.75,'F2C48A',(0,0,1.45),p,bev=.09);poly([(-1,0),(1,0),(0,.65)],.5,RD,p,bev=.07).location=(0,0,1.85);win(p,0,-.42,1.45,.32)
    for i in range(7):ball(.32,BL,(-1.5+i*.5,-.55,.0),p,(1,.8,.6),ro=.1)
def d_grapes(p):
    for r,n in enumerate((4,4,3,2,1)):
        for i in range(n):ball(.31,['8E5BE0','A070F0'][(i+r)%2],((i-(n-1)/2)*.5,-.1*(i%2),2-r*.42),p,ro=.12)
    tube([(0,0,2.2),(.1,0,2.8)],.07,WD,p);ball(.42,'5CBB4C',(.45,0,2.5),p,(1,.3,.65))
def d_book(p):
    box(1.6,.5,2.1,NV,(0,0,1.15),p,bev=.1);box(1.5,.36,1.95,'FFFDF4',(.12,0,1.15),p,bev=.03);box(1.6,.08,2.1,'3E62B8',(0,-.24,1.15),p,bev=.04);box(1.2,.05,1.7,YL,(0,-.28,1.15),p,bev=.03);box(1.1,.06,1.6,'3E62B8',(0,-.29,1.15),p,bev=.03);text('ס',1,YL,(0,-.34,1.15),p,depth=.03)
def d_sun(p):
    ball(.85,YL,(0,0,1.3),p,ro=.25);eyes(p,0,-.7,1.42,.8);smile(p,0,-.82,1.02,.95)
    for i in range(10):a=i*math.pi/5;o=cone(.22,.03,.5,'FFA53D',(math.cos(a)*1.2,0,1.3+math.sin(a)*1.2),p,seg=16);o.rotation_euler.y=math.pi/2-a
def d_flag(p):
    cone(.07,.07,2.8,WD,(-.9,0,1.4),p);ball(.13,YL,(-.9,0,2.85),p)
    for i in range(6):box(.36,.1,1.2,YL,(-.68+i*.32,math.sin(i*1.1)*.12,2.1),p,bev=.04)
    text('ד',.95,RD,(.1,-.24,2.1),p,depth=.04)
def d_shirt(p):
    poly([(-.6,-1),(.6,-1),(.6,.2),(.95,-.12),(1.32,.32),(.7,.95),(.3,1),(0,.8),(-.3,1),(-.7,.95),(-1.32,.32),(-.95,-.12),(-.6,.2)],.16,BL,p,bev=.1).location=(0,0,1.2)
    for i in range(3):ball(.07,'FFFFFF',(0,-.3,1.65-i*.4),p,(1,.5,1))
def d_boy(p):kid(p,0,False)
def d_girl(p):kid(p,0,True)
def d_alef(p):
    GO='FFC02E';Z=1.78
    def st(q,r):
        q=[(x,0,z+Z) for x,z in q];tube(q,r,GO,p,ro=.3)
        for e in(q[0],q[-1]):ball(r,GO,e,p,ro=.3)
    st([(-.86,.98),(-.45,.55),(0,0),(.45,-.55),(.9,-.98)],.31);st([(.86,1.02),(.94,.72),(.8,.3),(.34,-.12)],.25);st([(-.36,.1),(-.76,-.12),(-.96,-.55),(-.9,-1)],.25)
    for x,z in((-.42,.62),(.12,.5)):ball(.26,'FFFFFF',(x,-.27,z+Z),p,(1,.8,1),ro=.08);ball(.14,'2A6FD6',(x+.02,-.43,z+Z),p,(1,.5,1));ball(.085,'14213D',(x+.03,-.48,z+Z),p,(1,.5,1));ball(.035,'FFFFFF',(x+.07,-.52,z+Z+.06),p,emit=2)
    smile(p,-.1,-.34,Z+.08,1.1)
    for x,z in((-.72,.3),(.42,.1)):ball(.12,'FF9DB5',(x,-.26,z+Z),p,(1,.35,.8))
    for x in(-.88,.9):tube([(x,0,.85),(x,0,.2)],.11,'3F8FE8',p);ball(.24,RD,(x,-.08,.14),p,(.95,1.35,.62))
def d_search(p):
    tube([(math.cos(a*math.pi/12)*.8,0,1.6+math.sin(a*math.pi/12)*.8) for a in range(25)],.15,NV,p);o=cone(.74,.74,.08,'BDEBFF',(0,.02,1.6),p,seg=48,ro=.05);o.rotation_euler.x=math.pi/2;tube([(.6,0,1),(1.35,0,.2)],.19,YL,p);ball(.19,YL,(1.35,0,.2),p);ball(.13,'FFFFFF',(-.3,-.12,1.9),p,(.8,.3,1.2))
def d_lock(p):
    tube([(-.5,0,1.2),(-.5,0,2),(0,0,2.45),(.5,0,2),(.5,0,1.2)],.15,'B9C6D6',p,ro=.15);box(1.6,.7,1.3,YL,(0,0,.7),p,bev=.22);ball(.17,NV,(0,-.36,.85),p,(1,.4,1));cone(.12,.07,.4,NV,(0,-.34,.6),p)
def d_abba(p):
    e=E((0,0,0),p=p);cone(.95,.62,1.3,'22262F',(0,0,.5),e);poly([(-.17,0),(.17,0),(0,-.7)],.03,'FFFFFF',e,bev=.02).location=(0,-.72,1.05)
    ball(.72,'FFD9B3',(0,0,1.75),e);ball(.62,'5A3A1E',(0,-.12,1.38),e,(1,.92,.95));ball(.5,'FFD9B3',(0,-.33,1.86),e,(1.05,.75,.72));eyes(e,0,-.62,1.95,.62);smile(e,0,-.74,1.58,.8);ball(.1,'FFC49B',(0,-.76,1.78),e)
    cone(1.02,1.02,.1,'14171F',(0,0,2.25),e,seg=48);cone(.66,.6,.62,'14171F',(0,0,2.6),e,seg=40);cone(.68,.67,.14,'39435E',(0,0,2.38),e,seg=40)
def d_roof(p):
    box(1.9,1.4,.5,CR,(0,0,.1),p,bev=.1);poly([(-1.4,0),(1.4,0),(0,1.5)],.85,RD,p,bev=.12).location=(0,0,.35)
    for r in range(3):
        for i in range(5-r):ball(.17,'E04444',((i-(4-r)/2)*.42,-.95,.6+r*.36),p,(1,.4,.9))
    box(.36,.36,.9,'C9743F',(.75,.1,1.5),p,bev=.05);box(.48,.48,.14,CR,(.75,.1,1.98),p,bev=.05)
def d_hagada(p):
    e=E((0,0,1),(0,-.12,0),p=p);box(1.7,.42,2.2,'B0342F',(0,0,0),e,bev=.12);box(1.6,.34,2.05,CR,(.1,0,0),e,bev=.05);text('הגדה',.62,YL,(0,-.26,.55),e,depth=.03);cone(.12,.32,.45,YL,(0,-.26,-.25),e);cone(.05,.05,.35,YL,(0,-.26,-.5),e);cone(.22,.22,.06,YL,(0,-.26,-.7),e)
def d_hook(p):
    box(1.2,.2,1.2,WD,(0,.25,1.9),p,bev=.1);tube([(0,.05,2.2),(0,-.15,1.9),(0,-.2,1.3),(.05,-.2,.75),(.4,-.2,.45),(.78,-.2,.7),(.8,-.2,1.05)],.14,'C9D3DF',p);ball(.17,'C9D3DF',(.8,-.2,1.1),p,ro=.2);ball(.2,'C9D3DF',(0,.02,2.2),p,ro=.2)
def d_gold(p):
    for x,z in((-.62,.3),(.62,.3),(0,.92)):poly([(-.62,-.28),(.62,-.28),(.45,.28),(-.45,.28)],.42,'FFC21F',p,bev=.05,ro=.15).location=(x,0,z)
    for q in((.9,-.6,1.5),(-1,-.6,1.2)):poly(star(.26,.07,4),.02,'FFFFFF',p,bev=.02).location=q
def d_goose(p):
    ball(.9,'FFFFFF',(.2,0,.9),p,(1.15,.75,.75));ball(.4,'FFFFFF',(1.15,0,1.2),p,(1,.6,.7));tube([(-.5,0,1.1),(-.75,0,1.6),(-.7,0,2.15)],.23,'FFFFFF',p);ball(.36,'FFFFFF',(-.75,0,2.35),p);o=cone(.2,.05,.5,'FF9A3D',(-1.2,0,2.28),p);o.rotation_euler.y=-math.pi/2;ball(.075,'14213D',(-.88,-.31,2.45),p,ro=.05);ball(.5,'E6EDF5',(.4,-.55,.98),p,(1.1,.3,.6))
    for x in(-.05,.45):cone(.06,.06,.5,'FF9A3D',(x,-.1,.1),p);ball(.2,'FF9A3D',(x-.08,-.15,-.12),p,(1.2,.8,.3))
def d_echad(p):
    box(.62,.5,2.3,RD,(.15,0,1.2),p,bev=.2,ro=.25);o=box(.95,.5,.5,RD,(-.22,0,2.02),p,bev=.18,ro=.25);o.rotation_euler.y=-.6;box(1.5,.52,.45,RD,(.15,0,.12),p,bev=.16,ro=.25)
def d_chef(p):
    e=E((0,0,0),p=p);cone(.85,.5,1.1,'FFFFFF',(0,0,.45),e)
    for z in(.35,.65):ball(.07,NV,(0,-.74+z*.12,z),e)
    ball(.66,'FFD9B3',(0,0,1.5),e);ball(.52,'7A4A28',(0,-.12,1.18),e,(1,.92,.8));ball(.46,'FFD9B3',(0,-.31,1.58),e,(1.05,.75,.72));eyes(e,0,-.58,1.66,.58);smile(e,0,-.68,1.32,.75);cone(.55,.6,.5,'FFFFFF',(0,0,2.15),e,seg=40)
    for a in range(6):ball(.36,'FFFFFF',(math.cos(a*1.047)*.4,math.sin(a*1.047)*.4,2.6),e)
    ball(.45,'FFFFFF',(0,0,2.75),e);tube([(.75,-.45,.4),(.95,-.5,1.2)],.07,WD,e);ball(.2,WD,(.98,-.52,1.35),e,(1,.5,1.3))
def d_hand(p):
    c='FFCFA3';ball(.72,c,(0,0,1),p,(1,.42,1.05))
    for x,h,t in((-.5,.72,-.18),(-.17,.95,-.05),(.17,.98,.05),(.5,.8,.18)):tube([(x*.95,0,1.4),(x*.95+t*h,0,1.4+h)],.18,c,p);ball(.18,c,(x*.95+t*h,0,1.4+h),p)
    tube([(-.55,0,.9),(-1.05,-.05,1.3)],.19,c,p);ball(.19,c,(-1.05,-.05,1.3),p);cone(.5,.46,.6,BL,(0,0,.05),p);cone(.56,.56,.16,'FFFFFF',(0,0,.32),p)
def d_thread(p):
    for z in(.15,1.95):cone(.95,.95,.24,WD,(0,0,z),p,seg=40)
    cone(.6,.6,1.6,PK,(0,0,1.05),p,seg=40)
    for i in range(9):o=tube([(math.cos(a*math.pi/12)*.66,math.sin(a*math.pi/12)*.66,.38+i*.168) for a in range(25)],.085,'FF6F9C',p)
    tube([(.6,-.35,.5),(1.05,-.4,.3),(1.3,-.4,-.1),(1.7,-.4,.05)],.055,'FF6F9C',p)
def d_jug(p):
    ball(.95,'D9824A',(0,0,.95),p,(1,1,1.02));cone(.42,.36,.6,'D9824A',(0,0,1.95),p);cone(.56,.56,.14,'C06B35',(0,0,2.25),p,seg=36);cone(.5,.5,.14,'C06B35',(0,0,.03),p,seg=36);tube([(.35,0,2.1),(.95,0,2),(1.1,0,1.55),(.85,0,1.2)],.1,'C06B35',p)
    for z in(.8,1.15):tube([(math.cos(a*math.pi/12)*.97,math.sin(a*math.pi/12)*.97,z) for a in range(25)],.05,CR,p)
def d_wheat(p):
    for k,(x,r) in enumerate(((-.5,-.28),(0,0),(.5,.28))):
        e=E((x*.3,-.1*(k==1),0),(0,r,0),p=p);tube([(0,0,0),(0,0,1.5)],.05,'D9A72E',e)
        for i in range(5):
            for q in(-1,1):o=ball(.2,'F2BE3A',(q*.17,0,1.35+i*.27),e,(.6,.6,1.1));o.rotation_euler.y=q*.45
        ball(.18,'F2BE3A',(0,0,2.75),e,(.6,.6,1.2))
    box(.7,.35,.18,RD,(0,-.1,.6),p,bev=.07)
def d_lamb(p):
    for x in(-.45,.55):
        for y in(-.3,.3):cone(.13,.13,.7,'4A4038',(x,y,.2),p)
    for i,a in enumerate(((0,0,1,.72),(.55,0,1.05,.6),(-.45,0,1.05,.55),(.1,-.4,1.1,.45),(.6,-.35,.85,.4),(-.35,-.35,.85,.4),(.15,0,1.5,.5),(.65,0,1.4,.42),(1,0,1.1,.3))):ball(a[3],'FFFDF6',a[:3],p,ro=.9)
    ball(.42,'F0D3B4',(-1,-.12,1.5),p,(.9,.85,1.05));ball(.36,'FFFDF6',(-.92,-.05,1.85),p,ro=.9);eyes(p,-1.08,-.42,1.58,.42);smile(p,-1.08,-.5,1.32,.5)
    for q in(-1,1):o=ball(.2,'F0D3B4',(-1+q*.46,-.05,1.6),p,(1.2,.5,.6));o.rotation_euler.y=q*.4
def d_deer(p):
    c='C98A4B'
    for x in(-.4,.6):
        for y in(-.25,.25):cone(.12,.09,1,c,(x,y,.35),p)
    ball(.75,c,(.1,0,1.1),p,(1.15,.65,.65));ball(.2,'FFF3E0',(.98,0,1.3),p);tube([(-.55,0,1.25),(-.8,0,1.8)],.24,c,p);ball(.4,c,(-.95,-.05,2.05),p,(1.1,.85,.85));ball(.23,'F0CFA3',(-1.25,-.15,1.93),p,(1.1,.9,.8));ball(.08,'14213D',(-1.47,-.2,1.98),p,ro=.1);ball(.08,'14213D',(-1.05,-.38,2.15),p,ro=.05)
    for q in(-1,1):ball(.16,c,(-.72,q*.33,2.3),p,(1.2,.5,.7));tube([(-.85,q*.15,2.35),(-.7,q*.35,2.85),(-.8,q*.5,3.3)],.065,'7A4A28',p);tube([(-.72,q*.32,2.8),(-1.05,q*.42,3.05)],.055,'7A4A28',p)
    for a in((0,-.47,1.35),(.35,-.48,1.25),(.15,-.5,1.05),(.55,-.4,1.05)):ball(.07,'FFF3E0',a,p)
def d_tent(p):
    cone(1.75,1.8,.16,G,(0,0,-.05),p,seg=48);poly([(-1.4,0),(1.4,0),(0,1.9)],.9,'FFB347',p,bev=.06).location=(0,0,.05);poly([(-.45,0),(.45,0),(0,1.15)],.03,'7A3E12',p,bev=.03).location=(0,-1,.08);poly([(-.5,0),(-.1,0),(0,1.2)],.03,CR,p,bev=.03).location=(-.02,-1.06,.08);tube([(0,-.9,1.95),(0,-.9,2.4)],.05,WD,p);poly([(0,0),(.55,.17),(0,.34)],.02,RD,p,bev=.02).location=(.03,-.9,2.05)
def d_moon(p):
    box(2.7,.2,2.7,'2F4A8A',(0,.3,1.2),p,bev=.3);n=22;pts=[(math.cos(a)*1,math.sin(a)*1) for a in [math.radians(50+i*260/n) for i in range(n+1)]];q=[(math.cos(a)*.78+.42,math.sin(a)*.78) for a in [math.radians(292-i*224/n) for i in range(n+1)]]
    poly(pts+q,.16,'FFE27A',p,bev=.05,ro=.3).location=(-.05,-.05,1.2)
    for a in((.6,1.9,.24),(.75,.9,.17),(.15,1.35,.14)):poly(star(a[2],a[2]*.45),.04,'FFFFFF',p,bev=.03).location=(a[0],-.05,a[1])
def d_wheel(p):
    e=E((0,0,1.2),(math.pi/2,0,0),p=p);tube([(math.cos(a*math.pi/18)*1.1,math.sin(a*math.pi/18)*1.1,0) for a in range(37)],.2,WD,e);cone(.3,.3,.4,'8A5A34',(0,0,0),e);ball(.15,YL,(0,0,.22),e)
    for i in range(8):a=i*math.pi/4;tube([(math.cos(a)*.2,math.sin(a)*.2,0),(math.cos(a)*1.05,math.sin(a)*1.05,0)],.085,'D2A062',e)
def d_icecream(p):
    cone(.08,.62,1.6,'E0A458',(0,0,.7),p,seg=32)
    for a in((-.36,0,1.7,.5,PK),(.36,0,1.7,.5,CR),(0,-.05,2.25,.52,'8A5A34')):ball(a[3],a[4],a[:3],p,ro=.6)
    ball(.16,RD,(0,-.05,2.85),p,ro=.15)
def d_sea(p):
    box(2.8,.9,.7,'3FA7E8',(0,.1,.35),p,bev=.18)
    for i in range(3):
        x=-.95+i*.95;tube([(x-.45,-.4,.7),(x-.15,-.4,1.05),(x+.2,-.4,1.15),(x+.38,-.4,.92),(x+.2,-.4,.8)],.17,'6CC7FF',p);ball(.15,'FFFFFF',(x+.2,-.45,1.2),p);ball(.11,'FFFFFF',(x+.4,-.45,1.05),p)
    ball(.4,YL,(.85,.4,1.9),p,emit=.6)
def d_doll(p):
    e=E((0,0,0),p=p);cone(.95,.3,1.3,'9B7BEF',(0,0,.5),e);ball(.7,'FFD9B3',(0,0,1.7),e);ball(.75,'E8A23A',(0,.14,1.78),e,(1,.95,1));ball(.68,'FFD9B3',(0,-.05,1.66),e)
    for q in(-1,1):
        for z in(1.3,1.02,.76):ball(.19,'E8A23A',(q*.74,-.05,z),e)
        ball(.11,RD,(q*.74,-.05,.6),e);ball(.11,'FFA9B8',(q*.42,-.58,1.52),e,(1,.5,.8));tube([(q*.3,-.1,.95),(q*.72,-.35,.62)],.13,'9B7BEF',e);ball(.14,'FFD9B3',(q*.75,-.37,.58),e);ball(.1,'14213D',(q*.24,-.68,1.75),e,ro=.05)
    smile(e,0,-.72,1.45,.8)
    for x in(-.5,0,.5):ball(.1,YL,(x,-.75+abs(x)*.25,.2),e)
def d_butter(p):
    box(2.5,1.4,.16,'FFFFFF',(0,0,.08),p,bev=.07);box(1.5,.85,.62,'FFE372',(.2,0,.47),p,bev=.09)
    for x in(-.85,-.68):o=box(.12,.83,.6,'FFEB93',(x,0,.45),p,bev=.04);o.rotation_euler.y=-.25
def d_tower(p):
    cone(.85,.7,2,'E8D3A8',(0,0,1),p,seg=36);cone(.92,.92,.24,'D2B47E',(0,0,2.05),p,seg=36)
    for a in range(8):box(.3,.3,.34,'E8D3A8',(math.cos(a*.785)*.75,math.sin(a*.785)*.75,2.32),p,bev=.05)
    box(.5,.2,.8,WD,(0,-.8,.4),p,bev=.09);box(.24,.14,.42,'5B6C8F',(0,-.76,1.4),p,bev=.06);tube([(0,0,2.1),(0,0,3.1)],.05,WD,p);poly([(0,0),(.7,.22),(0,.44)],.03,BL,p,bev=.03).location=(.04,0,2.62);cone(1.3,1.35,.14,G,(0,0,-.03),p,seg=40)
def d_banana(p):
    for k in(0,1):
        e=E((0,k*.35-.2,0),(0,k*.28,0),p=p);tube([(-1.15,0,1.55),(-.95,0,.95),(-.4,0,.5),(.35,0,.45),(.95,0,.85)],.27,'FFD83D',e);ball(.27,'FFD83D',(-1.15,0,1.55),e);ball(.27,'FFD83D',(.95,0,.85),e);ball(.15,'7A5A28',(1.16,0,1.02),e);ball(.15,'7A5A28',(-1.19,0,1.82),e)
def d_lemon(p):
    o=ball(.9,'FFE03A',(0,0,1),p,(1.2,.95,.95),ro=.35);ball(.27,'FFE03A',(1.05,0,1),p);ball(.24,'FFE03A',(-1.05,0,1),p);o=ball(.45,'5CBB4C',(-1.05,-.1,1.55),p,(1,.25,.45));o.rotation_euler.y=.5;ball(.12,'FFFFFF',(-.35,-.75,1.45),p)
def d_pail(p):
    cone(.72,1,1.5,'FF8A5B',(0,0,.75),p,seg=44);tube([(math.cos(a*math.pi/18)*1,math.sin(a*math.pi/18)*1,1.5) for a in range(37)],.09,'FFFFFF',p);ball(.93,'6CC7FF',(0,0,1.44),p,(1,1,.08),ro=.1);tube([(math.cos(a*math.pi/12)*1.05,-.25,1.45+math.sin(a*math.pi/12)*1.05) for a in range(13)],.06,NV,p);ball(.13,YL,(0,-.25,2.5),p,(2,1,1))
    tube([(math.cos(a*math.pi/18)*.87,math.sin(a*math.pi/18)*.87,.8) for a in range(37)],.05,YL,p)
ALL={k[2:]:v for k,v in list(globals().items()) if k.startswith('d_')}
if __name__=='__main__':
    want=sys.argv[1:] or list(ALL)
    W=bpy.data.worlds.new('w');S.world=W;W.use_nodes=True;W.node_tree.nodes['Background'].inputs[0].default_value=srgb('EAF4FF');W.node_tree.nodes['Background'].inputs[1].default_value=.75
    def sun(rot,en,c,ang):
        l=bpy.data.lights.new('s','SUN');l.energy=en;l.color=srgb(c)[:3];l.angle=ang;o=bpy.data.objects.new('s',l);o.rotation_euler=rot;link(o)
    sun((math.radians(48),0,math.radians(-34)),3.2,'FFF0D6',.35);sun((math.radians(-60),0,math.radians(30)),1.4,'BFD8FF',.4)
    cam=bpy.data.cameras.new('c');cam.type='ORTHO';co=bpy.data.objects.new('c',cam);link(co);S.camera=co;co.rotation_euler=(math.radians(76),0,math.radians(-0))
    S.render.engine='CYCLES';S.cycles.samples=24;S.cycles.use_denoising=True;S.cycles.max_bounces=4;S.render.film_transparent=True;S.render.resolution_x=S.render.resolution_y=320
    S.view_settings.view_transform='Khronos PBR Neutral';S.view_settings.exposure=.15;S.render.image_settings.file_format='PNG';S.render.image_settings.color_mode='RGBA'
    keep=set(bpy.data.objects);os.makedirs('/home/claude/bl/ic',exist_ok=True)
    for n in want:
        r_=E((0,0,0),(0,0,math.radians(0 if n in('letter','nikud','star','coin','memory','target','ask','play') else 18)));ALL[n](r_);bpy.context.view_layer.update()
        inv=co.matrix_world.to_3x3().inverted();dg=bpy.context.evaluated_depsgraph_get();xs=[];ys=[];zz=[]
        for o in bpy.data.objects:
            if o in keep or o.type not in('MESH','CURVE'):continue
            ev=o.evaluated_get(dg)
            for c in ev.bound_box:v=ev.matrix_world@Vector(c);q=inv@v;xs.append(q.x);ys.append(q.y);zz.append(q.z)
        cx,cy=(min(xs)+max(xs))/2,(min(ys)+max(ys))/2;cam.ortho_scale=max(max(xs)-min(xs),max(ys)-min(ys))*1.05;co.location=co.matrix_world.to_3x3()@Vector((cx,cy,max(zz)+5))
        S.render.filepath=f'/home/claude/bl/ic/{n}.png';t=time.time();bpy.ops.render.render(write_still=True);print('I',n,round(time.time()-t,1),flush=True)
        for o in list(bpy.data.objects):
            if o not in keep:bpy.data.objects.remove(o,do_unlink=True)
