import json, math, sys
sys.path.insert(0,'/home/user/hondar-kutxa/ftc-robot-lab/games/swerve-module')
sys.dont_write_bytecode=True
from check_design import belt_centre
OUT='/home/user/hondar-kutxa/ftc-robot-lab/teams/outreach/swerve-module/designs/ring-drive-axis-sensor'
P=dict(axis=38.0, D=64.0, W=25.0, mod=1.25, ringT=24, podT=15, cpT=14, crownT=32, upT=40, jackT=22,
       drvT=20, srvT=36, neckT=30, motor=(77.3,81.0), cart=76/21)
import os
P.update(json.loads(os.environ.get('VAR','{}'))); OUT=os.environ.get('OUT',OUT)
m=P['mod']; R=P['ringT']*m/2; rp=P['podT']*m/2; rcp=P['cpT']*m/2; rc=P['crownT']*m/2
R2=P['upT']*m/2; rj=P['jackT']*m/2; e=R+rp; J=R2+rj
ax=P['axis']; A=(ax,ax); z0=P['D']/2; W=P['W']; M=P['motor']
pr=lambda t:t*2/(2*math.pi)          # GT2 pitch radius
Cd=belt_centre(160,P['drvT'],P['drvT']); Cs=belt_centre(160,P['neckT'],P['srvT'])
# jackshaft: J from the axis, Cd from the motor
d=math.dist(A,M); phi=math.atan2(M[1]-ax,M[0]-ax)+math.acos((J*J+d*d-Cd*Cd)/(2*J*d))
Jk=(ax+J*math.cos(phi), ax+J*math.sin(phi))
S=(ax+math.sqrt(Cs**2-1), ax-1)      # servo shaft
parts=[]
def add(name,group,shape,at,body=None,steers=False,ok=None,**kw):
    p=dict(name=name,group=group,shape=shape,at=[round(v,3) for v in at],**kw)
    if steers:p['steers']=True
    p['_body']=body; p['ok_with']=dict(ok or {}); parts.append(p); return p
def box(n,g,x,y,z,**kw): add(n,g,'box',[(x[0]+x[1])/2,(y[0]+y[1])/2,(z[0]+z[1])/2],size=[round(x[1]-x[0],3),round(y[1]-y[0],3),round(z[1]-z[0],3)],**kw)
def cyl(n,g,xy,z,d,**kw): add(n,g,'cyl',[*xy,(z[0]+z[1])/2],d=round(d,3),len=round(z[1]-z[0],3),**kw)
def tube(n,g,xy,z,d,h,**kw): add(n,g,'tube',[*xy,(z[0]+z[1])/2],d=round(d,3),hole=round(h,3),len=round(z[1]-z[0],3),**kw)
def hexs(n,xy,z,**kw): add(n,'shaft','hex',[*xy,(z[0]+z[1])/2],flats=5,len=round(z[1]-z[0],3),**kw)
def pod(dx,dy): return (ax+dx,ax+dy)

# ---- screws: axis screw from seat; d=+1 points to +axis
def screw(n,seat,length,axis='z',sign=-1,head=3.0,hd=5.5,**kw):
    i='xyz'.index(axis)
    for tag,a,b,dia in (('h',0,-head,hd),('s',0,length,3.0)):
        c=list(seat); c[i]+=sign*(a+b)/2
        add(n+'_'+tag,'fastener','cyl',c,d=dia,len=abs(b-a),axis=axis,**kw)
def insert(n,at,axis='z',**kw): add(n,'fastener','tube',at,d=4.6,hole=3.0,len=5.7,axis=axis,**kw)
def j(*bodies): return {b:'screw, insert or clearance hole in this part' for b in bodies}

# ---------------- wheel ----------------
add('tyre_and_hub','wheel','tube',[ax,ax,z0],d=P['D'],hole=22.0,len=W,axis='y',body='wheel',steers=True)
yc=e-rcp                                     # crown pitch plane from wheel centre
add('crown_disc','gear','tube',[ax,ax+(12.5+yc-1.25)/2,z0],d=2*rc+4,hole=2*rc-4,len=yc-1.25-12.5,axis='y',body='wheel',steers=True)
add('crown_teeth','gear','tube',[ax,ax+yc,z0],d=2*rc+4,hole=2*rc-4,len=2.5,axis='y',body='wheel',steers=True,ok={'crown_pinion':'face gear mesh'})
for s,n in ((-1,'left'),(1,'right')):
    add(f'wheel_brg_{n}','bearing','tube',[ax,ax+s*9,z0],d=22,hole=8,len=7,axis='y',steers=True)
