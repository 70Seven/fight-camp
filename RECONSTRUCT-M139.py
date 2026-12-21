from pathlib import Path
import sys, hashlib
assert len(sys.argv)==3, "usage: python RECONSTRUCT-M139.py BASE OUTPUT"
p=Path(sys.argv[1]); raw=p.read_bytes()
assert hashlib.sha256(raw).hexdigest()=="058edf94d174e6fd607bbefc1caeca877fd795a781968f18ee2d8ad2b5966976", "Wrong base"
s=raw.decode()
old="""   if(solo104){
     shotPose104(f,shot104,live[i]===shot104,b,sc,now);
   }else if(k==='takedown'&&!live[i].hit){"""
new="""   // M139: a missed shot retains its penetration-step track even when the
   // opponent strikes. Do not swap the shooter's whole pose at strike expiry.
   // The striking athlete still owns their own attack; receive7 adds recoil.
   const mixed139=shot104&&b.range===2&&!view.tr&&!view.end&&
     live[i]===shot104&&!!current[o]&&!current[i]&&live.filter(x=>x?.k==='takedown').length===1;
   if(solo104||mixed139){
     shotPose104(f,shot104,live[i]===shot104,b,sc,now);
     if(mixed139)tallyM139.mixedShooter++;
   }else if(k==='takedown'&&!live[i].hit){"""
patches=[(old,new),('const tallyM104={frames:0','const tallyM139={mixedShooter:0};\nwindow.ringsideMotionM139={diagnostics:()=>({...tallyM139})};\nconst tallyM104={frames:0}'),("logo.textContent='222 M138';document.title='FIGHT CAMP — Ver.222-M138'","logo.textContent='222 M139';document.title='FIGHT CAMP — Ver.222-M139'")]
# Keep the original remaining fields after the replacement.
patches[1]=(patches[1][0],patches[1][1][:-1])
for a,b in patches:
 assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
out=s.encode()
assert hashlib.sha256(out).hexdigest()=="93de9397b84fffd05fc91150edd23a924a39b8d8a9df23bd98a023778e41b400", "Candidate mismatch"
Path(sys.argv[2]).write_bytes(out)
