"""M23: build only from exact M22 bytes; preserve the action clock and save schema."""
import hashlib,pathlib,sys
raw=pathlib.Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest()=="2702c6f29b61c7b23200e4ea6f775984a645b9fe3e25017b214cd9e9c97d86f2"
s=raw.decode("utf-8")
def rep(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a))
    s=s.replace(a,b)
rep("222-M22 — EXCHANGE BRIDGE","222-M23 — RECOVERY BRIDGE")
rep("logo.textContent='222 M22'","logo.textContent='222 M23'")
rep("function standing7(fs,b,sc,now,live,dt,target){",'''// M23: on a completed exchange, keep a fraction of the last visible upper-body
// pose for the surviving punch. The stance/ankle targets and hit clock remain
// authoritative. No smoothing during contact, a new strike or a long frame gap.
const tallyM23={started:0,frames:0};
function recoveryBridge23(fs,b,sc,now,dt,prev,current,beats){
 const i=current.findIndex(Boolean),q=current[i],t=beats[i];
 if(view.end||view.tr||view.duel21||i<0||!q||q.leggy||q.feint||
    !q.hit||q.blocked||q.avoid||t.p<t.t+.145||!(dt>0&&dt<=50)){
   scene.recovery23=null;return;
 }
 if(prev.every(Boolean)&&prev[i]===q&&scene.last&&t.p<.9){
   const d=Math.min(86/Math.sqrt(b.speed34||1),q.act.d*(1-t.p)*.86);
   if(d>=dt*.9){
      scene.recovery23={q,from:clone(scene.last[i].p),at:now,d};
      tallyM23.started++;
   }
 }
 const m=scene.recovery23;
 if(!m||m.q!==q){scene.recovery23=null;return}
 const u=step(now,m.at,m.at+m.d);
 if(u>=1){scene.recovery23=null;return}
 const f=fs[i],raw=f.p;
 const p=mixPose(raw,m.from,.48*(1-u));
 // Do not drag the planted feet or alter the moving foot's target.
 p.legs=raw.legs;p.root=raw.root;p.heel7=raw.heel7;p.toeM1=raw.toeM1;
 p.plantM1=raw.plantM1;p.farM1=raw.farM1;
 sit7(p);
 f.p=p;tallyM23.frames++;
}
function standing7(fs,b,sc,now,live,dt,target){''')
rep(" scene.current7=current;scene.inStand7=true;scene.lastTime=now;"," recoveryBridge23(fs,b,sc,now,dt,prev,current,beats);\n scene.current7=current;scene.inStand7=true;scene.lastTime=now;")
rep("window.ringsideMotionM22={diagnostics:()=>({...tallyM22})};","window.ringsideMotionM23={diagnostics:()=>({...tallyM23})};\nwindow.ringsideMotionM22={diagnostics:()=>({...tallyM22})};")
pathlib.Path(sys.argv[2]).write_bytes(s.encode("utf-8"))
