import hashlib,pathlib,sys
raw=pathlib.Path(sys.argv[1]).read_bytes();assert hashlib.sha256(raw).hexdigest()=='8711f06ed12a16880d94ad3d87d657c9595cb01fbeab5bbd8932ef17f63c48bf';s=raw.decode()
def rep(a,b):
 global s
 assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
rep('222-M15I — KICK CHAMBER','222-M16B — PIVOT DRIVE')
rep("logo.textContent='222 M15I'","logo.textContent='222 M16B'")
rep('for(const q of current)if(q)strike7(fs[q.i],fs[1-q.i],q,beats[q.i],b,sc);','''for(const q of current)if(q)strike7(fs[q.i],fs[1-q.i],q,beats[q.i],b,sc);
 // M16B: refine the planted foot after torso and strike planning, without
 // changing shoulder reach, weight transfer, or the existing impact clock.
 for(const q of current)if(q&&!q.leggy&&!q.feint){
   const r=fs[q.i].p,t=beats[q.i],heel=r.heel7||0,theta=heel*.396,
     advance=C(q.push*.67,0,65),lift=cycle7(t.p,.04,t.t-.083)+cycle7(t.p,t.until+.102,.963);
   const toeX=55,toeY=54,dx=toeX*(1-Math.cos(theta))+toeY*Math.sin(theta)-27*heel,
     dy=toeY*(1-Math.cos(theta))-toeX*Math.sin(theta)+4*heel;
   leg(r,0,shift(r.legs[0].target,dx,dy));
   leg(r,1,shift(r.legs[1].target,0,3*lift*(1-S(advance/12))));
 }''')
pathlib.Path(sys.argv[2]).write_bytes(s.encode())