add('axle','shaft','hex',[ax,ax+2,z0],flats=5,len=40,axis='y',steers=True)
add('hub_shoulder','printed','tube',[ax,ax,z0],d=22,hole=19,len=11,axis='y',body='wheel',steers=True)
# ---------------- forks ----------------
# left arm
box('armL_plate','printed',(ax-12,ax+12),(ax-20,ax-13.5),(26,65.5),body='armL',steers=True,ok={'axle':'blind hex socket'})
box('armL_ledge','printed',(ax-12,ax+12),(ax-31,ax-20),(58,65.5),body='armL',steers=True)
add('armL_boss','printed','tube',[ax,ax-13,z0],d=11,hole=5.8,len=1,axis='y',body='armL',steers=True)
add('armL_stub','printed','tube',[ax,ax-9,z0],d=8,hole=5.8,len=7,axis='y',body='armL',steers=True)
# right arm
for s in (-1,1):
    x=sorted((ax+s*11,ax+s*18.5))
    box(f'armR_leg{s}','printed',x,(ax+18,ax+26),(26,65.5),body='armR',steers=True)
    x=sorted((ax+s*11,ax+s*12.3))
    box(f'armR_Cwall{s}','printed',x,(ax+17,ax+30.5),(38,45),body='armR',steers=True)
    p0=(ax+s*11.6,ax+30.3); p1=(ax+s*3.6,ax+e+11.2)
    add(f'armR_Carc{s}','printed','box',[(p0[0]+p1[0])/2,(p0[1]+p1[1])/2,41.5],size=[round(math.dist(p0,p1),3),1.0,7],rot=[0,0,round(math.degrees(math.atan2(p1[1]-p0[1],p1[0]-p0[0])),3)],body='armR',steers=True)
box('armR_web','printed',(ax-18.5,ax+18.5),(ax+18,ax+24),(26,35),body='armR',steers=True,ok={'axle':'blind hex socket'})
box('armR_floor','printed',(ax-10,ax+10),(ax+17,ax+34.6),(35,38),body='armR',steers=True)
box('armR_Cback','printed',(ax-4,ax+4),(ax+e+11,ax+e+11.5),(38,45),body='armR',steers=True)
add('armR_boss','printed','tube',[ax,ax+15.25,z0],d=11,hole=5.8,len=5.5,axis='y',body='armR',steers=True)
box('armR_bossblock','printed',(ax-9,ax+9),(ax+13,ax+18),(22,z0-2.9),body='armR',steers=True)
box('armR_bosstop','printed',(ax-9,ax+9),(ax+13,ax+18),(z0+2.9,37),body='armR',steers=True)
box('armR_bossL','printed',(ax-9,ax-5.5),(ax+13,ax+18),(z0-2.9,z0+2.9),body='armR',steers=True)
box('armR_bossR','printed',(ax+5.5,ax+9),(ax+13,ax+18),(z0-2.9,z0+2.9),body='armR',steers=True)
add('armR_stub','printed','tube',[ax,ax+9,z0],d=8,hole=5.8,len=7,axis='y',body='armR',steers=True)
tube('armR_Alip','printed',pod(0,e),(62,63.5),22.4,19,body='armR',steers=True)
# ---------------- side shaft ----------------
C=pod(0,e)
tube('brg_C','bearing',C,(38,45),22,8,steers=True)
tube('cp_boss_low','gear',C,(45,48.5),11,5.8,body='crown_pinion',steers=True)
tube('cp_journal_low','gear',C,(38,45),8,5.8,body='crown_pinion',steers=True)
tube('crown_pinion','gear',C,(48.5,55.5),2*rcp,5.8,body='crown_pinion',steers=True)
tube('cp_boss_up','gear',C,(55.5,63.5),18,5.8,body='crown_pinion',steers=True)
tube('cp_journal_up','gear',C,(63.5,66.5),8,5.8,body='crown_pinion',steers=True)
tube('brg_A','bearing',C,(63.5,70.5),22,8,steers=True)
tube('pp_journal','gear',C,(66.5,70.5),8,5.8,body='pod_pinion',steers=True)
tube('pp_boss','gear',C,(70.5,72),11,5.8,body='pod_pinion',steers=True)
tube('pod_pinion','gear',C,(72,80),2*rp,5.8,body='pod_pinion',steers=True)
tube('pp_stub','gear',C,(80,88.5),14,5.8,body='pod_pinion',steers=True)
cyl('pp_cap','gear',C,(88.5,89.3),14,body='pod_pinion',steers=True)
hexs('side_shaft',C,(38,88.5),steers=True)
insert('ins_cp',[C[0],C[1]+5.65,59.3],'y',steers=True,ok={'cp_boss_up':'heat-set insert'})
screw('set_cp',[C[0],C[1]+8.5,59.3],6,'y',-1,steers=True,ok={'ins_cp':'thread','cp_boss_up':'thread','side_shaft':'tip on the flat'})
# ---------------- pod deck and neck ----------------
pd=dict(body='poddeck',steers=True)
box('pd_mid','printed',(ax-17,ax+17),(ax-22,ax+11.5),(65.5,71.3),**pd)
for s in (-1,1):
    box(f'pd_side{s}','printed',sorted((ax+s*11,ax+s*18.5)),(ax+11.5,ax+31),(65.5,71.3),**pd)
