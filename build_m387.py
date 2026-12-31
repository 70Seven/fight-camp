from pathlib import Path
import sys,hashlib
p=Path(sys.argv[1] if len(sys.argv)>1 else 'index.html')
b=p.read_bytes()
assert hashlib.sha256(b).hexdigest()=='3caf16cfc50f5be100ec14ae1fd1b36d73ecfab42f4f12e4ca4ebceed128e083'
s=b.decode('utf-8')
def change(a,b):
 global s
 assert s.count(a)==1,(a[:100],s.count(a))
 s=s.replace(a,b,1)
change('const tallyM386={started:0,checked:0,limited:0,settled:0,interrupted:0,expired:0,invalid:0};','const tallyM386={started:0,checked:0,limited:0,settled:0,interrupted:0,expired:0,invalid:0,extended387:0,hardExpired387:0,safeAfterDeadline387:0};')
change('scene.releaseTailM386={until:now+180,pos:b.pos,good:0}', 'scene.releaseTailM386={until:now+180,hardUntil387:now+420,pos:b.pos,good:0,goodMs387:0,limited387:false,extended387:false}')
change('  if(now>q.until){scene.releaseTailM386=null;tallyM386.expired++;return;}\n  if(dt===0)return;', '''  // M387: do not abruptly retire an idle recovery that is still visibly
  // converging. Allow a short conditional extension, never across a new action.
  if(now>q.hardUntil387){scene.releaseTailM386=null;tallyM386.hardExpired387++;return;}
  if(now>q.until&&!q.limited387&&!q.extended387){scene.releaseTailM386=null;tallyM386.expired++;return;}
  if(dt===0)return;''')
change('  if(d<=limit){if(++q.good>=2){scene.releaseTailM386=null;tallyM386.settled++;}return;}\n  q.good=0;','''  if(d<=limit){
   q.limited387=false;q.good++;q.goodMs387+=dt;
   // A pair of very fast repaint callbacks is not evidence of stable recovery.
   if(q.good>=2&&q.goodMs387>=45){scene.releaseTailM386=null;tallyM386.settled++;if(now>q.until)tallyM386.safeAfterDeadline387++;}
   return;
  }
  q.good=0;q.goodMs387=0;q.limited387=true;''')
# Retain the ability to finish measuring a quiet extension even if its first post-deadline frame is safe.
change('  tallyM386.checked++;\n  if(d<=limit){','''  tallyM386.checked++;
  if(now>q.until&&q.limited387&&!q.extended387){q.extended387=true;tallyM386.extended387++;}
  if(d<=limit){''')
change("const logo=document.querySelector('.logo small');if(logo)logo.textContent='222 M386';", "const logo=document.querySelector('.logo small');if(logo)logo.textContent='222 M387';")
change("document.title='FIGHT CAMP — Ver.222-M386';", "document.title='FIGHT CAMP — Ver.222-M387';")
p.write_bytes(s.encode('utf-8'))
