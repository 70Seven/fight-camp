from pathlib import Path
import sys
p=Path(sys.argv[1]); s=p.read_bytes().decode('utf-8')
def one(a,b):
 global s
 assert s.count(a)==1,(a,s.count(a))
 s=s.replace(a,b,1)
one('if(scene.release31)scene.release31.until+=dt;', '''if(scene.release31)scene.release31.until+=dt;
     // M391: preserve the remaining idle recovery time across a pause.
     if(scene.releaseTailM386){scene.releaseTailM386.until+=dt;scene.releaseTailM386.hardUntil387+=dt;}
     if(scene.lastPair348)scene.lastPair348.at+=dt;''')
one('bridgeSettled390:0};','bridgeSettled390:0,sameInstant391:0};')
one("  if(interrupted||!(dt>0&&dt<=100))return 'interrupt';\n  if(foreign)return 'foreign382';\n  if(!compatible)return 'incompatible';", "  if(interrupted||!(dt>=0&&dt<=100))return 'interrupt';\n  if(foreign)return 'foreign382';\n  if(!compatible)return 'incompatible';\n  if(dt===0)return idle&&stable?'repaint391':'interrupt';")
one("  if(window381!=='normal'&&window381!=='extended'){", """  if(window381==='repaint391'){
   // Freeze only compatible idle mat frames. The final writer below repeats
   // the painted pair after all competing contact corrections have run.
   scene.releaseRepaint391=scene.frame342;tallyM381.sameInstant391++;return;
  }
  if(window381!=='normal'&&window381!=='extended'){""")
one('   releaseTailM386(fs,b,sc,now,tr,live,end,dt);\n   scene.last=fs.map(captureActor);', '''   releaseTailM386(fs,b,sc,now,tr,live,end,dt);
   if(scene.releaseRepaint391===scene.frame342){
     for(const f of fs){const p=scene.last[f.i];f.x=p.x;f.y=p.y;f.p=clone(p.p);}
     scene.releaseRepaint391=null;
   }
   scene.last=fs.map(captureActor);''')
one("logo.textContent='222 M390';","logo.textContent='222 M391';")
one("document.title='FIGHT CAMP — Ver.222-M390';","document.title='FIGHT CAMP — Ver.222-M391';")
Path(sys.argv[2]).write_bytes(s.encode('utf-8'))
