from pathlib import Path
import hashlib
p=Path('index.html')
raw=p.read_bytes()
assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='d9fcfd751190bfd7bb509ccd56dd953f35a6c452'
s=raw.decode()
for a,b in [["firstOver:0,finalOver:0,maxPasses:0};\nwindow.finishContinuityM378","firstOver:0,finalOver:0,maxPasses:0,searchPasses:0,earlyAccepts:0};\nwindow.finishContinuityM378"],[" let lo=0,hi=k,passes=0;\n for(let i=0;i<9;i++){const u=(lo+hi)/2;apply(u);const v=ratio();passes++;if(Number.isFinite(v)&&v<=1)lo=u;else hi=u;}\n apply(lo);let final=ratio();"," // M379: try a conservative measured correction before bisecting. A pose\n // within 0.5% of the travel budget needs no further search; every accepted\n // pose is still evaluated against the actual nonlinear landmarks.\n let lo=0,hi=k,passes=0,accepted=false;\n if(Number.isFinite(first)&&first>1){\n   const u=k*.998/first;apply(u);const v=ratio();passes++;\n   if(Number.isFinite(v)&&v<=1){lo=u;if(v>=.995){accepted=true;tallyM378.earlyAccepts++;}}\n   else hi=u;\n }\n if(!accepted){\n   for(let i=passes;i<9;i++){const u=(lo+hi)/2;apply(u);const v=ratio();passes++;\n     if(Number.isFinite(v)&&v<=1){lo=u;if(v>=.995){accepted=true;tallyM378.earlyAccepts++;break;}}else hi=u;\n   }\n   if(!accepted)apply(lo);\n }\n tallyM378.searchPasses+=passes;\n let final=ratio();"],["222 M378'","222 M379'"],["Ver.222-M378'","Ver.222-M379'"]]:
    assert s.count(a)==1
    s=s.replace(a,b)
out=s.encode()
assert hashlib.sha256(out).hexdigest()=='3a81563f6bbbac4a682e052c6d495a46cac007f26dc44cddab0248d4ead9acbc'
p.write_bytes(out)
