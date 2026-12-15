import hashlib,pathlib,sys
raw=pathlib.Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest()=='1721520b2db60490fd8af2ceb1f7e4c68e33b1fb8c54df5c3e6e024ebf3086ba'
s=raw.decode()
def replace(a,b):
 global s
 assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
replace('222-M13 — MOTION TEMPO','222-M14C — LANDING FLOW')
replace("logo.textContent='222 M13'","logo.textContent='222 M14C'")
replace('q.land={at:now,poses:scene.last.map(captureActor)};tallyM9.landings++;','''// M14C: lock the settling duration at entry; on sparse frames allow
   // three displayed steps instead of compressing the entire weight shift.
   const nominal=Math.min(125,Math.max(65,q.tr.d*.19));
   const settle=dt>40&&dt<=100?L(nominal,Math.max(nominal,Math.min(200,3*dt)),step(dt,40,60)):nominal;
   q.land={at:now,poses:scene.last.map(captureActor),d:settle};tallyM9.landings++;''')
replace('const t=step(now-q.land.at,0,Math.min(125,Math.max(65,q.tr.d*.19)));','const t=step(now-q.land.at,0,q.land.d);')
result=s.encode()
assert hashlib.sha256(result).hexdigest()=='2519daa8c42190f410a1fb0149eedaf8f6a1458a5bee22463553ddc522b0da72'
pathlib.Path(sys.argv[2]).write_bytes(result)
