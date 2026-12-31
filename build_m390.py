from pathlib import Path
import sys,hashlib
p=Path(sys.argv[1]); s=p.read_text()
assert hashlib.sha256(p.read_bytes()).hexdigest()=='85b88e7bb5a6ea9cb16fbb26ee357cfd329109af0aa6f184389c91110c15ff10'
def rep(a,b):
 global s
 assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
rep("return idle&&now<=q.until+400?'extended':'expired';", """// M390: the initial handoff can also be unsettled after its deadline.
  // Continue only while idle, compatible and in the same painted mat role.
  // Active actions still expire; the final idle tail takes over on settlement.
  return idle?'extended':'expired';""")
rep(' // Carry only within the same stable mat roles, for at most 400ms beyond it.', ' // Carry only within the same stable mat roles; 400ms is a diagnostic threshold.')
rep('foreign382:0,unstable382:0};','foreign382:0,unstable382:0,bridge390:0,bridgeFrames390:0,bridgeSettled390:0};')
rep("if(window381==='extended')tallyM381.extended++;", """if(window381==='extended'){
   tallyM381.extended++;
   if(now>q.until+400){if(!q.bridge390){q.bridge390=true;tallyM381.bridge390++;}tallyM381.bridgeFrames390++;}
  }""")
rep("if(d<=limit){if(window381==='extended')tallyM381.settled++;scene.releaseSettledM383", "if(d<=limit){if(window381==='extended')tallyM381.settled++;if(q.bridge390)tallyM381.bridgeSettled390++;scene.releaseSettledM383")
rep("if(d<=limit){if(!active){if(window381==='extended')tallyM381.settled++;if(q.expired348)","if(d<=limit){if(!active){if(window381==='extended')tallyM381.settled++;if(q.bridge390)tallyM381.bridgeSettled390++;if(q.expired348)")
rep('if(dt===0)return;\n  // M388:', '''if(dt===0){
   // Repaint of the same instant: do not advance the visual recovery or
   // replace its reference with an unbounded idle pose.
   for(const f of fs){const p=scene.last[f.i];f.x=p.x;f.y=p.y;f.p=clone(p.p);}
   tallyM386.sameInstant390++;return;
  }
  // M388:''')
rep('peakTravel389:0};','peakTravel389:0,sameInstant390:0};')
rep("logo.textContent='222 M389'","logo.textContent='222 M390'")
rep("document.title='FIGHT CAMP — Ver.222-M389'","document.title='FIGHT CAMP — Ver.222-M390'")
out=s.encode('utf-8')
assert hashlib.sha256(out).hexdigest()=='d0f21c7549c4a7b36780b5cda9e7dbf46b156f1e86c683273074950a733557a5'
Path(sys.argv[2]).write_bytes(out)
