"""Hash-gated FIGHT CAMP M391 -> M392 animation-only patch."""
import hashlib, pathlib, sys
src,dst=map(pathlib.Path,sys.argv[1:3]); raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='d8890703763e2aa9488351aef72e7b3bb6f70440104af0e9c8d78e645a6f7f59'
s=raw.decode('utf-8')
def replace(old,new):
 global s
 assert s.count(old)==1, old[:120]
 s=s.replace(old,new,1)
replace('sameInstant391:0};','sameInstant391:0,activeRepaint392:0};')
replace("if(dt===0)return idle&&stable?'repaint391':'interrupt';", """// M392: repainting an unchanged live release must not cancel it either.
  // An expired live action may not be held; foreign actions are rejected above.
  if(dt===0)return stable&&(idle||now<=q.until)?'repaint391':'interrupt';""")
replace('   // Freeze only compatible idle mat frames. The final writer below repeats\n   // the painted pair after all competing contact corrections have run.\n   scene.releaseRepaint391=scene.frame342;tallyM381.sameInstant391++;return;', '''   // Freeze compatible stable mat frames (idle or the same active release).
   // The final writer repeats the painted pair after competing corrections.
   scene.releaseRepaint391=scene.frame342;tallyM381.sameInstant391++;
   if(!idle)tallyM381.activeRepaint392++;
   return;''')
replace('222 M391','222 M392');replace('Ver.222-M391','Ver.222-M392')
dst.write_bytes(s.encode('utf-8'))
