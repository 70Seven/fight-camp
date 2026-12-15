import hashlib, pathlib, sys
raw=pathlib.Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest()=='eb78bfcbb4408928896bbcf83595b98e382e03e1dd511de2ce3ebe47abb1812f'
s=raw.decode()
def replace(a,b):
 global s
 assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
replace('222-M12 — LEVEL CHANGE','222-M13 — MOTION TEMPO')
replace("logo.textContent='222 M12'","logo.textContent='222 M13'")
replace('const max=10*sc*Math.sqrt(b.speed34||1)*C(dt/16.667,.25,5);','''// M13: sublinear allowance on sparse frames. Preserve the 60 Hz
 // allowance; avoid letting a single 15 Hz frame consume four full steps.
 const ticks=C(dt/16.667,.25,5);
 const max=10*sc*Math.sqrt(b.speed34||1)*(ticks<=1?ticks:Math.pow(ticks,.70));''')
pathlib.Path(sys.argv[2]).write_bytes(s.encode())
