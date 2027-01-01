from pathlib import Path
import hashlib,sys
src=Path(sys.argv[1]);out=Path(sys.argv[2]);b=src.read_bytes()
assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()=='07e21bada916dd4fd04ec8c5bffa7d8dc2aac147','wrong base'
s=b.decode('utf-8')
anchor='// M361: hold/tap close-up, then clear the lens before the full-body rise.'
code='''// M408: keep the final standing KO tableau centred rather than dropping
// both athletes to the lower edge when the impact lens releases. No change
// to physics, rig poses, or authoritative finish timing.
const tallyM408={frames:0,raised:0,maxLift:0,maxOverflow:0};
function finalTableau408(cam,b,fs,w,h,sc,dt,rm,end,tr){
 const e=b.cine39,hit=scene42.hit;
 if(rm||!end||tr||b.range===3||!decisiveContact398(e,hit)||view.now<hit.t||!(dt>=0&&dt<=100)||!(sc>0)){scene.tableau408=null;return cam;}
 const phase=C((view.now-e.start)/e.duration),weight=step(phase,.67,.94);
 if(!weight){scene.tableau408=null;return cam;}
 const boxes=fs.map(f=>director101.bounds(f,b,sc));
 const top=Math.min(...boxes.map(q=>q.t)),bottom=Math.max(...boxes.map(q=>q.b)),z=cam.zoom,y=cam.ty;
 const margin=Math.max(5,h*.045),mid=(top+bottom)*.5*z+y;
 // Use the existing stage edge extension, capped at the same overscan budget
 // as the live mat framing. Never introduce new silhouette clipping.
 const lo=Math.max(-h*.10,margin-top*z-y,h*(1-z)-h*.10-y),hi=Math.min(0,h-margin-bottom*z-y);
 if(!Number.isFinite(lo+hi+mid)||lo>hi){scene.tableau408=null;return cam;}
 const target=C(Math.min(0,h*.595-mid)*weight,lo,hi);
 const old=scene.tableau408?.e===e?scene.tableau408.dy:0;
 const dy=C(L(old,target,1-Math.exp(-dt/130)),lo,hi);
 scene.tableau408={e,dy};tallyM408.frames++;if(dy<-.5)tallyM408.raised++;
 tallyM408.maxLift=Math.max(tallyM408.maxLift,-dy);tallyM408.maxOverflow=Math.max(tallyM408.maxOverflow,0,-(top*z+y+dy),bottom*z+y+dy-h);
 return {...cam,ty:y+dy};
}
window.finalTableauM408={diagnostics:()=>({...tallyM408})};
'''
assert s.count(anchor)==1;s=s.replace(anchor,code+anchor)
a='view.cam=tapShot361;return tapShot361;';b='const finalShot408=finalTableau408(tapShot361,b,fs,w,h,sc,dt,rm,end,tr);\n view.cam=finalShot408;return finalShot408;'
assert s.count(a)==1;s=s.replace(a,b)
for a,b in [('222 M406','222 M408'),('Ver.222-M406','Ver.222-M408')]:
 assert s.count(a)==1;s=s.replace(a,b)
out.write_bytes(s.encode('utf-8'))
