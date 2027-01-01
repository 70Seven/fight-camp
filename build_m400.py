from pathlib import Path
import hashlib,sys
base=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(base).hexdigest()=='35a63fa978ad8b7baeacc60630e5ee383be858539dd379bf93dbfb9cd03e8ed6', 'wrong base'
s=base.decode('utf-8')
def replace(a,b):
 global s
 assert s.count(a)==1,(a[:80],s.count(a))
 s=s.replace(a,b,1)
replace('const finishStats397={collapse:0,handoff:0,peakStartShift:0};',''' const finishStats397={collapse:0,handoff:0,peakStartShift:0};
 // M400: resolve the mat contact on the final painted rig, not before later pose passes.
 const floorStats400={frames:0,settled:0,maxBefore:0,maxAfter:0,maxShift:0,shortSteps:0};
 function floorShift400(bottom,ground,t,scale){
   if(![bottom,ground,t,scale].every(Number.isFinite)||scale<=0)return 0;
   const delta=ground-bottom,weight=step(t,.58,.86);
   // Earlier in the fall, only remove penetration gradually. At settle, close the remaining gap.
   const pull=delta>=0?step(t,.70,.91):weight;
   return delta*pull;
 }
 function finalFloor400(fs,b,sc){
   const q=view.impactFloor;if(!q||!view.end||!scene.inStand7||view.b!==b||!fs.includes(q.v))return;
   const v=q.v,t=q.fallTime;if(t<=.58)return;
   const ground=view.h*.936,bottom=finish89.bounds(v,b,sc).bottom;
   const correction=floorShift400(bottom,ground,t,sc);
   if(!Number.isFinite(bottom))return;
   v.y+=correction;floorStats400.frames++;
   floorStats400.maxShift=Math.max(floorStats400.maxShift,Math.abs(correction));
   if(t>=.91){floorStats400.settled++;floorStats400.maxBefore=Math.max(floorStats400.maxBefore,Math.abs(bottom-ground));floorStats400.maxAfter=Math.max(floorStats400.maxAfter,Math.abs(finish89.bounds(v,b,sc).bottom-ground));}
 }
 window.finalFloorM400={shift:floorShift400,diagnostics:()=>({...floorStats400})};''')
replace('   r.angle=L(r.angle,.017,guard);r.dy=L(r.dy,10,guard)+8*cycle7(frac,0,1);','''    const stride=C(back/66);
    if(stride<1)floorStats400.shortSteps++;
    r.angle=L(r.angle,.017,guard);r.dy=L(r.dy,10,guard)+8*stride*cycle7(frac,0,1);''')
replace('   scene.last=fs.map(captureActor);scene.lastPos=b.range===3?b.pos:0;','''    finalFloor400(fs,b,sc);
    scene.last=fs.map(captureActor);scene.lastPos=b.range===3?b.pos:0;''')
replace("logo.textContent='222 M399'","logo.textContent='222 M400'")
replace("document.title='FIGHT CAMP — Ver.222-M399'","document.title='FIGHT CAMP — Ver.222-M400'")
Path(sys.argv[2]).write_bytes(s.encode('utf-8'))
