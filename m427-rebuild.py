from pathlib import Path
import hashlib,json,subprocess
p=Path('index.html')
assert subprocess.check_output(['git','hash-object','index.html'],text=True).strip()=='47d3dfd1faca41a8ccbf5674d996968068d91b7e'
s=p.read_bytes().decode('utf-8')
for a,b in json.loads(Path('m427-patch.json').read_text(encoding='utf-8')):
    assert s.count(a)==1
    s=s.replace(a,b,1)
data=s.encode('utf-8')
assert len(data)==9143042
assert hashlib.sha256(data).hexdigest()=='d3a7f82492680be341e8a406f15beb63daefe8ff46821881b5c0f058a002e3a1'
p.write_bytes(data)
assert subprocess.check_output(['git','hash-object','index.html'],text=True).strip()=='51c1eaa20d1a9a071df8479c6b7f168b22e6cd12'
