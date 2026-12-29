import json,math,sys
sys.path.insert(0,'/home/user/hondar-kutxa/ftc-robot-lab/games/swerve-module'); sys.dont_write_bytecode=True
import check_design as cd, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle,Circle,Polygon
from build123d import Box,Location
D='/home/user/hondar-kutxa/ftc-robot-lab/teams/outreach/swerve-module/designs/ring-drive-axis-sensor'
c=json.load(open(D+'/design.json')); ax=c['axis'][0]
col=dict(motor='#8a8a8a',motor_part='#8a8a8a',servo='#4477cc',servo_part='#88aadd',sensor='#22aa55',sensor_part='#22aa55',magnet='#dd2222',wheel='#333333',bearing='#ee9922',shaft='#aa44aa',gear='#44bbbb',belt='#111111',printed='#d9c9a3',plug='#ff88aa',fastener='#666666')
plt.rcParams['svg.fonttype']='none'
fig,(a1,a2)=plt.subplots(1,2,figsize=(17,10),facecolor='white',gridspec_kw=dict(width_ratios=[1,1]))
slab=Location((ax,50,80))*Box(0.2,200,200)
for p in c['parts']:
    s=cd.solid(p); b=s.bounding_box(); g=p['group']
    hit=(s & slab) if b.min.X<=ax<=b.max.X else None
    if hit and hit.solids():
        for q in hit.solids():
            bb=q.bounding_box(); a1.add_patch(Rectangle((bb.min.Y,bb.min.Z),bb.max.Y-bb.min.Y,bb.max.Z-bb.min.Z,fc=col[g],ec='black',lw=.4,zorder=3 if g in('shaft','fastener','magnet') else 2))
    elif g in ('motor','motor_part','servo','belt') or p['name'] in('jack_gear','jp_teeth','mp_teeth','servo_pulley','jack_shaft'):
        a1.add_patch(Rectangle((b.min.Y,b.min.Z),b.max.Y-b.min.Y,b.max.Z-b.min.Z,fill=False,ec=col[g],ls='--',lw=1,zorder=5))
for p in sorted(c['parts'],key=lambda p:p['at'][2]):
    g=p['group']; x,y=p['at'][:2]
    if g=='fastener' and not p['name'].startswith(('frame','mot','srv_scr')): continue
    kw=dict(fill=False,ec=col[g] if g!='printed' else '#a08850',lw=1)
    if p['shape'] in('cyl','tube') and p.get('axis','z')=='z':
        a2.add_patch(Circle((x,y),p['d']/2,**kw))
    elif p['shape']=='box':
        w,h=p['size'][:2]; t=math.radians(p.get('rot',[0,0,0])[2])
        a2.add_patch(Polygon([(x+dx*math.cos(t)-dy*math.sin(t),y+dx*math.sin(t)+dy*math.cos(t)) for dx,dy in((-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2))],**kw))
    else:
        b=cd.solid(p).bounding_box(); a2.add_patch(Rectangle((b.min.X,b.min.Y),b.max.X-b.min.X,b.max.Y-b.min.Y,**kw))
a2.add_patch(Rectangle((0,0),100,100,fill=False,ec='red',lw=1.5,ls='-.')); a2.add_patch(Circle((ax,ax),34.36,fill=False,ec='black',ls=':'))
a2.plot(ax,ax,'r+',ms=14)
a1.axhline(0,color='black'); a1.axhline(10,color='red',lw=.7,ls=':'); a1.axhline(150,color='red',lw=.7,ls=':')
a1.axvline(ax,color='red',lw=.7,ls='-.'); a1.axvline(0,color='red',lw=.7); a1.axvline(100,color='red',lw=.7)
def labels(a,items,x_text,ha):
    for txt,xy,ty in items:
        a.annotate(txt,xy=xy,xytext=(x_text,ty),ha=ha,va='center',fontsize=9,arrowprops=dict(arrowstyle='-',lw=.6,color='#444'),zorder=10)
labels(a1,[('sensor bridge',(ax+20,149),157),('AS5600 board',(ax+9,145),145),('magnet 6x2.5',(ax+2,139),136),('neck pulley (steer belt)',(ax+8,133),128),
 ('6003 frame bearing, upper',(ax+15,124),119),('6003 frame bearing, lower',(ax+15,110),109),('6003 ring bearing',(ax+15,97),99),('ring gear 40T + 24T, one print',(ax+23,93),89),
 ('pod pinion 15T',(ax+31,76),77),('608 (A)',(ax+33,67),66),('crown pinion 14T + set screw',(ax+31,52),53),('608 (C)',(ax+33,41),41),('right fork arm',(ax+22,30),27),('floor gap 10',(ax+40,10),14)],110,'left')
labels(a1,[('M3x50 up the neck',(ax,100),113),('neck 17 mm, part of pod deck',(ax-6,90),86),('pod deck',(ax-15,68),72),('crown teeth 32T',(ax+16,50),58),('axle: 5 hex, two 608',(ax-9,32),32),('left fork arm',(ax-17,45),45),('wheel 64 x 25, TPU tyre',(ax-10,8),8),
 ('motor (behind, dashed)',(70,100),100),('jackshaft gear (behind)',(68,96),125)],-12,'right')
a1.set_xlim(-60,170); a1.set_ylim(-5,165); a1.set_aspect('equal'); a1.set_title('Section through the steering axis (y-z plane at x = 38), mm')
labels(a2,[('motor, shaft up',(88,88),92),('drive belt 160, 20T:20T',(50,77),76),('servo MG995',(92,20),14),('steering belt 160, 36T:30T',(62,48),50)],112,'left')
labels(a2,[('jackshaft + 22T gear',(12,68),72),('neck pulley / sensor',(32,40),48),('wheel sweep r34.4',(13,18),20),('100 mm square\n(corner at 0,0)',(0,3),3)],-8,'right')
a2.set_xlim(-45,150); a2.set_ylim(-12,115); a2.set_aspect('equal'); a2.set_title('Top view, mm (x, y from the robot corner)')
plt.tight_layout(); plt.savefig(D+'/sketch.svg',facecolor='white'); plt.savefig('sketch.png',dpi=90,facecolor='white')
