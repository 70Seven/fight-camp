from pathlib import Path
import hashlib,json,subprocess
p=Path('index.html')
assert subprocess.check_output(['git','hash-object','index.html'],text=True).strip()=='183e05d63008ee1d66d3f27481f57ca2766840da'
s=p.read_text(encoding='utf-8')
pairs=json.loads(Path('m423-patch.json').read_text(encoding='utf-8'))
for a,b in pairs:
 assert s.count(a)==1
 s=s.replace(a,b,1)
data=s.encode('utf-8')
assert len(data)==9137699
assert hashlib.sha256(data).hexdigest()=='0a8e326268614dab5320fd277cada3a57c9ab17f5c2653eae4d2444c35cecfc1'
p.write_bytes(data)
assert subprocess.check_output(['git','hash-object','index.html'],text=True).strip()=='c7a49d73e7b9a197d453f34da600dd31f59caefd'