box('pd_Aback','printed',(ax-4,ax+4),(ax+e+11,ax+e+11.5),(65.5,71.3),**pd)
box('pd_Abridge','printed',(ax-11,ax+11),(ax+e+6,ax+e+7.5),(70.5,71.3),**pd)
box('pd_Abridge_c','printed',(ax-4,ax+4),(ax+e+7.5,ax+e+11),(70.5,71.3),**pd)
box('pd_Abridge2','printed',(ax-11,ax+11),(ax+11.5,ax+e-6),(70.5,71.3),**pd)
box('pd_left','printed',(ax-14,ax+14),(ax-32.5,ax-22),(65.5,71.3),**pd)
tube('neck_low','printed',A,(65.5,83),19,6.2,**pd)
tube('neck_mid','printed',A,(83,92),19,3.3,**pd)
tube('neck_top','printed',A,(92,128.8),16.9,3.3,**pd)
# arm screws
for n,dx,dy,arm in (('aL1',-8,-27.5,'armL_ledge'),('aL2',8,-27.5,'armL_ledge'),('aR1',-14.75,22,'armR_leg-1'),('aR2',14.75,22,'armR_leg1')):
    insert('ins_'+n,[ax+dx,ax+dy,65.5-2.9],steers=True,ok={arm:'heat-set insert'})
    screw('scr_'+n,[ax+dx,ax+dy,71.3],10,steers=True,ok={arm:'thread',f'ins_{n}':'thread',**{k:'clearance hole' for k in ('pd_mid','pd_left','pd_side-1','pd_side1')}})
