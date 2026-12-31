from pathlib import Path
import json,hashlib
p=Path('index.html')
b=p.read_bytes()
assert hashlib.sha256(b).hexdigest()=='aae6017d12348a4c8ae1772dbcf631bd7b742916816fc1a9480757cd268765c8'
s=b.decode('utf-8')
pairs=json.loads("[[\"222 M375\",\"222 M376\"],[\"Ver.222-M375\",\"Ver.222-M376\"],[\"   J.highlight221={b,r,m,anchor,frames,resultFrames240:frames.slice(),last240:null};stats.starts++;\",\"   // M376: retain the lead-up for result review without lengthening the live broadcast repeat.\\n   // Downsample older context, keep the near-decision frames at full capture cadence.\\n   const lead=m==='一本'?2400:m==='KO/TKO'?1800:2700;\\n   const earlier=J.frames.filter(f=>f.round===b.r&&f.t>=anchor-lead&&f.t<frames[0].t);\\n   const context=[];for(const f of earlier){if(!context.length||f.t-context.at(-1).t>=100)context.push(f);}\\n   const resultFrames240=[...context,...frames];\\n   J.highlight221={b,r,m,anchor,frames,resultFrames240,last240:null};stats.starts++;stats.context376=(stats.context376||0)+context.length;\"],[\"if(rows.length<72&&f.t-rows.at(-1).t>=72)rows.push(f);\",\"if(rows.length<88&&f.t-rows.at(-1).t>=72)rows.push(f);\"],[\"root.querySelector('.m222title').textContent='決着からフィニッシュ演出まで';\",\"root.querySelector('.m222title').textContent='決着前の攻防とフィニッシュ';\"],[\"   const range373=document.createElement('i');range373.className='m373range';\",\"   if(data.method!=='判定'&&anchor!==null&&anchor-base>750){\\n     const prelude=document.createElement('i');prelude.className='m376prelude';prelude.setAttribute('aria-hidden','true');prelude.style.width=(100*(anchor-base)/total)+'%';track306.prepend(prelude);\\n     const info=root.querySelector('.m221caption');info.textContent+=' / 決着直前 '+((anchor-base)/1000).toFixed(1)+'秒の攻防を収録';\\n   }\\n   const range373=document.createElement('i');range373.className='m373range';\"],[\"/* M373: repeat the actual decision sequence without duplicating recorded canvases. */\",\"/* M376: muted lead-up strip, separate from the gold loop region. */\\n#dialog .replayM221 .m376prelude{position:absolute;left:0;bottom:3px;height:3px;border-radius:2px;background:#7db4de80;pointer-events:none;z-index:1}\\n/* M373: repeat the actual decision sequence without duplicating recorded canvases. */\"]]")
for a,z in pairs:
    assert s.count(a)==1, a
    s=s.replace(a,z,1)
b=s.encode('utf-8')
assert len(b)==9096250
assert hashlib.sha256(b).hexdigest()=='bf38b00ef7fc5493a8513f4cd7735b979837f6f3aebd017f06b8f352ae707872'
p.write_bytes(b)
