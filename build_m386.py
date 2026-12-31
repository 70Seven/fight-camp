from pathlib import Path
import hashlib
p=Path('index.html')
raw=p.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='c70070158c3c7e08bd8b5f356b04063e062880efa334254b776d9eece840fb73'
s=raw.decode()
insert=''' // M386: bound the return to ordinary idle motion for a short tail after
 // the release settles. The previous *painted* pose is the reference.
 const tallyM386={started:0,checked:0,limited:0,settled:0,interrupted:0,expired:0,invalid:0};
 window.releaseTailM386={diagnostics:()=>({...tallyM386})};
 function releaseTailM386(fs,b,sc,now,tr,live,end,dt){
  const valid=!tr&&!end&&b.range===3&&!scene.inStand7&&!live.some(Boolean)&&scene.lastMatReady347&&scene.last?.length===2&&scene.lastPos===b.pos&&fs.every(f=>{const p=scene.last[f.i];return p&&p.dir===f.dir&&p.top===f.top;});
  if(scene.releaseSettledM383===scene.frame342&&valid){scene.releaseTailM386={until:now+180,pos:b.pos,good:0};tallyM386.started++;return;}
  const q=scene.releaseTailM386;if(!q)return;
  if(!valid||q.pos!==b.pos||scene.release31||!(dt>=0&&dt<=100)){scene.releaseTailM386=null;tallyM386.interrupted++;return;}
  if(now>q.until){scene.releaseTailM386=null;tallyM386.expired++;return;}
  if(dt===0)return;
  const limit=6.8*sc*C(dt/16.667,.25,3)*Math.sqrt(motionRate318(b));
  const points=f=>releaseLandmarksM383(f,b,sc),prior=scene.last.map(points),dest=fs.map(captureActor);
  const delta=()=>Math.max(...fs.flatMap(f=>points(f).map((p,j)=>D(p,prior[f.i][j]))));
  const d=delta();if(!Number.isFinite(d)||!(limit>0)){scene.releaseTailM386=null;tallyM386.invalid++;return;}
  tallyM386.checked++;
  if(d<=limit){if(++q.good>=2){scene.releaseTailM386=null;tallyM386.settled++;}return;}
  q.good=0;
  const apply=u=>{for(const f of fs){const z=dest[f.i];f.x=z.x;f.y=z.y;f.p=clone(z.p);blendActor(f,scene.last[f.i],1-u);}};
  solveReleaseM380(apply,delta,d,limit,false);tallyM386.limited++;
 }
'''
for a,b in [(' function releaseHandoff31(fs,b,sc,now,tr,live,end,dt){',insert+' function releaseHandoff31(fs,b,sc,now,tr,live,end,dt){'),('   finalizeReleaseM384(fs);\n','   finalizeReleaseM384(fs);\n   releaseTailM386(fs,b,sc,now,tr,live,end,dt);\n'),("logo.textContent='222 M385'","logo.textContent='222 M386'"),('Ver.222-M385','Ver.222-M386')]:
 assert s.count(a)==1
 s=s.replace(a,b)
raw=s.encode()
assert len(raw)==9106253
assert hashlib.sha256(raw).hexdigest()=='3caf16cfc50f5be100ec14ae1fd1b36d73ecfab42f4f12e4ca4ebceed128e083'
p.write_bytes(raw)
