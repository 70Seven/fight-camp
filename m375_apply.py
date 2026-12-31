from pathlib import Path
import hashlib,re
p=Path('index.html'); b=p.read_bytes(); assert hashlib.sha256(b).hexdigest()=='a7785ff67d4c34471ce0af491b8cdbcc66e4e238d2a6d8676115ef3fba03a9d1'
s=b.decode(); edits=[
('222 M374','222 M375'),('Ver.222-M374','Ver.222-M375'),
("const dlg=$('dialog'),old=[...dlg.childNodes],scroll=dlg.scrollTop;","const dlg=$('dialog'),old=[...dlg.childNodes],scroll=dlg.scrollTop,opener=document.activeElement;"),
("   // M374: pause always wins, including the held final frame of a loop.","""   // M375: freeze the replay at the instant a finger touches the seek bar. Native input can fire later or not at all.
   input.addEventListener('pointerdown',()=>{if(viewer!==q||!root.isConnected)return;if(q.play){q.play=false;schedule();}});
   input.addEventListener('keydown',e=>{if(!['ArrowLeft','ArrowRight','ArrowUp','ArrowDown','Home','End','PageUp','PageDown'].includes(e.key))return;if(viewer!==q||!root.isConnected)return;if(q.play){q.play=false;schedule();}});
   // M374: pause always wins, including the held final frame of a loop."""),
("input.value=q.t;const stamp=(q.t/1000).toFixed(1)+'s';","input.value=q.t;const stamp=(q.t/1000).toFixed(1)+'s';input.setAttribute('aria-valuetext',stamp+' / '+(total/1000).toFixed(1)+'s');"),
("dlg.scrollTop=scroll;stats.returned++;};schedule();","dlg.scrollTop=scroll;stats.returned++;if(opener?.isConnected)opener.focus({preventScroll:true});};schedule();"),
("#dialog .replayM221 .m291track input{width:100%;position:relative;z-index:1;background:transparent}","#dialog .replayM221 .m291track input{width:100%;position:relative;z-index:1;background:transparent;min-height:30px;touch-action:pan-y;cursor:pointer}\n#dialog .replayM221 .m291track input:focus-visible{outline:2px solid #f4d59c;outline-offset:2px;border-radius:5px}\n#dialog .replayM221 .m221back:focus-visible{outline:2px solid #f4d59c;outline-offset:2px}")]
for a,z in edits:
 assert s.count(a)==1,(a,s.count(a));s=s.replace(a,z,1)
out=s.encode()
assert re.findall(rb'[A-Za-z0-9+/=]{1000,}',b)==re.findall(rb'[A-Za-z0-9+/=]{1000,}',out)
assert len(out)==9095100
assert hashlib.sha256(out).hexdigest()=='aae6017d12348a4c8ae1772dbcf631bd7b742916816fc1a9480757cd268765c8'
p.write_bytes(out)
