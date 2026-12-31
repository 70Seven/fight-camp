from pathlib import Path
import hashlib
p=Path('index.html')
s=p.read_text()
assert hashlib.sha256(p.read_bytes()).hexdigest()=='3a81563f6bbbac4a682e052c6d495a46cac007f26dc44cddab0248d4ead9acbc'
def rep(a,b):
 global s
 assert s.count(a)==1,a[:80]
 s=s.replace(a,b)
rep('function releaseHandoff31(fs,b,sc,now,tr,live,end,dt){','''// M380: a release cannot leave an over-budget pose after the retry limit.
// Use the measured full-body landmarks, with a bounded fallback to the last
// painted pair. Never change the underlying technique or combat state.
const tallyM380={solves:0,paired:0,ordinary:0,passes:0,early:0,fallback:0,over:0,peak:0};
window.releaseContinuityM380={diagnostics:()=>({...tallyM380})};
function solveReleaseM380(apply,delta,d,limit,paired){
 if(!Number.isFinite(d)||!(limit>0)||d<=limit)return;
 tallyM380.solves++;tallyM380[paired?'paired':'ordinary']++;
 let lo=0,hi=1,passes=0,accepted=false;
 const probe=u=>{apply(u);passes++;return delta();};
 const accept=(u,v)=>{if(Number.isFinite(v)&&v<=limit){lo=u;if(v>=limit*.995){accepted=true;tallyM380.early++;}}else hi=u;};
 const u=Math.min(1,limit/d);let v=probe(u);accept(u,v);
 if(!accepted&&Number.isFinite(v)&&v>limit){const n=u*.998*limit/v;accept(n,probe(n));}
 for(;!accepted&&passes<9;){const n=(lo+hi)/2;accept(n,probe(n));}
 if(!accepted)apply(lo);
 let final=delta();
 if(!Number.isFinite(final)||final>limit*(1+1e-8)){tallyM380.fallback++;apply(0);final=delta();}
 tallyM380.passes+=passes;
 if(!Number.isFinite(final)||final>limit*(1+1e-8))tallyM380.over++;
 if(Number.isFinite(final))tallyM380.peak=Math.max(tallyM380.peak,final/limit);
}
function releaseHandoff31(fs,b,sc,now,tr,live,end,dt){''')
rep(''' const d=delta();if(d<=limit){scene.release31=null;return;}
 let u=C(limit/d);
 for(let k=0;k<6;k++){
   for(const f of fs){f.x=dest[f.i].x;f.y=dest[f.i].y;f.p=clone(dest[f.i].p);blendActor(f,scene.last[f.i],1-u);}
   if(delta()<=limit)break;u*=.7;
 }
 tallyM31.handoffs++;''',''' const d=delta();if(!Number.isFinite(d)||!(limit>0))return;if(d<=limit){scene.release31=null;return;}
 const apply=u=>{for(const f of fs){const z=dest[f.i];f.x=z.x;f.y=z.y;f.p=clone(z.p);blendActor(f,scene.last[f.i],1-u);}};
 solveReleaseM380(apply,delta,d,limit,false);
 tallyM31.handoffs++;''')
rep(''' // Search the common interpolation fraction; the IK geometry is nonlinear.
 // Starting from the previous painted pair guarantees a feasible fallback.
 let lo=0,hi=1;for(let k=0;k<9;k++){const u=(lo+hi)/2;apply(u);if(delta()<=limit)lo=u;else hi=u;}
 apply(lo);tallyM31.handoffs++;if(q.expired348){tallyM348.handoffs++;tallyM348.peakStep=Math.max(tallyM348.peakStep,delta()/sc);}''',''' solveReleaseM380(apply,delta,d,limit,true);
 tallyM31.handoffs++;if(q.expired348){tallyM348.handoffs++;tallyM348.peakStep=Math.max(tallyM348.peakStep,delta()/sc);}''')
rep('222 M379','222 M380')
rep('Ver.222-M379','Ver.222-M380')
p.write_text(s)
assert hashlib.sha256(p.read_bytes()).hexdigest()=='d3de4856ee86726c42b3c2e1c55fe2b38f4864d7301b11b744d1fd4f8a18a70a'
