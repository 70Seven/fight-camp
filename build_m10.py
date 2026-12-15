import sys,pathlib,hashlib
BASE='0a54028e6418ca366d14a095e6cc4ab26a86793e'
raw=pathlib.Path(sys.argv[1]).read_bytes();assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()==BASE
s=raw.decode()
def replace(a,b):
 global s
 assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
replace('222-M9 — MAT HANDOFF','222-M10 — GRAPPLE ARC')
replace("logo.textContent='222 M9'","logo.textContent='222 M10'")
replace('function takedown(fs,b,tr,sc,now){','''// M10: rotate the posting arm around its shoulder instead of crossing the
// shoulder with a straight endpoint lerp (the two-bone solver is singular there).
const tallyM10={arcFrames:0,limitedFrames:0,worstBefore:0,worstAfter:0};
function postArcM10(f,j,target,b,sc,k){
 if(k<=0)return;
 const z=limb(f,j,b,sc),o=z.origin,end=loc(f,b,sc,target),from=z.tip;
 const a=A(o,from),delta=Math.atan2(Math.sin(A(o,end)-a),Math.cos(A(o,end)-a));
 const r=L(D(o,from),D(o,end),k);
 arm(f.p,j,polar(o,Math.max(r,localBones[0][j].l*.36),a+delta*k));
 tallyM10.arcFrames++;
}
function takedown(fs,b,tr,sc,now){''')
replace('const hp=head(v,b,sc);reach(v,0,[hp[0]-a.dir*11*sc,view.h*.873],b,sc,.88*gate(u,.53,.68,.76,.96));','const hp=head(v,b,sc);postArcM10(v,0,[hp[0]-a.dir*11*sc,view.h*.873],b,sc,.88*gate(u,.53,.68,.76,.96));')
replace('function softenFinishM4(fs,b,sc,dt){','''// Shared emergency bound for rare large IK jumps: never clamp limbs independently,
// never run during a strike, a new ground move, a finish or a long frame gap.
// Select the furthest feasible blend from the previous displayed pair; the
// underlying action clock and simulation are unchanged.
function limitPairM10(fs,b,sc,tr,now,dt){
 if(!tr||tr.kind56!=='takedown'||tr.kind51||!scene.last||!(dt>0&&dt<=50)||now<tr.t)return;
 const max=10*sc*Math.sqrt(b.speed34||1)*C(dt/16.667,.25,3);
 const past=scene.last,raw=fs.map(captureActor);
 const samples=f=>[head(f,b,sc),...[true,false].flatMap(lo=>[0,1].flatMap(j=>{
   const z=limb(f,j,b,sc,lo);return [world(f,b,sc,z.mid),z.tipWorld];
 }))];
 const before=past.map(samples);
 const jump=()=>Math.max(...fs.flatMap((f,i)=>samples(f).map((p,j)=>D(p,before[i][j]))));
 const initial=jump();tallyM10.worstBefore=Math.max(tallyM10.worstBefore,initial/sc);
 if(initial<=max){tallyM10.worstAfter=Math.max(tallyM10.worstAfter,initial/sc);return}
 const set=k=>{for(const f of fs){const r=raw[f.i];f.x=r.x;f.y=r.y;f.p=clone(r.p);blendActor(f,past[f.i],1-k)}};
 let lo=0,hi=1;
 // A full-pair correction is capped to a small number of IK solves. If the
 // target is nonlinear, retain a known feasible candidate, not the last trial.
 for(let i=0;i<7;i++){const m=(lo+hi)/2;set(m);if(jump()<=max)lo=m;else hi=m}
 set(lo);tallyM10.limitedFrames++;tallyM10.worstAfter=Math.max(tallyM10.worstAfter,jump()/sc);
}
function softenFinishM4(fs,b,sc,dt){''')
replace('     matPlaneM2(fs,b,sc);','     matPlaneM2(fs,b,sc);\n     if(paired9&&!end)limitPairM10(fs,b,sc,tr,now,dt);')
replace('window.ringsideMotionM9={diagnostics:', 'window.ringsideMotionM10={diagnostics:()=>({...tallyM10})};\nwindow.ringsideMotionM9={diagnostics:')
pathlib.Path(sys.argv[2]).write_bytes(s.encode())
