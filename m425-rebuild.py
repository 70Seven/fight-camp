from pathlib import Path
import hashlib,json,subprocess
p=Path('index.html')
assert subprocess.check_output(['git','hash-object','index.html'],text=True).strip()=='52079a5fff5c3456c6175df6b09def08106a83ce'
s=p.read_text(encoding='utf-8')
for a,b in json.loads(Path('m425-patch.json').read_text(encoding='utf-8')):
    assert s.count(a)==1
    s=s.replace(a,b,1)
data=s.encode('utf-8')
assert len(data)==9140960
assert hashlib.sha256(data).hexdigest()=='9b68cc838c094d0c5a57afa6611dd6566d13f3536a37e614029d9d6d8b1c0d6f'
p.write_bytes(data)
assert subprocess.check_output(['git','hash-object','index.html'],text=True).strip()=='54bb2a3f624cbf87bfb5a837cedb63fa98c541e1'
