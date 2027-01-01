from pathlib import Path
import sys,hashlib
src=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(src).hexdigest()=='ba4c62ab86094df9b4ee2bf062147042d8268d3e7195e3bb855103ca5a20d52d'
s=src.decode()
old=' const rate=C(dt/(1000/30),.15,3),headLimit=8.5*sc*rate,handLimit=11.8*sc*rate;'
new=''' // M394: a submission finish must not gain extra head/hand travel from
 // closely spaced render callbacks. Preserve the 30Hz authored velocity.
 const rate=dt/(1000/30),headLimit=8.5*sc*rate,handLimit=11.8*sc*rate;'''
assert s.count(old)==1
s=s.replace(old,new)
for a,b in [('222 M393','222 M394'),('Ver.222-M393','Ver.222-M394')]:
 assert s.count(a)==1;s=s.replace(a,b)
out=s.encode()
assert hashlib.sha256(out).hexdigest()=='677f1c2e97e2e5a8fa80f33854b31f624aab0947e9457599517c11002df6032e'
Path(sys.argv[2]).write_bytes(out)
