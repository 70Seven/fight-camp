from pathlib import Path
import hashlib,json,subprocess
p=Path('index.html')
assert subprocess.check_output(['git','hash-object','index.html'],text=True).strip()=='c7a49d73e7b9a197d453f34da600dd31f59caefd'
s=p.read_text(encoding='utf-8')
pairs=json.loads(Path('m424-patch.json').read_text(encoding='utf-8'))
for a,b in pairs:
 assert s.count(a)==1
 s=s.replace(a,b,1)
data=s.encode('utf-8')
assert len(data)==9139718
assert hashlib.sha256(data).hexdigest()=='d536164a5f8dfaee786fd4c3a4df4884181a33d7e2911b30272f704fb72a6d88'
p.write_bytes(data)
assert subprocess.check_output(['git','hash-object','index.html'],text=True).strip()=='52079a5fff5c3456c6175df6b09def08106a83ce'
