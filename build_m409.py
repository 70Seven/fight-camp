from pathlib import Path
import hashlib,re,sys
base=Path(sys.argv[1]); data=base.read_bytes(); assert hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()=='73c85bdb2089f02d70438d074ab58bba86ef1514'
s=data.decode(); edits=[('222 M408','222 M409'),('Ver.222-M408','Ver.222-M409'),('if(reduced()||paused||now-J.lastCapture<44)return;', '''// M409: capture real cinematic frames at a higher cadence near the decision.
 const clip409=J.highlight221,e409=b.cine39;
 const dense409=clip409?.b===b&&e409&&e409.m!=='判定'&&now-e409.start>=0&&now-e409.start<=1550;
 if(reduced()||paused||now-J.lastCapture<(dense409?32:44))return;'''),('if(rows.length<88&&f.t-rows.at(-1).t>=72)rows.push(f);','''// M409: preserve actual source frames rather than throwing away every other
   // finishing frame. Cap retained pixel storage; the final frame is always
   // appended by finish even if the budget is exhausted.
   const pixels=q.pixels409??(q.pixels409=rows.reduce((n,v)=>n+v.canvas.width*v.canvas.height,0));
   const cost=f.canvas.width*f.canvas.height;
   if(rows.length<116&&pixels+cost<=15000000){rows.push(f);q.pixels409=pixels+cost;stats.dense409=(stats.dense409||0)+1;}else stats.capped409=(stats.capped409||0)+1;''')]
for a,b in edits:
 assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b,1)
p=Path(sys.argv[2]);p.write_bytes(s.encode());assert re.findall(rb'[A-Za-z0-9+/=]{300,}',data)==re.findall(rb'[A-Za-z0-9+/=]{300,}',p.read_bytes());assert hashlib.sha256(p.read_bytes()).hexdigest()=='ebe94a99e2ccee441f3aae68b6d9c247eb299cda98a8fcb88941ccae02dc7d84'
