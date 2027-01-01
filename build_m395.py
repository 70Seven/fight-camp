from pathlib import Path
import sys,hashlib
src=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(src).hexdigest()=='677f1c2e97e2e5a8fa80f33854b31f624aab0947e9457599517c11002df6032e'
s=src.decode()
old='''   scene.fall={e,keys:[[0,clone(start)],[.079,recoil],[.242,hinge],[.49,knee],[.681,hip],[.828,back],[1,settle]]}'''
new='''   // M395: individual strike reactions share the existing hip/back landing
   // and ground-contact solver, but do not all use the same upright collapse.
   // Local rig-space poses; never change the hit, winner, or action clock.
   let reaction='punch', middle=hinge, buckle=knee, first=recoil;
   if(body){
     reaction='knee';
     middle=pose(.18,-16,117,.045,[[279,342],[391,315]],[[101,706],[348,701]]);
     buckle=pose(-.40,-24,194,-.025,[[174,475],[318,410]],[[124,718],[399,714]]);
   }else if(low){
     reaction='lowkick';
     middle=pose(-.12,-17,100,-.045,[[210,276],[365,300]],[[112,706],[368,710]]);
     buckle=pose(-.49,-24,188,-.04,[[147,483],[338,370]],[[138,723],[414,718]]);
   }else if(hit.k==='highkick'){
     reaction='highkick';
     first=pose(-.35,-24,22,-.28,[[214,164],[371,190]],[[108,701],[325,695]]);
     middle=pose(-.43,-25,86,-.12,[[173,272],[365,262]],[[93,701],[345,700]]);
     buckle=pose(-.66,-24,168,-.045,[[126,468],[332,394]],[[121,713],[399,712]]);
   }
   scene.fall={e,keys:[[0,clone(start)],[.079,first],[.242,middle],[.49,buckle],[.681,hip],[.828,back],[1,settle]]};
   tallyM395[reaction]++;'''
assert s.count(old)==1;s=s.replace(old,new)
old2='function finishFall(fs,b,sc,now){'
new2='''const tallyM395={punch:0,knee:0,lowkick:0,highkick:0};
window.strikeFallM395={diagnostics:()=>({...tallyM395})};
function finishFall(fs,b,sc,now){'''
assert s.count(old2)==1;s=s.replace(old2,new2)
for a,b in [('222 M394','222 M395'),('Ver.222-M394','Ver.222-M395')]:
 assert s.count(a)==1;s=s.replace(a,b)
out=s.encode()
assert hashlib.sha256(out).hexdigest()=='cb55e89259d8a28fc1d5cd8937c86271682ed040afd8204346500cd485152add'
Path(sys.argv[2]).write_bytes(out)
