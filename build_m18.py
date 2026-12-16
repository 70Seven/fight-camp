import hashlib,sys,pathlib
raw=pathlib.Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest()=='a4f3f4ef81788066559d2b2087f1a9eeec6d3a332c4612c0c40d5a4382751bdc'
s=raw.decode()
def rep(a,b):
 global s
 assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
rep('222-M17D — COMBO FLOW','222-M18 — SHOULDER FLOW')
rep("logo.textContent='222 M17D'","logo.textContent='222 M18'")
rep('r.turnM1=c[1]*shoulder+(counter?-14:0)*load;', '''r.turnM1=c[1]*shoulder+(counter?-14:0)*load;
 // M18: pre-rotate the rear shoulder into the load, then drive through.
 // The extra rotation ends before extension; impact and foot clocks stay intact.
 if(k==='punch')r.turnM1-=10*cycle7(p,0,c[3]);''')
rep('''   const turn=(p.turnM1||0)/83;
   if(turn>.001){ctx.translate(256,0);ctx.scale(1-.13*turn,1);ctx.translate(-256,0)}''','''   const turn=(p.turnM1||0)/83;
   // M18: the chest follows the turning shoulder instead of shrinking the
   // entire waist and shorts. A small signed shear pivots around the belt.
   if(scene.inStand7&&!view.tr&&!view.end&&Math.abs(turn)>.001){
     const a=C(turn,-.45,1),shear=-.061*a;
     ctx.transform(1,0,shear,1,-shear*R.hip[1],0);
   }
   if(turn>.001){ctx.translate(256,0);ctx.scale(1-.13*turn,1);ctx.translate(-256,0)}''')
rep(''' const behind=(p.turnM1||0)>35;
 if(!farSide&&behind)lower(1);
 part('head',R.neck,R.head,n,face,1);
 if(!farSide&&!behind)lower(1);''',''' // M18: a continuous depth handoff for the lead glove at the face.
 // Only upright exchanges use the soft crossing; mat layering stays exact.
 const depth=scene.inStand7&&!view.tr&&!view.end?step(p.turnM1||0,24,46):+(p.turnM1>35);
 if(!farSide&&depth>0)lower(1);
 part('head',R.neck,R.head,n,face,1);
 if(!farSide&&depth<1){ctx.save();ctx.globalAlpha*=1-depth;lower(1);ctx.restore()}''')
pathlib.Path(sys.argv[2]).write_bytes(s.encode())
