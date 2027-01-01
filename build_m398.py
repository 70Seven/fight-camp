from pathlib import Path
import sys,hashlib
src,dst=map(Path,sys.argv[1:3]); raw=src.read_bytes(); assert hashlib.sha256(raw).hexdigest()=='94ab58eb03ce7166df2a2bf27c8133377ee851c5133980eaa84ed6df01a39418'
s=raw.decode('utf-8')
def rep(a,b):
 global s
 if s.count(a)==0 and "\n" in a: a=a.replace("\n","\r\n"); b=b.replace("\n","\r\n")
 assert s.count(a)==1,(a[:80],s.count(a)); s=s.replace(a,b)
rep("const isStand=(b,tr,rm)=>!rm&&", """// M398: all standing KO passes must agree on the actual decisive contact.
// A stale hit, a miss, or a blow from the defeated fighter cannot author a collapse.
function decisiveContact398(e,h){
 return !!(e?.m==='KO/TKO'&&[1,-1].includes(e.r)&&h&&kinds.has(h.k)&&h.w===(e.r===1?0:1)&&Number.isFinite(h.t)&&h.t>=e.start-40&&h.t<=e.start+720&&h.damage>0);
}
window.decisiveContactM398=decisiveContact398;
const isStand=(b,tr,rm)=>!rm&&""")
rep("(b.cine39.m==='KO/TKO'&&b.cine39.r&&kinds.has(scene42.hit?.k)&&scene42.hit.t>=b.cine39.start-40));", "decisiveContact398(b.cine39,scene42.hit));")
rep("if(!h||now<h.t)return;\n const a=fs[1-loser]", "if(!decisiveContact398(e,h)||now<h.t)return;\n const a=fs[1-loser]")
rep("if(!e||e.m!=='KO/TKO'||b.range===3||!e.r||!hit||!kinds.has(hit.k)||hit.t<e.start-40||hit.t>e.start+720)return;", "if(b.range===3||!decisiveContact398(e,hit))return;")
rep("if(rm||!end||e?.m!=='KO/TKO'||!hit||hit.t<e.start-80||view.now<hit.t||tr||!(dt>=0&&dt<=100)||!(sc>0))", "if(rm||!end||!decisiveContact398(e,hit)||view.now<hit.t||tr||!(dt>=0&&dt<=100)||!(sc>0))")
rep("222 M397'", "222 M398'")
rep("Ver.222-M397'", "Ver.222-M398'")
dst.write_bytes(s.encode()); print(len(dst.read_bytes()),hashlib.sha256(dst.read_bytes()).hexdigest())
