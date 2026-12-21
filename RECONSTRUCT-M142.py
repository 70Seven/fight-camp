from pathlib import Path
import hashlib
base=Path('index.html').read_bytes()
assert hashlib.sha256(base).hexdigest()=='83331051a59e74ec98f71a44f483619f8fcd1b6b21cc18dcf828a51974a3a72d'
s=base.decode('utf-8')
old="   if(lo>hi+1e-6)return null;\n   const hardHi=Math.max(lo,hi),softLo=Math.max(lo,margin-min*z),softHi=Math.min(hardHi,size-margin-max*z);"
new="   if(lo>hi+1e-6){\n     // M142: if a landing extremity crosses the painted stage edge, keep\n     // the fitted subject in frame. The existing stage renderer fills only\n     // the necessary overscan, instead of cutting abruptly to the wide shot.\n     const bodyLo=-min*z,bodyHi=size-max*z;\n     if(!shot||bodyLo>bodyHi+1e-6)return null;\n     const near=C(size*(1-z),bodyLo,bodyHi),far=C(0,bodyLo,bodyHi);\n     return {lo:Math.min(near,far),hi:Math.max(near,far),soft:true};\n   }\n   const hardHi=Math.max(lo,hi),softLo=Math.max(lo,margin-min*z),softHi=Math.min(hardHi,size-margin-max*z);"
assert s.count(old)==1
s=s.replace(old,new).replace('222 M141','222 M142').replace('FIGHT CAMP — Ver.222-M141','FIGHT CAMP — Ver.222-M142')
out=s.encode('utf-8')
assert len(out)==8038753
assert hashlib.sha256(out).hexdigest()=='944dd17499c724b726d59746e41d53bf911c351ebe537d0b5e51fa4bec144c1a'
Path('mma-career-v222-M142.html').write_bytes(out)
print('M142 verified:',len(out),hashlib.sha256(out).hexdigest())
