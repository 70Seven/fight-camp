from pathlib import Path
import hashlib, json
p=Path('index.html')
raw=p.read_bytes()
assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='4ecd4d390568e20268a6a30a18920b88f1ed6ee4'
s=raw.decode('utf-8')
for a,b in json.loads(Path('m172-patch.json').read_text()):
    assert s.count(a)==1
    s=s.replace(a,b)
out=s.encode('utf-8')
assert len(out)==8785801
assert hashlib.sha256(out).hexdigest()=='697856617b8359fc316274e0ca24519d8df5837328efdd95563244b60eef0db7'
assert hashlib.sha1(b'blob '+str(len(out)).encode()+b'\0'+out).hexdigest()=='45953943da2dbea57cb9beea5b00fb67a157749b'
p.write_bytes(out)
print('Verified exact locally tested M172 bytes and Git blob')
