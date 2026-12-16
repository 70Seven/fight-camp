import hashlib,sys,pathlib
raw=pathlib.Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest()=='9bf1c824aa94387b3216b3ca5a3303bce841ed02d0439cdcd5a5a44abfb5ce94'
s=raw.decode()
def rep(a,b):
 global s
 assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
rep('222-M19 — COUNTER FLOW','222-M20 — RECOIL FLOW')
rep("logo.textContent='222 M19'","logo.textContent='222 M20'")
rep(''' sit7(r);
 const n=rot(r,R.neck);
 for(let j=0;j<2;j++){
   const a=r.arms[j].target;arm(r,j,shift(a,n[0]-oldN[0],n[1]-oldN[1]));''',''' // M20: after an unblocked straight/jab, let the torso turn and the
 // knees absorb the recoil while the feet stay on their existing anchors.
 // Start beyond the contact protection window and return to neutral smoothly.
 const recover=q.hit&&!blocked&&!q.feint&&headshot&&!high
   ?gate(p,Math.max(at+.065,until+.018),Math.max(at+.065,until+.018)+.115,.775,.985)*force:0;
 r.turnM1-=(k==='jab'?12:20)*recover;
 r.dy+=(k==='jab'?6:11)*recover;
 sit7(r);
 const n=rot(r,R.neck);
 for(let j=0;j<2;j++){
   const a=r.arms[j].target;arm(r,j,shift(a,n[0]-oldN[0],n[1]-oldN[1]));''')
rep('''   else arm(r,j,shift(n,j?120:28,(j?79:48)+(knee?43:0)),weight*.79);''','''   else {
     arm(r,j,shift(n,j?120:28,(j?79:48)+(knee?43:0)),weight*.79);
     // Recover the rear glove first, without changing the actual guard state.
     if(recover)arm(r,j,shift(n,j?102:24,j?9:5),recover*(j?.24:.58));
   }''')
pathlib.Path(sys.argv[2]).write_bytes(s.encode())
