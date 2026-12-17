"""Pushes featurescript/SwervoModule.fs to the Onshape Feature Studio (keeping Onshape's own first two lines),
then prints each Part Studio's rebuild status. Needs the Onshape API key saved as a network secret for
cad.onshape.com (see ONSHAPE.md); sends no auth itself.

The Education plan allows 2500 API calls a year, so this spends as few as it can: about 6 a push.
- It keeps the last push's microversion and Onshape's first two lines in tools/.onshape_state.json and
  posts straight away; only if Onshape refuses (someone edited the Feature Studio since) does it read the
  live one and post again.
- Every Part Studio's feature states (one call each), plus a failing feature's message only when one fails.
- The unnamed-parts check (leftovers) only in the Part Studios named in LEFTOVERS: --all-parts checks all.
- --only NAME[,NAME]: check just those Part Studios.
Each call is counted in tools/.onshape_calls.log (date, calls), so the year's use can be totted up."""
import json, subprocess, sys, time, datetime, pathlib
D="ad19ade7c9992a06461c1741"; W="a80da799503deb7c0c531c4a"; FS="6014b7c857955983772abd78"
PS={"Swervo":"d79bdfeefb1430f68bcc22bb","Maurice":"ce6dc617fccadb393ba45090","Swero-Print":"c0a05a8a2de2c9729a0cba3b","Coupon-Print":"f10e56f6db265d8251ef61a1"}
LEFTOVERS={"Maurice"}
API="https://cad.onshape.com/api/v10"
HERE=pathlib.Path(__file__).resolve().parent
STATE=HERE/".onshape_state.json"
calls=0
def curl(method, url, body=None):
    global calls
    calls+=1
    cmd=["curl","-s","-X",method,url,"-H","Content-Type: application/json","-H","Accept: application/json"]
    if body is not None: cmd+=["--data-binary","@-"]
    out=subprocess.run(cmd,input=json.dumps(body) if body is not None else None,capture_output=True,text=True).stdout
    try:
        return json.loads(out) if out.strip() else {}
    except json.JSONDecodeError:
        return {"message": out[:500]}

args=sys.argv[1:]
only=set(args[args.index("--only")+1].split(",")) if "--only" in args else set(PS)
allParts="--all-parts" in args
repo=(HERE.parent/"featurescript"/"SwervoModule.fs").read_text().split("\n")
state=json.loads(STATE.read_text()) if STATE.exists() else {}

def post(head, sv, mv):
    return curl("POST",f"{API}/featurestudios/d/{D}/w/{W}/e/{FS}",{"contents":"\n".join(head+repo[2:]),"serializationVersion":sv,"sourceMicroversion":mv})
def fresh():
    cur=curl("GET",f"{API}/featurestudios/d/{D}/w/{W}/e/{FS}")
    return cur["contents"].split("\n")[:2], cur["serializationVersion"], cur["sourceMicroversion"], cur["contents"]

if state.get("pushed")=="\n".join(repo):
    print("unchanged since the last push")
else:
    res=None
    if state.get("head"):
        res=post(state["head"], state["serializationVersion"], state["sourceMicroversion"])
    if not isinstance(res,dict) or "sourceMicroversion" not in res:     # no state yet, or refused: read the live one
        head,sv,mv,live=fresh()
        res=None if "\n".join(head+repo[2:])==live else post(head,sv,mv)
        state["head"]=head
        if res is None:
            print("unchanged"); res={"sourceMicroversion":mv,"serializationVersion":sv}
    print("pushed", {k:v for k,v in res.items() if k!="contents"} if isinstance(res,dict) else res)
    if res.get("notices"): print(json.dumps(res["notices"])[:3000])
    if "sourceMicroversion" in res:
        state.update({"sourceMicroversion":res["sourceMicroversion"],"serializationVersion":res["serializationVersion"],"pushed":"\n".join(repo)})
        STATE.write_text(json.dumps(state))
    time.sleep(3)
for name,e in PS.items():
    if name not in only: continue
    d=curl("GET",f"{API}/partstudios/d/{D}/w/{W}/e/{e}/features")
    names={f['featureId']:f.get('name') for f in d.get('features',[])}
    bad=[fid for fid,v in d.get('featureStates',{}).items() if v.get('featureStatus') not in ('OK','INFO')]
    for fid in bad:
        # its message (getFeatureError), through the FeatureScript evaluator
        q={"script":"function(context is Context, queries) { return getFeatureError(context, makeId(\"%s\")); }" % fid,"queries":{}}
        r=curl("POST",f"{API}/partstudios/d/{D}/w/{W}/e/{e}/featurescript",q)
        print(name, names.get(fid), d['featureStates'][fid].get('featureStatus'), '-', (r.get('result') or {}).get('value'))
    if not bad: print(name, "OK")
    if allParts or name in LEFTOVERS:
        # parts nobody named are usually leftovers (a cut that missed a sliver)
        parts=curl("GET",f"{API}/parts/d/{D}/w/{W}/e/{e}")
        stray=[p["name"] for p in parts if isinstance(p,dict) and p.get("name","").startswith("Part ")]
        if stray: print(name, "unnamed parts (leftovers?):", stray)
with open(HERE/".onshape_calls.log","a") as f:
    f.write(f"{datetime.date.today()} {calls}\n")
print(f"({calls} API calls)")
