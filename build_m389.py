from pathlib import Path
import sys
src=Path(sys.argv[1]); dst=Path(sys.argv[2]); s=src.read_bytes().decode('utf-8')
def rep(a,b):
 global s
 assert s.count(a)==1, (a[:80],s.count(a));s=s.replace(a,b)
rep('hardTravel388:0};','hardTravel388:0,bridge389:0,bridgeFrames389:0,bridgeSettled389:0,peakTravel389:0};')
rep('const hardExpired=now>q.hardUntil387;', 'const pastBridge=now>q.hardUntil387;')
rep('''  if(hardExpired){
   scene.releaseTailM386=null;tallyM386.hardExpired387++;
   if(d>limit)tallyM386.hardTravel388++;
   return;
  }
  if(now>q.until&&!q.extended387){
   if(!q.limited387&&d<=limit){scene.releaseTailM386=null;tallyM386.expired++;return;}
   if(!q.limited387&&d>limit)tallyM386.lateMotion388++;
   q.extended387=true;tallyM386.extended387++;
  }''','''  // M389: 420ms is a diagnostic threshold, not permission to snap.
  // The bridge owns only compatible idle frames and always follows the
  // immediately preceding painted pose. Any real attack or role change
  // still interrupts above; this never holds the simulation clock.
  if(pastBridge){
   if(!q.bridge389){q.bridge389=true;tallyM386.bridge389++;}
   tallyM386.bridgeFrames389++;
  }
  if(now>q.until&&!q.extended387&&d>limit){
   if(!q.limited387)tallyM386.lateMotion388++;
   q.extended387=true;tallyM386.extended387++;
  }''')
rep('if(q.good>=2&&q.goodMs387>=45){scene.releaseTailM386=null;tallyM386.settled++;if(now>q.until)tallyM386.safeAfterDeadline387++;}', 'if(now>=q.until&&q.good>=2&&q.goodMs387>=45){scene.releaseTailM386=null;tallyM386.settled++;if(now>q.until)tallyM386.safeAfterDeadline387++;if(q.bridge389)tallyM386.bridgeSettled389++;}')
rep('solveReleaseM380(apply,delta,d,limit,false);tallyM386.limited++;','solveReleaseM380(apply,delta,d,limit,false);tallyM386.limited++;\n  const shown=delta();if(Number.isFinite(shown))tallyM386.peakTravel389=Math.max(tallyM386.peakTravel389,shown/limit);')
rep("'222 M388'","'222 M389'");rep('Ver.222-M388','Ver.222-M389')
dst.write_bytes(s.encode('utf-8'))