# ---------------- ring ----------------
tube('ring_teeth','gear',A,(72,80),2*R,20,body='ring',ok={'pod_pinion':'gear mesh'})
tube('ring_sleeve','gear',A,(80,86),25,20,body='ring')
tube('ring_cone1','gear',A,(86,88),29,20,body='ring')
tube('ring_cone2','gear',A,(88,90),34,26,body='ring')
tube('ring_cone3','gear',A,(90,91.9),41,31,body='ring')
tube('ring_gear','gear',A,(91.9,102.2),2*R2,35,body='ring',ok={'jack_gear':'gear mesh'})
tube('ring_lip','gear',A,(102.2,103.2),2*R2,31.5,body='ring')
tube('brg_ring','bearing',A,(92,102),35,17,ok={})
tube('spacer1','printed',A,(102,105.5),22,17.1,steers=True)
tube('brg_neck_low','bearing',A,(105.5,115.5),35,17)
tube('spacer2','printed',A,(115.5,119),22,17.1,steers=True)
tube('brg_neck_up','bearing',A,(119,129),35,17)
# ---------------- neck pulley, magnet, screw ----------------
tube('neck_pulley_hub','printed',A,(129,130.6),2*pr(P['neckT']),3.3,body='neckpulley',steers=True)
tube('neck_pulley','gear',A,(130.6,137.4),2*pr(P['neckT']),4.0,body='neckpulley',steers=True,ok={'belt':'teeth'})
tube('neck_pulley_top','printed',A,(137.4,139.8),19,6.1,body='neckpulley',steers=True)
add('magnet','magnet','cyl',[ax,ax,138.55],d=6,len=2.5,steers=True)
insert('ins_neck',[ax,ax,131.9],steers=True,ok={'neck_pulley':'heat-set insert','neck_pulley_hub':'heat-set insert'})
screw('neck_screw',[ax,ax,83],50,sign=1,steers=True,ok={'ins_neck':'thread','neck_top':'clearance','neck_mid':'clearance','neck_low':'counterbore','pd_mid':'counterbore','neck_pulley':'bore','neck_pulley_hub':'bore'})
# ---------------- jackshaft ----------------
tube('jack_gear','gear',Jk,(92.5,100.5),2*rj,5.8,body='jack_gear')
tube('jg_hub','gear',Jk,(100.5,105.5),18,5.8,body='jack_gear')
tube('jg_journal','gear',Jk,(105.5,113),8,5.8,body='jack_gear')
tube('brg_jack_low','bearing',Jk,(106,113),22,8)
tube('brg_jack_up','bearing',Jk,(118.5,125.5),22,8)
tube('jp_journal','gear',Jk,(118.5,125.5),8,5.8,body='jack_pulley')
tube('jp_hub','gear',Jk,(125.5,136.6),18,5.8,body='jack_pulley')
tube('jp_teeth','gear',Jk,(136.6,143.4),2*pr(P['drvT']),5.8,body='jack_pulley',ok={'belt':'teeth'})
cyl('jp_cap','gear',Jk,(143.4,144.4),14,body='jack_pulley')
hexs('jack_shaft',Jk,(92.5,143.4))
def radial(n,c,z,body,hub,shaft):
    insert('ins_'+n,[c[0]-5.65,c[1],z],'x',ok={hub:'heat-set insert'})
    screw('set_'+n,[c[0]-8.5,c[1],z],6,'x',1,ok={'ins_'+n:'thread',hub:'thread',shaft:'tip on the flat'})
radial('jg',Jk,102.6,'jack_gear','jg_hub','jack_shaft')
radial('jp',Jk,131,'jack_pulley','jp_hub','jack_shaft')
# ---------------- motor, its pulley ----------------
add('motor','motor','hex',[*M,75],flats=38,len=100)
cyl('motor_boss','motor_part',M,(125,131),22,ok={'motor_shaft':'hex socket','set_boss':'kit set screw hole'})
tube('mp_hub','gear',M,(131.3,136.6),18,5.8,body='motor_pulley')
tube('mp_teeth','gear',M,(136.6,143.4),2*pr(P['drvT']),5.8,body='motor_pulley',ok={'belt':'teeth'})
cyl('mp_cap','gear',M,(143.4,144.4),14,body='motor_pulley')
hexs('motor_shaft',M,(121.5,143.4),ok={'motor':'output socket'})
radial('mp',M,134,'motor_pulley','mp_hub','motor_shaft')
screw('set_boss',[M[0],M[1]-8.2,126.7],6,'y',1,head=0.1,hd=3,ok={'motor_boss':'set screw in the boss','motor_shaft':'tip on the flat'})
for s,dy in ((0,13.5),(1,-13.5)):
    box(f'plug_motor{s}','plug',(M[0]-4.5,M[0]+4.5),(M[1]+dy-4.5,M[1]+dy+4.5),(10,25))
