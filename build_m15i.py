import hashlib,pathlib,sys
raw=pathlib.Path(sys.argv[1]).read_bytes();assert hashlib.sha256(raw).hexdigest()=='2519daa8c42190f410a1fb0149eedaf8f6a1458a5bee22463553ddc522b0da72';s=raw.decode()
def rep(a,b):
 global s
 assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
rep('222-M14C — LANDING FLOW','222-M15I — KICK CHAMBER')
rep("logo.textContent='222 M14C'","logo.textContent='222 M15I'")
rep("extension=gate(p,leggy?t-.179:c[3],t,until,leggy?.771:k==='jab'?.762:.808),","extension=gate(p,leggy?t-(q.low?.205:.179):c[3],t,until,leggy?.771:k==='jab'?.762:.808),")
rep('lift=gate(p,.184,t.t-.088,t.until+.075,.841),\n    turn=gate(p,.193,t.t-.027,t.until+.002,.793);','''// M15I: begin chambering before the snap; keep impact and retraction beats.
    lift=gate(p,q.low?.13:.184,t.t-.088,t.until+.075,.841),
    turn=gate(p,q.low?.155:.193,t.t-.027,t.until+.002,.793);''')
pathlib.Path(sys.argv[2]).write_bytes(s.encode())
