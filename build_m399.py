from pathlib import Path
import hashlib,sys
src,dst=map(Path,sys.argv[1:3]); raw=src.read_bytes(); assert hashlib.sha256(raw).hexdigest()=='349b27046e12b8e53d9076ffd4bed7c5ff635581cae58fc53d3107c9128770d0'
s=raw.decode('utf-8')
def rep(a,b):
 global s
 if s.count(a)==0 and '\n' in a: a=a.replace('\n','\r\n');b=b.replace('\n','\r\n')
 assert s.count(a)==1,(a[:80],s.count(a));s=s.replace(a,b)
rep('const finishStats397={collapse:0,handoff:0,peakStartShift:0};','''const finishStats397={collapse:0,handoff:0,peakStartShift:0};
 // M399: fit the actual settled rig rather than assume symmetrical body bounds.
 // On a stage too narrow to fit, center the overflow instead of inverting a clamp.
 const landingStats399={frames:0,oversize:0,maxOffset:0,maxOverflow:0};
 function landingAxis399(desired,span,left,right,margin){
   const lo=margin-left,hi=span-margin-right;
   return lo<=hi?C(desired,lo,hi):(lo+hi)*.5;
 }
 window.landingM399={axis:landingAxis399,diagnostics:()=>({...landingStats399})};''')
rep('const [sx]=body(a,b,sc),[vx]=body(v,b,sc);','const [sx]=body(a,b,sc);')
rep(''' const endX=C(fin.at-v.dir*sc*10,view.w*.032+382*vx,view.w*.968-382*vx);
 v.x=L(fin.at,endX,step(fallTime,.115,.762));
 const goal=neutral(loser,0);Object.assign(goal,{angle:-1.665,dx:-10,dy:296,headTurn:.036});
 arm(goal,0,[153,632]);arm(goal,1,[117,659]);leg(goal,0,[562,747]);leg(goal,1,[448,705]);
 v.p=goal;v.y=fin.base;''',''' const goal=neutral(loser,0);Object.assign(goal,{angle:-1.665,dx:-10,dy:296,headTurn:.036});
 arm(goal,0,[153,632]);arm(goal,1,[117,659]);leg(goal,0,[562,747]);leg(goal,1,[448,705]);
 const settled={...v,x:0,y:fin.base,p:goal},box=director101.bounds(settled,b,sc);
 const margin=view.w*.032,landingDesired=fin.at-v.dir*sc*10;
 const endX=landingAxis399(landingDesired,view.w,box.l,box.r,margin);
 landingStats399.frames++;
 if(box.r-box.l>view.w-2*margin)landingStats399.oversize++;
 landingStats399.maxOffset=Math.max(landingStats399.maxOffset,Math.abs(endX-landingDesired));
 landingStats399.maxOverflow=Math.max(landingStats399.maxOverflow,margin-endX-box.l,endX+box.r-view.w+margin);
 v.x=L(fin.at,endX,step(fallTime,.115,.762));
 v.p=goal;v.y=fin.base;''')
rep("222 M398'","222 M399'");rep("Ver.222-M398'","Ver.222-M399'")
dst.write_bytes(s.encode());print(len(dst.read_bytes()),hashlib.sha256(dst.read_bytes()).hexdigest())
assert hashlib.sha256(dst.read_bytes()).hexdigest()=='35a63fa978ad8b7baeacc60630e5ee383be858539dd379bf93dbfb9cd03e8ed6'
