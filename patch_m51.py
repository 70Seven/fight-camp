from pathlib import Path
import hashlib
src=Path('index.html')
s=src.read_bytes().decode(); assert hashlib.sha256(src.read_bytes()).hexdigest()=='8a2abb45782c9b8b033b77fa0ee905e183fcbb6655be31a0f54b340c4bd5751c'
def rep(a,b):
 global s
 assert s.count(a)==1,(a[:90],s.count(a));s=s.replace(a,b)
rep('<!-- 222-M50 REVERSAL ARC:', '<!-- 222-M51 REVERSAL FLOW: temporal coherence for pelvis and trunk corrections. -->\n<!-- 222-M50 REVERSAL ARC:')
rep('FIGHT CAMP V222-M50 — REVERSAL ARC','FIGHT CAMP V222-M51 — REVERSAL FLOW')
rep("logo.textContent='222 M50'","logo.textContent='222 M51'")
rep('function reversalClear50(fs,b,sc,now,tr,live,end){','''const tallyM51={frames:0,accepted:0,forcedRelease:0,peakLiftStep:0,peakTurnStep:0,turnFlips:0,raw:0,final:0};
function reversalClear50(fs,b,sc,now,tr,live,end){''')
rep('const t=C((now-tr.t)/tr.d),w=gate(t,.20,.42,.64,.90);if(w<=0)return;','''const t=C((now-tr.t)/tr.d),w=gate(t,.20,.42,.64,.90);if(w<=0)return;
 // Preserve the chosen trunk direction and rate-limit the correction itself,
 // not the underlying roll. Reset per transition or after a suspended frame.
 let q=scene.rev51;
 if(!q||q.tr!==tr||now-q.at>100||now<q.at){q=scene.rev51={tr,at:now,lift:0,turn:0,dir:null};}
 const ticks=C((now-q.at)/16.667,.5,3),liftStep=12*ticks,turnStep=.021*ticks;
 const prevLift=q.lift,prevTurn=q.turn;q.at=now;''')
rep('const raw=score(before);if(!Number.isFinite(raw)||raw<.2)return;','''const raw=score(before);if(!Number.isFinite(raw)||raw<.2){q.lift=0;q.turn=0;return;}''')
rep('for(const turn of [0,-.07,.07])for(const factor of [1,.55]){\n   a.p=clone(base);a.p.dy-=40*w*factor;a.p.angle+=turn*w*factor;','''for(const turn of q.dir===null?[0,-.07,.07]:[0,q.dir*.07])for(const factor of [1,.75,.55,.30]){
   const dl=C(40*w*factor,Math.max(0,prevLift-liftStep),prevLift+liftStep);
   const da=C(turn*w*factor,prevTurn-turnStep,prevTurn+turnStep);
   // Do not let a rate limit keep the correction alive beyond its phase envelope.
   const liftCmd=Math.min(dl,40*w),turnCmd=C(da,-.07*w,.07*w);
   a.p=clone(base);a.p.dy-=liftCmd;a.p.angle+=turnCmd;''')
rep('bestScore=cost;best={p:clone(a.p),foot,knee,lift};','bestScore=cost;best={p:clone(a.p),foot,knee,lift,liftCmd,turnCmd};')
rep('a.p=best?best.p:base;tallyM50.frames++;','''a.p=best?best.p:base;
 q.lift=best?.liftCmd||0;q.turn=best?.turnCmd||0;
 if(best&&q.dir===null&&Math.abs(q.turn)>.001)q.dir=Math.sign(q.turn);
 tallyM51.frames++;tallyM51.raw+=raw;tallyM51.final+=bestScore;
 if(best)tallyM51.accepted++;else if(prevLift>liftStep||Math.abs(prevTurn)>turnStep)tallyM51.forcedRelease++;
 tallyM51.peakLiftStep=Math.max(tallyM51.peakLiftStep,Math.abs(q.lift-prevLift));
 tallyM51.peakTurnStep=Math.max(tallyM51.peakTurnStep,Math.abs(q.turn-prevTurn));
 if(q.turn*prevTurn<0)tallyM51.turnFlips++;
 tallyM50.frames++;''')
rep('window.ringsideMotionM50={','window.ringsideMotionM51={diagnostics:()=>({...tallyM51})};\nwindow.ringsideMotionM50={')
data=s.encode()
assert len(data)==7927396
assert hashlib.sha256(data).hexdigest()=='4d9a979a32475d1adddb1c47cfb00fdc825a64179d05ad26290d4093265f09d2'
assert hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()=='4e1bade033da72fe4d8318dcf250a48f2110556c'
Path('mma-career-v222-M51.html').write_bytes(data)
