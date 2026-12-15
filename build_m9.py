import hashlib,sys,pathlib
BASE='22db1694283098dbd89360437c5e6fc58c7cb1f0'
def gitsha(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def build(src,dst):
 raw=pathlib.Path(src).read_bytes(); assert gitsha(raw)==BASE
 s=raw.decode('utf8')
 def replace(a,b):
  nonlocal s
  assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
 replace('222-M8 — CONTACT LOCK','222-M9 — MAT HANDOFF')
 replace("logo.textContent='222 M8'","logo.textContent='222 M9'")
 replace('function softenFinishM4(fs,b,sc,dt){', '''// M9: one pair clock owns the takedown entry and landing. The older
// independent hand/foot clamps could pull a grip apart during the fall.
const tallyM9={entries:0,landings:0,pairedFrames:0,settleFrames:0,interrupted:0};
function pairTransferM9(fs,b,sc,now,tr,live,end,dt){
 const taking=tr?.kind56==='takedown'&&!tr.kind51&&tr.to===3;
 if(end||(!taking&&(tr||b.range!==3))){scene.take9=null;return false}
 if(taking){
   if(scene.take9?.tr!==tr){
     scene.take9={tr,start:scene.last?.map(captureActor)||null,land:null};
     tallyM9.entries++;
   }
   const q=scene.take9;
   // Fixed source pose; both bodies leave their former stance together.
   // No repeated exponential interpolation toward an already blended frame.
   const u=C((now-tr.t)/tr.d),weight=1-step(u,0,.225);
   if(q.start&&weight>0)for(const f of fs)blendActor(f,q.start[f.i],weight);
   scene.tr=tr;scene.transitionIn=null;scene.bridge7=null;
   tallyM9.pairedFrames++;
   return true;
 }
 const q=scene.take9;if(!q)return false;
 // Yield immediately to a real ground technique or a new transition. Never
 // delay the contact clock or replay a pose from a previous action.
 if(live.some(a=>a&&['ground','submission','takedown','step'].includes(a.k))){
   scene.take9=null;tallyM9.interrupted++;return false;
 }
 if(!q.land){
   if(!scene.last||now-q.tr.t>q.tr.d+120){scene.take9=null;return false}
   q.land={at:now,poses:scene.last.map(captureActor)};tallyM9.landings++;
 }
 const t=step(now-q.land.at,0,Math.min(125,Math.max(65,q.tr.d*.19)));
 if(t>=1){scene.take9=null;return false}
 for(const f of fs)blendActor(f,q.land.poses[f.i],1-t);
 scene.tr=null;scene.transitionIn=null;scene.bridge7=null;
 tallyM9.settleFrames++;
 return true;
}
function softenFinishM4(fs,b,sc,dt){''')
 replace('     continuity(fs,b,sc,now,tr,live,end,dt);\n     const bridge=scene.bridge7;', '''     const paired9=pairTransferM9(fs,b,sc,now,tr,live,end,dt);
     if(!paired9)continuity(fs,b,sc,now,tr,live,end,dt);
     const bridge=scene.bridge7;''')
 replace('   if(isStand(b,tr,rm)){\n     standing7','   if(isStand(b,tr,rm)){\n     scene.take9=null;\n     standing7')
 replace('     if(scene.bridge7)scene.bridge7.at+=dt;', '     if(scene.bridge7)scene.bridge7.at+=dt;\n     if(scene.take9?.land)scene.take9.land.at+=dt;')
 replace('window.ringsideMotionM8={diagnostics:', 'window.ringsideMotionM9={diagnostics:()=>({...tallyM9})};\nwindow.ringsideMotionM8={diagnostics:')
 out=s.encode('utf8');assert hashlib.sha256(out).hexdigest()=='ad406c4b629f4c11a0d2fe068d54d34fc285d49770a3b30a05d27d33afc58786';pathlib.Path(dst).write_bytes(out);print(len(out),hashlib.sha256(out).hexdigest(),gitsha(out))
if __name__=='__main__':build(*sys.argv[1:])