# ---------------- servo ----------------
sx,sy=S
sk={'servo_ears':'same servo'}
box('servo','servo',(sx-10,sx+10),(sy-30,sy+10),(84,127),ok={'servo_ears':'same servo','servo_spline':'same servo'})
box('servo_ears','servo_part',(sx-10,sx+10),(sy-37,sy+17),(114.2,117))
cyl('servo_spline','servo_part',S,(127,131),6,ok={'servo_horn':'25T spline'})
tube('servo_horn','servo_part',S,(128,131),20,6,ok={'servo_pulley':'horn screws'})
tube('servo_pulley','gear',S,(131,137.6),2*pr(P['srvT']),6,ok={'belt':'teeth'})
box('plug_servo','plug',(sx-4,sx+4),(sy+10,sy+25),(86,90))
# ---------------- belts ----------------
def run(n,c1,r1,c2,r2,z):
    L=math.dist(c1,c2); th=math.atan2(c2[1]-c1[1],c2[0]-c1[0]); beta=math.asin((r1-r2)/L)
    for s,tag in ((1,'a'),(-1,'b')):
        ang=th+s*(math.pi/2-beta)
        p1=(c1[0]+(r1+0.7)*math.cos(ang),c1[1]+(r1+0.7)*math.sin(ang)); p2=(c2[0]+(r2+0.7)*math.cos(ang),c2[1]+(r2+0.7)*math.sin(ang))
        add(n+tag,'belt','box',[(p1[0]+p2[0])/2,(p1[1]+p2[1])/2,z],size=[round(math.dist(p1,p2),3),1.3,6],rot=[0,0,round(math.degrees(math.atan2(p2[1]-p1[1],p2[0]-p1[0])),3)])
run('belt_drive',M,pr(P['drvT']),Jk,pr(P['drvT']),140)
run('belt_steer',A,pr(P['neckT']),S,pr(P['srvT']),134.1)
# ---------------- fixed deck (one print) ----------------
dk=dict(body='deck')
tube('dk_housing','printed',A,(105.5,129),42,35,**dk)
tube('dk_lip','printed',A,(115.5,119),35,31,**dk)
tube('dk_jackhouse','printed',Jk,(106,125.5),27,22,**dk)
tube('dk_jackcollar','printed',Jk,(125.5,129),27,24,**dk)
tube('dk_jacklip','printed',Jk,(113,118.5),22,18,**dk)
box('dk_wallx','printed',(0,3),(0,58),(105.5,129),**dk)
box('dk_wally','printed',(0,73),(0,3),(105.5,129),**dk)
box('dk_corner','printed',(3,12),(3,12),(105.5,129),**dk)
def rib(n,p,q,w,z):
    add(n,'printed','box',[(p[0]+q[0])/2,(p[1]+q[1])/2,(z[0]+z[1])/2],size=[round(math.dist(p,q),3),w,z[1]-z[0]],rot=[0,0,round(math.degrees(math.atan2(q[1]-p[1],q[0]-p[0])),3)],**dk)
def toward(a,b,r): t=r/math.dist(a,b); return (a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t)
rib('dk_rib_corner',(8,8),toward(A,(8,8),19.5),9,(105.5,129))
rib('dk_rib_jack',toward(A,Jk,19.5),toward(Jk,A,12.5),10,(105.5,129))
rib('dk_rib_wall',(2,56),toward(A,(2,56),19.5),6,(105.5,129))
rib('dk_rib_x',toward(A,(70,52),19.5),(70,52),8,(105.5,129))
box('dk_cross','printed',(68,94.2),(54.5,60),(93,129),**dk)
box('dk_motorpost_l','printed',(48,55.5),(54,72),(105.5,129),**dk)
box('dk_rib_motor','printed',(55.5,70),(52,60),(105.5,129),**dk)
tube('dk_motorplate','printed',M,(125,129),38,25.5,**dk)
box('dk_mp_tie','printed',(52,62),(63,75),(125,129),**dk)
box('dk_mp_tie2','printed',(70,90),(55,62),(125,129),**dk)
rib('dk_rib_back',(50,70),(52,96),6,(105.5,129))
rib('dk_rib_back2',toward(Jk,(3,96),12.5),(3,96),7,(105.5,129))
box('dk_cross_pad','printed',(94.2,99.8),(54.5,60),(107,129),**dk)
box('dk_back_pad','printed',(3,54),(96,99.8),(107,129),**dk)
box('dk_back','printed',(3,54),(92,96),(105.5,129),**dk)
for n,y in (('a',(0,7)),('b',(47,54.5))):
    box('dk_ledge_'+n,'printed',(sx-10,sx+10),y,(105.5,114.2),**dk)
