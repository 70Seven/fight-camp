from pathlib import Path
import hashlib
p=Path("index.html")
raw=p.read_bytes()
assert hashlib.sha256(raw).hexdigest()=="59cae8b0d70a7ff696a0ce4ea0fc68c3e8ba4a788abdf598cccb6d674f277c1a"
s=raw.decode("utf-8")
def one(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b,1)
one("    grip(a,j,target,w*.87,sc,b);","    if(!window.ringsideEntryM113)grip(a,j,target,w*.87,sc,b);")
one(""" const hip=contact56(v,R.hip,sc,b);
 for(let j=0;j<2;j++){
   const knee=limb(v,j,b,sc,true).midWorld;
   const target=shift(P(hip,knee,j?.21:.39),a.dir*(j?7:-3)*sc,1.8*sc);
   reach(a,j,target,b,sc,lock);
 }
"""," // M113: the shared entry grip is solved after both support feet are placed.\n")
one("function pairTransferM9(fs,b,sc,now,tr,live,end,dt){","""// M113: one entry contact owner, after the paired body and planted-foot
// solve. No earlier hand targets derived from a pre-drive receiving knee.
// The existing final grip solver retains ownership after the motion bound.
const tallyM113={frames:0,accepted:0,before:0,after:0};
window.ringsideEntryM113={diagnostics:()=>({...tallyM113})};
function entryGrip113(fs,b,sc,tr,u){
 const w=gate(u,.105,.285,.54,.72);
 if(!(sc>0)||w<=0)return;
 const a=fs[tr.actor56],v=fs[1-tr.actor56];
 tallyM113.frames++;
 for(let j=0;j<2;j++){
   const from=limb(a,j,b,sc),goal=gripGoal111(a,v,j,b,sc),err=D(from.tipWorld,goal);
   if(!Number.isFinite(err)||err<.1*sc)continue;
   const old=a.p.arms[j];
   reach(a,j,P(from.tipWorld,goal,w*.93),b,sc,1);
   const z=limb(a,j,b,sc),after=D(z.tipWorld,goal);
   tallyM113.before+=err/sc;
   if(Number.isFinite(after)&&after<err){tallyM113.accepted++;tallyM113.after+=after/sc;}
   else{a.p.arms[j]=old;tallyM113.after+=err/sc;}
 }
}
function pairTransferM9(fs,b,sc,now,tr,live,end,dt){""")
one("    receiveBaseM89(fs,b,sc,tr,q,u);","    receiveBaseM89(fs,b,sc,tr,q,u);\n    entryGrip113(fs,b,sc,tr,u);")
one("logo.textContent='222 M112';document.title='FIGHT CAMP — Ver.222-M112'","logo.textContent='222 M113';document.title='FIGHT CAMP — Ver.222-M113'")
out=s.encode("utf-8")
assert len(out)==8022360
assert hashlib.sha256(out).hexdigest()=="5477eec64506e7ebf1777e3108d90a7f5e6c88c04bb4b0f9b3fc848b078e8b08"
assert hashlib.sha1(b"blob "+str(len(out)).encode()+b"\0"+out).hexdigest()=="e984fb8de3675d93e29c41fb82fb45aa084a3cf7"
Path("mma-career-v222-M113.html").write_bytes(out)
print("Verified", len(out), hashlib.sha256(out).hexdigest())
