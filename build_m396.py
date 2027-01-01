from pathlib import Path
import hashlib,re,sys
src=Path(sys.argv[1]); dst=Path(sys.argv[2]); raw=src.read_bytes(); assert hashlib.sha256(raw).hexdigest()=='cb55e89259d8a28fc1d5cd8937c86271682ed040afd8204346500cd485152add'
s=raw.decode('utf-8')
old='function finishFall(fs,b,sc,now){'
new='''// M396: the base spline predates the textured rig's chest/foot channels.
// Interpolate those channels too, so the final hit pose does not lose its
// shoulder turn or planted heel at the first collapse frame.
const fallChannels396=['turnM1','toeM1','plantM1','farM1','heel7'];
const tallyM396={frames:0,nonzero:0};
window.fallContinuityM396={diagnostics:()=>({...tallyM396})};
function fallPath396(keys,t){
 const p=clone(scrambleSpline116.path(keys,t));
 const x=keys.map(k=>k[0]);let i=0;while(i<x.length-2&&t>x[i+1])i++;
 for(const k of fallChannels396){
   const y=keys.map(q=>Number.isFinite(q[1][k])?q[1][k]:0);
   p[k]=t<=x[0]?y[0]:t>=x.at(-1)?y.at(-1):scrambleSpline116.sample(x,y,t,i);
 }
 tallyM396.frames++;if(fallChannels396.some(k=>Math.abs(p[k])>1e-6))tallyM396.nonzero++;
 return p;
}
function finishFall(fs,b,sc,now){'''
assert s.count(old)==1;s=s.replace(old,new)
old='const p=scrambleSpline116.path(scene.fall.keys,t),bounce=gate(t,.828,.86,.875,.956);';new='const p=fallPath396(scene.fall.keys,t),bounce=gate(t,.828,.86,.875,.956);';assert s.count(old)==1;s=s.replace(old,new)
for a,b in [('222-M395','222-M396'),('222 M395','222 M396')]:
 assert s.count(a)==1;s=s.replace(a,b)
dst.write_bytes(s.encode()); print(len(dst.read_bytes()),hashlib.sha256(dst.read_bytes()).hexdigest())
assert re.findall(rb'[A-Za-z0-9+/=]{1000,}',raw)==re.findall(rb'[A-Za-z0-9+/=]{1000,}',dst.read_bytes())
assert hashlib.sha256(dst.read_bytes()).hexdigest()=='7de3e2625e36a9b50676c3d6c81acf5f1a6cd2626cff602a786e5e173cdced61'