box('dk_ledge_tie','printed',(68,sx-10),(0,7),(105.5,114.2),**dk)
box('dk_ledge_tie2','printed',(sx-10,98),(54,55),(105.5,114.2),**dk)
for n,y in (('a',(ax-26,ax-17.6)),('b',(ax+17.6,ax+26))):
    box('dk_pad_'+n,'printed',(ax-4.5,ax+4.5),y,(119,129),**dk)
# frame mounting flanges and screws (frame's inserts sit under them)
for n,(x,y) in enumerate(((97.2,3.0),(97.0,57.2),(3.0,97.0),(50,97.0))):
    box(f'dk_flange{n}','printed',(x-2.8,x+2.8),(y-2.8,y+2.8),(93,101),**dk)
    screw(f'frame_scr{n}',[x,y,93],12,sign=1,ok={f'dk_flange{n}':'clearance hole'})
# ties from the flanges up to the deck
box('dk_col0','printed',(66,94.4),(0,5.8),(93,100),**dk)
box('dk_col0up','printed',(66,74),(0,5.8),(100,105.5),**dk)
box('dk_col2','printed',(0,6),(91,94.2),(93,105.5),**dk)
box('dk_col3','printed',(46,54),(91,94.2),(93,105.5),**dk)
# servo screws
for i,(dx,y) in enumerate(((-5,sy-33.5),(5,sy-33.5),(-5,sy+13.5),(5,sy+13.5))):
    screw(f'srv_scr{i}',[sx+dx,y,117],16,ok={'servo_ears':'ear hole','dk_ledge_a':'slot','dk_ledge_b':'slot',f'srv_nut{i}':'thread',f'srv_wash{i}':'washer'})
    tube(f'srv_wash{i}','fastener',(sx+dx,y),(105,105.5),7,3.2)
    tube(f'srv_nut{i}','fastener',(sx+dx,y),(101,105),6,3.0)
# motor screws, slotted holes
for i,a in enumerate((30,150,210,330)):
    screw(f'mot_scr{i}',[M[0]+16*math.cos(math.radians(a)),M[1]+16*math.sin(math.radians(a)),129],8,ok={'dk_motorplate':'slot','motor':'thread in motor face','dk_mp_tie':'slot','dk_mp_tie2':'slot'})
# ---------------- sensor bridge ----------------
br=dict(body='bridge')
for n,s in (('a',-1),('b',1)):
    y=ax+s*22
    box(f'br_post_{n}','printed',(ax-4,ax+4),(y-4,y+4),(129,145.6),**br)
    insert(f'ins_br_{n}',[ax,y,126.1],ok={f'dk_pad_{n}':'heat-set insert','dk_housing':'heat-set insert'})
    screw(f'br_scr_{n}',[ax,y,148.6],25,ok={f'br_post_{n}':'clearance hole','br_bar':'counterbore',f'ins_br_{n}':'thread',f'dk_pad_{n}':'thread','dk_housing':'thread'})
box('br_bar','printed',(ax-7,ax+7),(ax-26,ax+26),(145.6,151.6),**br)
box('sensor','sensor',(ax-11,ax+11),(ax-11,ax+11),(144,145.6),ok={'sensor_chip':'same board'})
box('sensor_chip','sensor_part',(ax-2.5,ax+2.5),(ax-2,ax+2),(142.25,144))
for i,s in enumerate((-1,1)):
    insert(f'ins_sn{i}',[ax,ax+s*8.5,148.5],ok={'br_bar':'heat-set insert'})
    screw(f'sn_scr{i}',[ax,ax+s*8.5,144],6,sign=1,head=2.0,ok={'sensor':'board hole',f'ins_sn{i}':'thread','br_bar':'thread'})
box('plug_sensor','plug',(ax-26,ax-11),(ax-4,ax+4),(143,146))

for a,bs in (('spacer1',('brg_ring','brg_neck_low')),('spacer2',('brg_neck_low','brg_neck_up'))):
    for p in parts:
        if p['name']==a: p['ok_with'].update({x:'clamps the inner race' for x in bs})
