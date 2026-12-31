from pathlib import Path
import hashlib
p=Path("index.html")
raw=p.read_bytes()
assert hashlib.sha256(raw).hexdigest()=="09d1cd3dd55669d09240d2c954c1775a789e7100401dbecf89cfc609f99fa55a", "Unexpected base"
s=raw.decode("utf-8")
changes=[["222 M373'","222 M374'"],["Ver.222-M373'","Ver.222-M374'"],["function draw(){const shot=f.findLast(v=>v.t-base<=q.t+1e-6)||f[0];if(q.shown!==shot){","// M374: update frame-dependent DOM only when the recorded frame changes.\n   function draw(){const shot=f.findLast(v=>v.t-base<=q.t+1e-6)||f[0];if(q.shown!==shot){"],["q.shown=shot;}for(const cell of root.querySelectorAll('.m305receipt'))","q.shown=shot;for(const cell of root.querySelectorAll('.m305receipt'))"],["nav306.forEach((b,i)=>b.disabled=target306(index,i===1)===undefined);input.value=q.t;sp[0].textContent=(q.t/1000).toFixed(1)+'s';buttons[0].textContent=q.play?'停止 Ⅱ':'再生 ▶';}","nav306.forEach((b,i)=>b.disabled=target306(index,i===1)===undefined);}\n     input.value=q.t;const stamp=(q.t/1000).toFixed(1)+'s';if(sp[0].textContent!==stamp)sp[0].textContent=stamp;const label=q.play?'停止 Ⅱ':'再生 ▶';if(buttons[0].textContent!==label)buttons[0].textContent=label;}"],["buttons[0].onclick=()=>{if(q.t>=total||(!q.play&&looping&&q.t<loopStart)){q.t=looping?loopStart:0;q.play=true;}else q.play=!q.play;schedule();};","// M374: pause always wins, including the held final frame of a loop.\n   buttons[0].onclick=()=>{if(q.play){q.play=false;}else{if(q.t>=total||(looping&&q.t<loopStart))q.t=looping?loopStart:0;q.play=!document.hidden;}schedule();};"]]
for a,b in changes:
    assert s.count(a)==1
    s=s.replace(a,b)
out=s.encode("utf-8")
assert hashlib.sha256(out).hexdigest()=="a7785ff67d4c34471ce0af491b8cdbcc66e4e238d2a6d8676115ef3fba03a9d1"
p.write_bytes(out)
