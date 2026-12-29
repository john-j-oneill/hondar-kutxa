import os,subprocess,json,sys
sys.path.insert(0,"/home/user/hondar-kutxa/ftc-robot-lab/games/swerve-module")
from check_design import check
from pathlib import Path
rows=[]
for D in (58,60,62,65):
  for T1,T2 in ((20,18),(20,20),(22,16)):
    for ZC in (24,28):
      for TS in (22,27):
        env=dict(os.environ,D=str(D),T1=str(T1),T2=str(T2),ZC=str(ZC),TS=str(TS))
        subprocess.run([sys.executable,"gen.py","/tmp/claude-0/s/510045132956/scratchpad/sw/top-belt-crown"],env=env,capture_output=True)
        d=json.load(open("design.json")); d["parts"]=d["parts"]; 
        # arithmetic only: no solids
        import check_design as c
        k=(T2/T1)*(ZC/12); n=TS/22; r=D/2000
        v=4800/(68/13*k)/60*3.14159*D/1000
        T=0.19+(6.47*r+0.08)/(0.85*k); t=lambda T:0.04+88/(372*n*(1-n*T/0.833))
        crown_bot=D/2-(1.5*ZC/2+3)
        rows.append((D,T1,T2,ZC,TS,round(k,2),round(n,2),round(v,2),round(t(0.19),3),round(t(T),3),round(crown_bot,1)))
print("D T1 T2 Zc Ts k n v t90idle t90drive crownFloor")
for x in rows:
    if 1.35<=x[7]<=2.2 and x[10]>=10 and x[8]<=0.36: print(*x)