# ---- joints: solids of one printed part may overlap each other
for p in parts:
    if p['_body']:
        for q in parts:
            if q is not p and q['_body']==p['_body']: p['ok_with'][q['name']]='same printed part'
    if p['name'].startswith(('scr_','frame_scr','srv_scr','mot_scr','br_scr','sn_scr','neck_screw','set_')):
        stem=p['name'].rsplit('_',1)[0]
        for t in ('_h','_s'):
            p['ok_with'][stem+t]='one screw'
vol={}
for p in parts:
    b=p['_body'] or p['name']
    s=p['shape']
    v=(p['size'][0]*p['size'][1]*p['size'][2] if s=='box' else math.pi/4*(p['d']**2-p.get('hole',0)**2)*p['len'] if s in('cyl','tube') else 0)
    vol[b]=vol.get(b,0)+v
g=lambda *b,f=0.55: round(sum(vol[x] for x in b)*f*1.27/1000,1)
for p in parts:
    del p['_body']
    if not p['ok_with']: del p['ok_with']

pieces=[]; 
def pc(what,kind,qty=1,part=None,grams=None,reason=None):
    d=dict(what=what,kind=kind,qty=qty)
    if part:d['part']=part
    if grams is not None:d['grams']=grams
    if reason:d['reason']=reason
    pieces.append(d)
pc('fixed deck','printed',grams=g('deck'))
pc('sensor bridge','printed',grams=g('bridge'))
pc('pod deck with neck','printed',grams=g('poddeck',f=0.8))
pc('left fork arm','printed',grams=g('armL',f=0.8))
pc('right fork arm','printed',grams=g('armR',f=0.8))
pc('wheel hub with crown gear','printed',grams=g('wheel',f=0.3))
pc('TPU tyre','printed',grams=round(math.pi*(32**2-28**2)*25*1.21/1000,1))
pc('crown pinion','printed',grams=g('crown_pinion',f=0.9))
pc('pod pinion','printed',grams=g('pod_pinion',f=0.9))
pc('ring gear (6003 dropped in mid-print)','printed',grams=g('ring',f=0.7))
pc('neck spacer','printed',2,grams=g('spacer1',f=1))
pc('neck pulley 30T','printed',grams=g('neckpulley',f=0.9))
pc('servo pulley 36T','printed',grams=g('servo_pulley',f=0.9))
pc('jackshaft gear','printed',grams=g('jack_gear',f=0.8))
pc('drive pulley 20T','printed',2,grams=g('motor_pulley',f=0.9))
def b(what,part,q,kind='bought',reason=None): pc(what,kind,q,part,reason=reason)
b('HD Hex motor with 4:1 (76:21) cartridge','REV-41-1600',1)
b('MG995 continuous servo with its horn','MG995-360',1)
b('AS5600 board','AS5600-board-22x22',1)
b('magnet 6 x 2.5','magnet-6x2.5',1)
b('6003 bearing','6003-2RS',3)
b('608 bearing','608-2RS',6)
b('5 mm hex shaft, 75 mm, to cut','REV-41-1347',3)
b('GT2 160 belt','GT2-160-6',2)
b('sensor lead: cut REV cable','REV-cables',1)
ins=sum(1 for p in parts if p['name'].startswith('ins_'))
b('heat-set insert','M3x5.7-insert',ins,'insert')
for L,q in ((6,4+1+2),(8,4),(10,4),(12,4),(16,4),(25,2),(50,1)):
    b(f'M3x{L} socket head',f'M3x{L}-SHCS',q,'fastener')
b('M3 nylock (servo)','M3-nylock',4,'fastener')
b('M3 washer (servo)','M3-washer',4,'fastener')
b('servo horn self-tapper / centre screw (with servo)','MG995-360',3,'fastener')

st=[]
def s(*x): st.extend(x)
s('print the ring gear; pause at 91.8 mm from its teeth face and drop in a 6003','resume the ring print')
for n,c in (('crown pinion',1),('jackshaft gear',1),('jack drive pulley',1),('motor drive pulley',1),('right fork arm (two arm screws)',2),('left fork arm',2),('neck pulley',1),('fixed deck (bridge posts)',2),('sensor bridge (board)',2)):
    s(*[f'set insert {i+1} in {n}' for i in range(c)])
