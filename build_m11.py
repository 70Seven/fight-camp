import pathlib,sys,hashlib
raw=pathlib.Path(sys.argv[1]).read_bytes(); assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='4b0f3d405ce2fd3fe038b175d1fbc9acbbc6193a'
s=raw.decode()
def replace(a,b):
 global s
 assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
replace('222-M10 — GRAPPLE ARC','222-M11 — GRIP FLOW')
replace("logo.textContent='222 M10'","logo.textContent='222 M11'")
replace('function softenFinishM4(fs,b,sc,dt){','''// M11: reattach the hands to the final paired silhouette, after the
// entry blend and floor adjustment. Never move the receiving fighter or
// force unreachable targets; the shared M10 motion bound still applies.
const tallyM11={grips:0,improved:0,before:0,after:0};
function gripFlowM11(fs,b,sc,tr,now){
 if(!tr||tr.kind56!=='takedown'||tr.kind51||tr.to!==3)return;
 const u=C((now-tr.t)/tr.d),a=fs[tr.actor56],v=fs[1-tr.actor56];
 if(!a||!v)return;
 const weight=.78*gate(u,.23,.39,.56,.72);if(weight<=0)return;
 const hip=contact56(v,R.hip,sc,b);
 for(let j=0;j<2;j++){
   const knee=limb(v,j,b,sc,true).midWorld;
   const goal=shift(P(hip,knee,j?.21:.39),a.dir*(j?7:-3)*sc,1.8*sc);
   const z=limb(a,j,b,sc),before=D(z.tipWorld,goal),old=a.p.arms[j];
   if(!Number.isFinite(before)||before<.35*sc)continue;
   const delta=C(8*sc/before)*weight;
   reach(a,j,P(z.tipWorld,goal,delta),b,sc,1);
   const after=D(limb(a,j,b,sc).tipWorld,goal);
   tallyM11.grips++;tallyM11.before+=before/sc;
   if(!Number.isFinite(after)||after>=before){a.p.arms[j]=old;tallyM11.after+=before/sc;continue}
   tallyM11.improved++;tallyM11.after+=after/sc;
 }
}
function softenFinishM4(fs,b,sc,dt){''')
replace('     if(paired9&&!end)limitPairM10(fs,b,sc,tr,now,dt);','     if(paired9&&!end){gripFlowM11(fs,b,sc,tr,now);limitPairM10(fs,b,sc,tr,now,dt);}')
replace('!(dt>0&&dt<=50)||now<tr.t','!(dt>0&&dt<=100)||now<tr.t')
replace('C(dt/16.667,.25,3);\n const past=scene.last','C(dt/16.667,.25,5);\n const past=scene.last')
replace('window.ringsideMotionM10={diagnostics:', 'window.ringsideMotionM11={diagnostics:()=>({...tallyM11})};\nwindow.ringsideMotionM10={diagnostics:')
pathlib.Path(sys.argv[2]).write_bytes(s.encode())
