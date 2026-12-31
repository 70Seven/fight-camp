from pathlib import Path
import hashlib, sys
p=Path(sys.argv[1] if len(sys.argv)>1 else 'index.html')
raw=p.read_bytes(); assert hashlib.sha256(raw).hexdigest()=='bf38b00ef7fc5493a8513f4cd7735b979837f6f3aebd017f06b8f352ae707872','wrong base'
s=raw.decode('utf-8')
def replace(a,b):
 global s
 assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
replace("logo.textContent='222 M376'", "logo.textContent='222 M377'")
replace("document.title='FIGHT CAMP — Ver.222-M376'", "document.title='FIGHT CAMP — Ver.222-M377'")
# A planted glove is a physical anchor rather than just a low hand. Reduce the
# dead zone and rank physically valid solutions by horizontal drift as well as contact.
replace('const sliding=validAnchor&&Math.abs(raw.tipWorld[0]-liveAnchor.x)>3*sc;', '''// M377: use a sub-body-unit dead zone for a planted support glove.
 // The old three-unit early-out admitted visible sliding even at floor height.
 const sliding=validAnchor&&Math.abs(raw.tipWorld[0]-liveAnchor.x)>.85*sc;''')
replace('const planted=anchor!==null,slide=p=>planted?Math.abs(p[0]-anchor)/sc:0;\n let cost=err+4*Math.abs(prev.tilt)+.15*Math.abs(prev.drop)+.7*slide(raw.tipWorld);', '''const planted=anchor!==null,slide=p=>planted?Math.abs(p[0]-anchor)/sc:0;
 const anchorWeight=planted?1.6:0;
 let cost=err+4*Math.abs(prev.tilt)+.15*Math.abs(prev.drop)+anchorWeight*slide(raw.tipWorld);''')
replace('const loss=e+tilt*2+drop*.15+4*Math.abs(tilt-prev.tilt)+.15*Math.abs(drop-prev.drop)+.7*slide(l.tipWorld);', '''const loss=e+tilt*2+drop*.15+4*Math.abs(tilt-prev.tilt)+.15*Math.abs(drop-prev.drop)+anchorWeight*slide(l.tipWorld);''')
replace('if(planted)tallyM363.lockFrames365=(tallyM363.lockFrames365||0)+1;', '''if(planted){tallyM363.lockFrames365=(tallyM363.lockFrames365||0)+1;
   tallyM363.anchorSamples377=(tallyM363.anchorSamples377||0)+1;
   tallyM363.anchorRaw377=(tallyM363.anchorRaw377||0)+slide(raw.tipWorld);
   tallyM363.anchorShown377=(tallyM363.anchorShown377||0)+slide(actual365);
   tallyM363.anchorPeak377=Math.max(tallyM363.anchorPeak377||0,slide(actual365));
 }''')
# Prefer the last safe support solution once planted. It remains subject to
# the same clearance, hip, foot, face and elbow acceptance gates as a full solve.
replace('const visited367=new Set();\n for(const [tilt,drop] of pairs){', """const visited367=new Set();
 if(planted)pairs.unshift([prev.tilt,prev.drop]);
 for(const [tilt,drop] of pairs){""")
replace('best=clone(f.p);cost=loss;value=e;travel=d;elbow=k;bestTilt=tilt;bestDrop=drop;\n }', """best=clone(f.p);cost=loss;value=e;travel=d;elbow=k;bestTilt=tilt;bestDrop=drop;
   // M377: if the carried pose still rests on its exact anchor and passed
   // every existing safety gate, avoid dozens of alternate IK solves.
   // Do not skip the search on a moving or newly acquired contact.
   if(planted&&visited367.size===1&&e<=.10&&slide(l.tipWorld)<=.10&&Math.abs(tilt-prev.tilt)<.0001&&Math.abs(drop-prev.drop)<.0001){
     tallyM363.reused377=(tallyM363.reused377||0)+1;break;
   }
 }""")
p.write_bytes(s.encode('utf-8'))
