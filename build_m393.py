from pathlib import Path
import sys,hashlib
p=Path(sys.argv[1]); s=p.read_bytes().decode(); assert hashlib.sha256(s.encode()).hexdigest()=='9638eb2c6f46a11bc48975ed637fccfdf343c42d0e708e69e389c321306f60d4'
anchor=' function releaseTailM386(fs,b,sc,now,tr,live,end,dt){'
assert s.count(anchor)==1
s=s.replace(anchor,''' // M393: use elapsed render time, not a minimum displacement per callback.
 // This makes the shared release envelope consistent on 60/120Hz and bursty RAF.
 function releaseBudgetM393(dt,sc,rate,base){
  if(!Number.isFinite(dt)||!Number.isFinite(sc)||!Number.isFinite(rate)||!(dt>0&&dt<=100&&sc>0&&rate>0))return 0;
  return base*sc*Math.min(dt/16.667,3)*Math.sqrt(rate);
 }
'''+anchor)
old='6.8*sc*C(dt/16.667,.25,3)*Math.sqrt(motionRate318(b))'; assert s.count(old)==2
s=s.replace(old,'releaseBudgetM393(dt,sc,motionRate318(b),6.8)')
old='(active||q.arm130||q.paired155?5.4:6.8)*sc*C(dt/16.667,.25,3)*Math.sqrt(motionRate318(b))';assert s.count(old)==1
s=s.replace(old,'releaseBudgetM393(dt,sc,motionRate318(b),active||q.arm130||q.paired155?5.4:6.8)')
assert s.count('222 M392')==1 and s.count('Ver.222-M392')==1
s=s.replace('222 M392','222 M393').replace('Ver.222-M392','Ver.222-M393')
assert hashlib.sha256(s.encode()).hexdigest()=='ba4c62ab86094df9b4ee2bf062147042d8268d3e7195e3bb855103ca5a20d52d'
Path(sys.argv[2]).write_bytes(s.encode())
