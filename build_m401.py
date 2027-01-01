from pathlib import Path
import hashlib,sys
base=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(base).hexdigest()=='2c97517082c83bc152e9c26157cda66349d6d55233f1180c0529e2b9fa7db9ec', 'wrong M400 base'
s=base.decode('utf-8')
def replace(a,b):
 global s
 assert s.count(a)==1,(a[:80],s.count(a))
 s=s.replace(a,b,1)
replace(' function finalFloor400(fs,b,sc){',''' // M401: constrain the actual late-fall silhouette, not only the authored endpoint.
 const landingStats401={frames:0,adjusted:0,settled:0,maxBefore:0,maxAfter:0,dust:0,dustGap:0};
 function landingShift401(x,span,left,right,t){
   if(![x,span,left,right,t].every(Number.isFinite)||span<=0||right<left)return 0;
   const target=landingAxis399(x,span,left-x,right-x,span*.032);
   return (target-x)*step(t,.66,.94);
 }
 function finalFloor400(fs,b,sc){''')
replace('   v.y+=correction;floorStats400.frames++;','''   v.y+=correction;floorStats400.frames++;
   const bb=director101.bounds(v,b,sc),margin=view.w*.032;
   const dx=landingShift401(v.x,view.w,bb.l,bb.r,t);
   v.x+=dx;landingStats401.frames++;
   if(Math.abs(dx)>.001)landingStats401.adjusted++;
   if(t>=.94){
     landingStats401.settled++;
     // For oversized poses the balanced minimum overflow is unavoidable.
     const excess=Math.max(0,(bb.r-bb.l-(view.w-2*margin))*.5);
     const overflow=(l,r)=>Math.max(0,margin-l,r-view.w+margin)-excess;
     landingStats401.maxBefore=Math.max(landingStats401.maxBefore,overflow(bb.l,bb.r));
     landingStats401.maxAfter=Math.max(landingStats401.maxAfter,overflow(bb.l+dx,bb.r+dx));
   }
   // One floor impact, anchored to the torso after the final pose/floor passes.
   // Wait for the rig to approach the mat; at full settle allow the fallback.
   const e=b.cine39, gap=ground-finish89.bounds(v,b,sc).bottom;
   if(e&&scene.landing?.token!==e&&t>=.74&&(Math.abs(gap)<=3.5*sc||t>=.94)){
     const hip=world(v,b,sc,rot(v.p,R.hip)),shoulder=world(v,b,sc,rot(v.p,R.sh[0]));
     if([hip[0],shoulder[0],gap].every(Number.isFinite)){
       scene.landing={token:e,t:view.now,x:L(hip[0],shoulder[0],.57),y:ground-1.4*sc,dir:-v.dir};
       landingStats401.dust++;landingStats401.dustGap=Math.max(landingStats401.dustGap,Math.abs(gap)/sc);
     }
   }''')
replace(' window.finalFloorM400={shift:floorShift400,diagnostics:()=>({...floorStats400})};',''' window.finalFloorM400={shift:floorShift400,diagnostics:()=>({...floorStats400})};
 window.finalLandingM401={shift:landingShift401,diagnostics:()=>({...landingStats401})};''')
replace(''' if(fallTime>.74&&scene.landing?.token!==e){
   const face=head(v,b,sc);
   scene.landing={token:e,t:now,x:face[0]+v.dir*sc*15,y:view.h*.922,dir:-v.dir}
 }''',''' // M401: finalFloor400 emits the landing effect after all pose passes.''')
replace("logo.textContent='222 M400'","logo.textContent='222 M401'")
replace("document.title='FIGHT CAMP — Ver.222-M400'","document.title='FIGHT CAMP — Ver.222-M401'")
Path(sys.argv[2]).write_bytes(s.encode('utf-8'))
