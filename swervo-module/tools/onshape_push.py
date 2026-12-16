"""Pushes featurescript/SwervoModule.fs to the Onshape Feature Studio (keeping Onshape's own first two lines),
then prints each Part Studio's rebuild status. Needs the Onshape API key saved as a network secret for
cad.onshape.com (see ONSHAPE.md); sends no auth itself."""
import json, subprocess, sys, time
D="ad19ade7c9992a06461c1741"; W="a80da799503deb7c0c531c4a"; FS="6014b7c857955983772abd78"
PS={"Swervo":"d79bdfeefb1430f68bcc22bb","Maurice":"ce6dc617fccadb393ba45090","Swero-Print":"c0a05a8a2de2c9729a0cba3b","Coupon-Print":"f10e56f6db265d8251ef61a1"}
API="https://cad.onshape.com/api/v10"
def curl(method, url, body=None):
    cmd=["curl","-s","-X",method,url,"-H","Content-Type: application/json","-H","Accept: application/json"]
    if body is not None: cmd+=["--data-binary","@-"]
    out=subprocess.run(cmd,input=json.dumps(body) if body is not None else None,capture_output=True,text=True).stdout
    return json.loads(out) if out.strip() else {}
cur=curl("GET",f"{API}/featurestudios/d/{D}/w/{W}/e/{FS}")
live=cur["contents"].split("\n")
repo=open(__import__("pathlib").Path(__file__).resolve().parent.parent / "featurescript" / "SwervoModule.fs").read().split("\n")
new="\n".join(live[:2]+repo[2:])
if new==cur["contents"]:
    print("unchanged")
else:
    res=curl("POST",f"{API}/featurestudios/d/{D}/w/{W}/e/{FS}",{"contents":new,"serializationVersion":cur["serializationVersion"],"sourceMicroversion":cur["sourceMicroversion"]})
    print("pushed", {k:v for k,v in res.items() if k!="contents"} if isinstance(res,dict) else res)
    notices=res.get("notices") if isinstance(res,dict) else None
    if notices: print(json.dumps(notices)[:3000])
time.sleep(3)
for name,e in PS.items():
    d=curl("GET",f"{API}/partstudios/d/{D}/w/{W}/e/{e}/features")
    names={f['featureId']:f.get('name') for f in d.get('features',[])}
    bad=[(names.get(k),v.get('featureStatus')) for k,v in d.get('featureStates',{}).items() if v.get('featureStatus') not in ('OK','INFO')]
    if bad:
        # read each failing feature's message (getFeatureError) through the FeatureScript evaluator
        for fid, st in d.get('featureStates', {}).items():
            if st.get('featureStatus') in ('OK', 'INFO'):
                continue
            q = {"script": "function(context is Context, queries) { return getFeatureError(context, makeId(\"%s\")); }" % fid, "queries": {}}
            r = curl("POST", f"{API}/partstudios/d/{D}/w/{W}/e/{e}/featurescript", q)
            print(name, names.get(fid), st.get('featureStatus'), '-', (r.get('result') or {}).get('value'))
    else:
        print(name, "OK")
    # parts nobody named are usually leftovers (a cut that missed a sliver): list them
    parts = curl("GET", f"{API}/parts/d/{D}/w/{W}/e/{e}")
    stray = [p["name"] for p in parts if isinstance(p, dict) and p.get("name", "").startswith("Part ")]
    if stray:
        print(name, "unnamed parts (leftovers?):", stray)