s('cut shaft: jackshaft 51 mm','cut shaft: side shaft 51 mm','cut shaft: axle 40 mm','cut shaft: motor stub 22 mm')
s('cut a REV cable for the sensor','solder the cable to the AS5600 board')
s('press 608 C into the right arm','stand the crown pinion in bearing C','press 608 A up into the pod deck from below',
  'push the right arm up into the pod deck, pinion journal into bearing A','screw right arm: M3x10 (1)','screw right arm: M3x10 (2)',
  'push the side shaft down through bearing A, crown pinion and bearing C','set screw in the crown pinion: M3x6','put the pod pinion on the side shaft',
  'press a 608 into each face of the wheel (1)','press a 608 into each face of the wheel (2)','stretch the TPU tyre onto the hub',
  'slide the ring gear down the neck, teeth into the pod pinion','put spacer 1 on the neck',
  'press lower 6003 into the fixed deck from below','press upper 6003 into the fixed deck from above','put spacer 2 between them on the neck as the deck goes on',
  'press lower jack 608 into the deck','press upper jack 608 into the deck','push jackshaft gear journal up into the lower 608','push the jackshaft into the gear','set screw in the jack gear: M3x6',
  'lower the deck onto the neck, ring gear into the jack gear','drop the jack drive pulley on the jackshaft, journal into the upper 608','set screw in the jack pulley: M3x6',
  'fit the neck pulley on the neck flat','drive the M3x50 up the neck into the pulley','press the magnet into the neck pulley; check polarity type with a compass',
  'slide axle into the right arm','slide the wheel on the axle, crown into the crown pinion','slide the left arm onto axle and pod deck tongue','turn the pod so the left screws are clear of the deck ribs','screw left arm: M3x10 (1)','screw left arm: M3x10 (2)',
  'push the motor stub shaft into the boss','tighten the set screw in the boss','put the motor under the deck plate','motor screw M3x8 (1)','motor screw M3x8 (2)','motor screw M3x8 (3)','motor screw M3x8 (4)','drop the motor pulley on the stub','set screw in the motor pulley: M3x6',
  'fit horn to servo pulley: self-tapper (1)','self-tapper (2)','lower the servo into the deck')
for i in range(4): s(f'servo screw M3x16 ({i+1})',f'washer ({i+1})',f'nylock ({i+1})')
s('push pulley and horn on the spline','horn centre screw','loop the steering belt over both pulleys','loop the drive belt over both pulleys',
  'pull the motor back in its slots and tighten (drive belt tension)','pull the servo out in its slots and tighten (steering belt tension)',
  'screw the AS5600 board to the bridge: M3x6 (1)','M3x6 (2)','set the bridge on the deck','bridge screw M3x25 (1)','bridge screw M3x25 (2)',
  'module up into the frame: M3x12 from below (1)','M3x12 (2)','M3x12 (3)','M3x12 (4)','zip-tie the motor, encoder, servo and sensor leads')

data=dict(layout='ring-drive-axis-sensor',wheel=dict(d=int(P['D']),width=int(W)),axis=[ax,ax],cartridges=[round(P['cart'],2)],
 drive=[dict(what='GT2 belt motor to jackshaft',ratio=1,side='before'),dict(what='jack gear to ring',ratio=round(P['upT']/P['jackT'],4),side='before'),
        dict(what='ring to pod pinion',ratio=round(P['podT']/P['ringT'],4),side='after'),dict(what='crown pinion to crown',ratio=round(P['crownT']/P['cpT'],4),side='after')],
 steer=[dict(what='GT2 belt servo to neck',ratio=round(P['srvT']/P['neckT'],4),radius=round(pr(P['neckT']),2),play=0.25)],
 sensor=dict(wheel_turns=1,centring=0.25,stages=[]),
 belts=[dict(length=160,teeth=[20,20],centre=round(Cd,2)),dict(length=160,teeth=[P['neckT'],P['srvT']],centre=round(Cs,2))],
 parts=parts,pieces=pieces,steps=st)
json.dump(data,open(OUT+'/design.json','w'),indent=1)
print('jack',[round(v,1) for v in Jk],'servo',[round(v,1) for v in S],'e',e,'Cd',Cd,'Cs',Cs)
