from pathlib import Path
import hashlib
base=Path('index.html').read_bytes()
assert hashlib.sha256(base).hexdigest()=='8a270dec0f67cf48cbebe9c81d856726847220f503afcc943c16a503c9a2fec5'
s=base.decode('utf-8')
old=" const active=b.range===3&&!tr,old=scene.matShot127||{weight:0,z:cam.zoom,tx:cam.tx,ty:cam.ty};\n const weight=L(old.weight,active?1:0,1-Math.exp(-dt/(active?240:125)));"
new=" // M141: begin the same mat shot during the visible descent, not after\n // the transition token disappears. The continuous weight survives landing.\n const shot=tr?.kind56==='takedown'&&!tr.kind51&&tr.to===3;\n const u=shot?C((view.now-tr.t)/Math.max(1,tr.d)):0;\n const active=b.range===3&&(!tr||shot&&u>.40),old=scene.matShot127||{weight:0,z:cam.zoom,tx:cam.tx,ty:cam.ty};\n const intent=active?(shot?step(u,.40,.85):1):0;\n const weight=L(old.weight,intent,1-Math.exp(-dt/(active?(shot?160:240):125)));"
assert s.count(old)==1
s=s.replace(old,new).replace('222 M140','222 M141').replace('FIGHT CAMP — Ver.222-M140','FIGHT CAMP — Ver.222-M141')
out=s.encode('utf-8')
assert len(out)==8038303
assert hashlib.sha256(out).hexdigest()=='83331051a59e74ec98f71a44f483619f8fcd1b6b21cc18dcf828a51974a3a72d'
Path('mma-career-v222-M141.html').write_bytes(out)
print('M141 verified:',len(out),hashlib.sha256(out).hexdigest())
