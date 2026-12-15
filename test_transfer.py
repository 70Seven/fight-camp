import tempfile
import sys
from pathlib import Path
import fc_delta as fc
import random

def run(base,other):
    data=Path(base).read_bytes()
    src=Path(other).read_bytes()
    with tempfile.TemporaryDirectory() as tmp:
        t=Path(tmp)/'parts'
        fc.pack(src,t)
        assert fc.unpack(data,t)==src
        def refuse(action):
            try: action()
            except (ValueError,FileNotFoundError):return
            raise AssertionError('accepted corrupt input')
        refuse(lambda: fc.unpack(data+b'X',t))
        part=t/'0000.b64'
        raw=part.read_bytes()
        part.unlink()
        refuse(lambda: fc.unpack(data,t))
        part.write_bytes((b'A' if raw[0]!=65 else b'B')+raw[1:])
        refuse(lambda: fc.unpack(data,t))
        part.write_bytes(raw+b'\r\n')
        assert fc.unpack(data,t)==src
        print("OK: round trip, wrong base, missing part, corruption, CRLF")
        fake=src.replace(b'FIGHT CAMP',b'FIGHT CAMP test',2).replace(b'</html>', b'<!--'+fc.base64.b64encode(random.Random(42).randbytes(84556))+b'-->\n</html>')
        fc.pack(fake,t.parent/'different')
        assert fc.unpack(data,t.parent/'different')==fake
        print("OK: distributed edits and 84,556 bytes of unrelated new data")
if __name__=='__main__':
    run(sys.argv[1],sys.argv[2])
