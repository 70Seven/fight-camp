"""Rebuild M22 only from the exact released M21 bytes."""
import hashlib, pathlib, sys
raw=pathlib.Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest()=="944ae2f684f9bd8bd98ce05540b6681e3a67836e8553d317d0074a71b9799cb9"
s=raw.decode("utf-8")
def rep(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a))
    s=s.replace(a,b)
rep('222-M21 — STRIKE RHYTHM','222-M22 — EXCHANGE BRIDGE')
rep("logo.textContent='222 M21'","logo.textContent='222 M22'")
rep('function plan7(a,v,q,t,b,sc){','''// M22: The M21 solo plan uses a fixed apex while a double exchange uses
// the instantaneous body. Switching formulas mid-retraction can make a
// fighter lurch forward when the other attack expires. Blend only the
// *visual* correction in action-phase time. The protected impact keeps the
// original plan; neither the strike clock nor the result is changed.
const tallyM22={switches:0,blended:0};
function exchangeWeight22(q,t){
 const desired=+view.duel21;
 const m=q.mode22??={from:desired,to:desired,at:t.p};
 const value=()=>m.from===m.to?m.to:L(m.from,m.to,step(t.p,m.at,m.at+.145));
 if(m.to!==desired){
   m.from=value();m.to=desired;m.at=t.p;tallyM22.switches++;
 }
 const blend=value();
 const protect=gate(t.p,t.t-.145,t.t-.055,t.t+.055,t.t+.145);
 const weight=L(blend,desired,protect);
 if(weight>0&&weight<1)tallyM22.blended++;
 return weight;
}
function plan7(a,v,q,t,b,sc){''')
rep(''' const solo=!view.duel21,apex=solo?{angle:q.style[0],dx:q.push,dy:q.style[2],turnM1:q.style[1]}:r;
 const local=loc(a,b,sc,q.goal),base=leggy?rot(apex,R.th[1]):sh(apex,q.hand),
   l=localBones[+leggy][leggy?1:q.hand],radius=knee?l.l:(l.l+l.r)*(leggy?.985:.991),
   dy=local[1]-base[1],span=Math.sqrt(Math.max(.035*radius*radius,radius*radius-dy*dy));
 const bias=local[0]-base[0]-span;
 // Root adjustments are bounded and only made while driving into the target.
 // Misses must fall short even if the other fighter is moving towards us.
 const correction=q.avoid?0:C(bias,knee?-33:leggy?0:q.blocked?-7:-26,high?51:leggy?32:36)*(solo?t.hip:t.extension);
 q.adjust=correction;''',''' const weight=exchangeWeight22(q,t);
 const local=loc(a,b,sc,q.goal),l=localBones[+leggy][leggy?1:q.hand],
   radius=knee?l.l:(l.l+l.r)*(leggy?.985:.991);
 const correction=solo=>{
   const apex=solo?{angle:q.style[0],dx:q.push,dy:q.style[2],turnM1:q.style[1]}:r;
   const base=leggy?rot(apex,R.th[1]):sh(apex,q.hand);
   const dy=local[1]-base[1],span=Math.sqrt(Math.max(.035*radius*radius,radius*radius-dy*dy));
   const bias=local[0]-base[0]-span;
   return q.avoid?0:C(bias,knee?-33:leggy?0:q.blocked?-7:-26,high?51:leggy?32:36)*(solo?t.hip:t.extension);
 };
 q.adjust=weight===0?correction(true):weight===1?correction(false):L(correction(true),correction(false),weight);''')
rep('window.ringsideMotionM11={diagnostics:()=>({...tallyM11})};','window.ringsideMotionM22={diagnostics:()=>({...tallyM22})};\nwindow.ringsideMotionM11={diagnostics:()=>({...tallyM11})};')
pathlib.Path(sys.argv[2]).write_bytes(s.encode("utf-8"))
