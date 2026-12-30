import json,sys
sys.path[:0]=["games/swerve-module","scripts"]
from check_design import solid
import numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
c=json.load(open(sys.argv[1]+"/design.json"))
col={"motor":"#8a8f98","servo":"#3b6fd4","sensor":"#1f9d55","magnet":"#d62828","wheel":"#2b2b2b","bearing":"#f08c1a","shaft":"#8e3fa8","gear":"#26a6a6","belt":"#111111","printed":"#dccba0","plug":"#f28ab2","fastener":"#5c5c5c"}
T,F=[],[]
L=np.array([.35,-.55,.75]);L/=np.linalg.norm(L)
for p in c["parts"]:
    if p["group"]=="fastener": continue
    v,t=solid(p).tessellate(.4,.35); v=np.array([tuple(x) for x in v]); base=np.array(matplotlib.colors.to_rgb(col.get(p["group"],"#999")))
    for a in t:
        q=v[list(a)]; n=np.cross(q[1]-q[0],q[2]-q[0]); m=np.linalg.norm(n)
        if m<1e-9: continue
        T.append(q);F.append(((base*(.55+.45*max(0,n@L/m))).tolist(), p["group"]))
fig=plt.figure(figsize=(15,9.5))
for k,(az,hide,title) in enumerate(((-125,(), "Everything"),(-125,("printed",),"Printed parts hidden"))):
    ax=fig.add_subplot(1,2,k+1,projection="3d"); ax.computed_zorder=False
    I=[i for i,f in enumerate(F) if f[1] not in hide]
    ax.add_collection3d(Poly3DCollection([T[i] for i in I],facecolors=[F[i][0] for i in I],edgecolors="none"))
    P=np.concatenate(T);lo,hi=P.min(0),P.max(0)
    ax.set_xlim(lo[0],hi[0]);ax.set_ylim(lo[1],hi[1]);ax.set_zlim(lo[2],hi[2]);ax.set_box_aspect(hi-lo,zoom=1.15);ax.view_init(18,az);ax.set_axis_off();ax.set_title(title,fontsize=17)
from matplotlib.patches import Patch
fig.legend(handles=[Patch(color=col[g],label=n) for g,n in(("motor","drive motor"),("servo","MG995"),("wheel","wheel"),("bearing","bearings"),("gear","gears and pulleys"),("belt","belts"),("shaft","steel shafts"),("sensor","angle sensor"),("plug","plugs"),("printed","printed parts"))],loc="lower center",bbox_to_anchor=(.5,.17),ncol=5,fontsize=13,frameon=False)
fig.savefig(sys.argv[2],dpi=150,bbox_inches="tight")
