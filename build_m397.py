from pathlib import Path
import hashlib,re,sys
src,dst=map(Path,sys.argv[1:3]);raw=src.read_bytes();assert hashlib.sha256(raw).hexdigest()=='7de3e2625e36a9b50676c3d6c81acf5f1a6cd2626cff602a786e5e173cdced61'
s=raw.decode('utf-8')
def replace(a,b):
 global s
 assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
replace('function finish7(fs,b,sc,now){','''// M397: shared collapse clock for pose, floor and horizontal travel.
// Ease the winner from the last live stance into the authored retreat.
const finishClock397=(elapsed,duration)=>C(elapsed/Math.max(830,duration*.52));
const retreatWeight397=t=>step(t,.29,.425);
const finishStats397={collapse:0,handoff:0,peakStartShift:0};
window.finishHandoffM397={clock:finishClock397,weight:retreatWeight397,diagnostics:()=>({...finishStats397})};
function finish7(fs,b,sc,now){''')
replace('fallTime=C(elapsed/Math.max(830,e.duration*.52))','fallTime=finishClock397(elapsed,e.duration)')
replace('scene.final7={token:e,at:v.x,foot:a.x,base:a.y,face:clone(v.p)};','scene.final7={token:e,at:v.x,foot:a.x,base:v.y,face:clone(v.p)};')
replace(''' if(t>.29){
   a.x=L(start,dest,walk);
   const r=a.p;''',''' if(t>.29){
   const entry=captureActor(a),handoff=retreatWeight397(t);
   a.x=L(start,dest,walk);
   const r=a.p;''')
replace('''   arm(r,1,lifted,guard);
 }
 // Hold the same horizontal origin''','''   arm(r,1,lifted,guard);
   // Preserve the live root and all rig channels at the first retreat frame.
   // At full weight the authored retreat/salute is exactly the old motion.
   if(handoff<1){
     const wanted=a.x;
     blendActor(a,entry,1-handoff);
     finishStats397.handoff++;
     finishStats397.peakStartShift=Math.max(finishStats397.peakStartShift,Math.abs(wanted-a.x));
   }
 }
 // Hold the same horizontal origin''')
replace('const f=fs[loser],t=C((now-hit.t)/(e.duration*.52));if(t>=1)return;','const f=fs[loser],t=finishClock397(now-hit.t,e.duration);if(t>=1)return;\n finishStats397.collapse++;')
replace('222-M396','222-M397');replace('222 M396','222 M397')
res=s.encode('utf-8');assert re.findall(rb'[A-Za-z0-9+/=]{1000,}',raw)==re.findall(rb'[A-Za-z0-9+/=]{1000,}',res);dst.write_bytes(res);print(len(res),hashlib.sha256(res).hexdigest())
assert hashlib.sha256(res).hexdigest()=='94ab58eb03ce7166df2a2bf27c8133377ee851c5133980eaa84ed6df01a39418'
