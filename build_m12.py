import pathlib,sys,hashlib
raw=pathlib.Path(sys.argv[1]).read_bytes(); assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='25090c44833fb8860a240c882ae19e3aaa32b1d4'
s=raw.decode()
def replace(a,b):
 global s
 assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
replace('222-M11 — GRIP FLOW','222-M12 — LEVEL CHANGE')
replace("logo.textContent='222 M11'","logo.textContent='222 M12'")
replace('a.p.angle+=.159*lock-.032*recover;', '''// M12: keep the head on the outside of the receiving torso during the
 // entry. Rotate around the hip rather than sliding both bodies apart;
 // both grip targets are solved after this change, as before.
 const tuck=gate(u,.25,.405,.565,.755);
 a.p.angle+=.159*lock-.032*recover-.23*tuck;''')
pathlib.Path(sys.argv[2]).write_bytes(s.encode())
