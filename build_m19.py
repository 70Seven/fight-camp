import hashlib,sys,pathlib
raw=pathlib.Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest()=='e2517ef9de2647f73d2a26214c0a9fe30f52e114ab52d3073a97b53fddbda5d0'
s=raw.decode()
def rep(a,b):
 global s
 assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
rep('222-M18 — SHOULDER FLOW','222-M19 — COUNTER FLOW')
rep("logo.textContent='222 M18'","logo.textContent='222 M19'")
rep('''   if(scene.last&&(enter||old!==q&&cut(old)||otherOld!==other&&cut(otherOld)&&!q||''','''   // M19: carry the defensive pose into a newly started counter. Only
   // retain the pre-contact pose when there is time to finish the handoff.
   const reply=(b.speed34||1)===1&&q&&!old&&other&&other.hit&&other===otherOld&&!q.leggy&&!q.feint&&!other.feint&&!enter&&
     phase7(other.act,now)>=other.act.contact+.065&&phase7(other.act,now)<.86;
   if(scene.last&&(reply||enter||old!==q&&cut(old)||otherOld!==other&&cut(otherOld)&&!q||''')
rep('''     const start=now-(combo?Math.min(8,Math.max(0,dt)*.5):Math.min(16,dt));
     let duration=combo?Math.min(156/Math.sqrt(b.speed34||1),q.act.d*q.act.contact*.90):Math.min(126/Math.sqrt(b.speed34||1),q?q.act.d*q.act.contact*.8:145);
     if(combo)for(const active of current)if(active){''','''     const start=now-((combo||reply)?Math.min(8,Math.max(0,dt)*.5):Math.min(16,dt));
     let duration=(combo||reply)?Math.min(156/Math.sqrt(b.speed34||1),q.act.d*q.act.contact*.90):Math.min(126/Math.sqrt(b.speed34||1),q?q.act.d*q.act.contact*.8:145);
     if(combo||reply)for(const active of current)if(active){''')
pathlib.Path(sys.argv[2]).write_bytes(s.encode())
