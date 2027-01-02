from pathlib import Path
import hashlib,json,subprocess
p=Path('index.html')
assert subprocess.check_output(['git','hash-object','index.html'],text=True).strip()=='54bb2a3f624cbf87bfb5a837cedb63fa98c541e1'
s=p.read_text(encoding='utf-8')
for a,b in json.loads(Path('m426-patch.json').read_text(encoding='utf-8')):
    assert s.count(a)==1
    s=s.replace(a,b,1)
data=s.encode('utf-8')
assert len(data)==9142093
assert hashlib.sha256(data).hexdigest()=='d2adccd193714f9fd296c085797f8ffe6047f7fbe8671767bdadc30166b764cc'
p.write_bytes(data)
assert subprocess.check_output(['git','hash-object','index.html'],text=True).strip()=='47d3dfd1faca41a8ccbf5674d996968068d91b7e'
