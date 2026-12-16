import hashlib,pathlib,sys
raw=pathlib.Path(sys.argv[1]).read_bytes();assert hashlib.sha256(raw).hexdigest()=='11b6e77b30626a529693952696221be03cd095aef19542cb348115a5250bc80e';s=raw.decode()
def rep(a,b):
 global s
 assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
rep('222-M16B — PIVOT DRIVE','222-M17D — COMBO FLOW')
rep("logo.textContent='222 M16B'","logo.textContent='222 M17D'")
rep('''     const duration=Math.min(126/Math.sqrt(b.speed34||1),q?q.act.d*q.act.contact*.8:145);
     scene.link7[i]={pose:scene.last[i],t:now-Math.min(16,dt),duration};''','''     // M17: finish a pose handoff before either striker's protected contact.
     const priorPhase=old?phase7(old.act,now):0;
     const combo=q&&old&&q!==old&&!q.leggy&&!old.leggy&&!q.feint&&!old.feint&&!enter&&priorPhase>=.47&&priorPhase<=.78;
     const start=now-(combo?Math.min(8,Math.max(0,dt)*.5):Math.min(16,dt));
     let duration=combo?Math.min(156/Math.sqrt(b.speed34||1),q.act.d*q.act.contact*.90):Math.min(126/Math.sqrt(b.speed34||1),q?q.act.d*q.act.contact*.8:145);
     if(combo)for(const active of current)if(active){
       const contactStart=active.act.t+active.act.d*(active.act.contact-.06);
       const contactEnd=active.act.t+active.act.d*(active.act.contact+.06);
       if(now<=contactEnd)duration=Math.min(duration,Math.max(0,contactStart-start));
     }
     scene.link7[i]=duration>0?{pose:scene.last[i],t:start,duration}:null;''')
pathlib.Path(sys.argv[2]).write_bytes(s.encode())
