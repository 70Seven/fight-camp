from pathlib import Path
p=Path('index.html')
s=p.read_bytes()
t=s.decode()
def rep(a,b):
 global t
 assert t.count(a)==1,(a,t.count(a))
 t=t.replace(a,b)
rep('safeAfterDeadline387:0};','safeAfterDeadline387:0,lateMotion388:0,hardTravel388:0};')
rep('  if(now>q.hardUntil387){scene.releaseTailM386=null;tallyM386.hardExpired387++;return;}\n  if(now>q.until&&!q.limited387&&!q.extended387){scene.releaseTailM386=null;tallyM386.expired++;return;}\n  if(dt===0)return;', '''  if(dt===0)return;
  // M388: check the current painted-frame travel before retiring the tail.
  // The preceding frame can be safe while the next idle correction jumps.
  const hardExpired=now>q.hardUntil387;''')
rep('  if(now>q.until&&q.limited387&&!q.extended387){q.extended387=true;tallyM386.extended387++;}', '''  if(hardExpired){
   scene.releaseTailM386=null;tallyM386.hardExpired387++;
   if(d>limit)tallyM386.hardTravel388++;
   return;
  }
  if(now>q.until&&!q.extended387){
   if(!q.limited387&&d<=limit){scene.releaseTailM386=null;tallyM386.expired++;return;}
   if(!q.limited387&&d>limit)tallyM386.lateMotion388++;
   q.extended387=true;tallyM386.extended387++;
  }''')
rep("logo.textContent='222 M387'","logo.textContent='222 M388'")
rep("document.title='FIGHT CAMP — Ver.222-M387'","document.title='FIGHT CAMP — Ver.222-M388'")
p.write_bytes(t.encode())
