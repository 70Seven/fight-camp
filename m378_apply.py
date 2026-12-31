from pathlib import Path
import hashlib
p=Path("index.html")
assert hashlib.sha256(p.read_bytes()).hexdigest()=="dc0a1db54f4556b70a467aac6a59ab23e0c95fa3aa911c4410c1364ab8457bf3"
s=p.read_text()
a=s.index("function softenFinishM4(fs,b,sc,dt){")
z=s.index("\n// M58: jointly evaluate",a)
assert s[z-2:z]=="\n}"
s=s[:a]+"// M378: solve the shared finish-pose handoff against the actual rendered\n// landmarks. Joint IK is nonlinear: a fraction derived from endpoint distance\n// alone can overshoot after interpolation. Preserve the authored pair, and\n// leave the later planted-foot, tap and rise contact solvers authoritative.\nconst tallyM378={frames:0,limited:0,refined:0,rawPeak:0,firstPeak:0,finalPeak:0,firstOver:0,finalOver:0,maxPasses:0};\nwindow.finishContinuityM378={diagnostics:()=>({...tallyM378})};\nfunction softenFinishM4(fs,b,sc,dt){\n if(!view.pair?.stop||!scene.last||!(dt>0&&dt<=100)||!(sc>0))return;\n const rate=C(dt/(1000/30),.15,3),headLimit=8.5*sc*rate,handLimit=11.8*sc*rate;\n const points=f=>[head(f,b,sc),limb(f,0,b,sc).tipWorld,limb(f,1,b,sc).tipWorld];\n const prior=scene.last.map(points),limits=[headLimit,handLimit,handLimit];\n const ratio=()=>Math.max(...fs.flatMap(f=>points(f).map((p,j)=>D(p,prior[f.i][j])/limits[j])));\n const raw=ratio();if(!Number.isFinite(raw))return;\n tallyM378.frames++;tallyM378.rawPeak=Math.max(tallyM378.rawPeak,raw);\n if(raw<=1)return;\n const dest=fs.map(captureActor);\n const apply=u=>{for(const f of fs){const d=dest[f.i];f.x=d.x;f.y=d.y;f.p=clone(d.p);blendActor(f,scene.last[f.i],1-u);}};\n const k=1/raw;apply(k);\n const first=ratio();tallyM378.firstPeak=Math.max(tallyM378.firstPeak,first);tallyM378.limited++;tallyM4.softened++;\n // Preserve the fast path where the previous linear estimate is already safe.\n if(Number.isFinite(first)&&first<=1.0001){tallyM378.finalPeak=Math.max(tallyM378.finalPeak,first);return;}\n tallyM378.firstOver++;tallyM378.refined++;\n let lo=0,hi=k,passes=0;\n for(let i=0;i<9;i++){const u=(lo+hi)/2;apply(u);const v=ratio();passes++;if(Number.isFinite(v)&&v<=1)lo=u;else hi=u;}\n apply(lo);let final=ratio();\n if(!Number.isFinite(final)||final>1.0001){apply(0);final=ratio();}\n tallyM378.finalPeak=Math.max(tallyM378.finalPeak,final);if(final>1.0001||!Number.isFinite(final))tallyM378.finalOver++;\n tallyM378.maxPasses=Math.max(tallyM378.maxPasses,passes);\n}"+s[z:]
assert s.count("logo.textContent='222 M377'")==1
s=s.replace("logo.textContent='222 M377'","logo.textContent='222 M378'")
assert s.count("document.title='FIGHT CAMP — Ver.222-M377'")==1
s=s.replace("document.title='FIGHT CAMP — Ver.222-M377'","document.title='FIGHT CAMP — Ver.222-M378'")
p.write_text(s)
assert hashlib.sha256(p.read_bytes()).hexdigest()=="c6c69bf94126abfce994ee064ba587c3e9b53c8cc4932e2df87db308db19aac2"
