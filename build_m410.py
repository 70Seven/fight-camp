from pathlib import Path
import hashlib
p=Path("index.html")
b=p.read_bytes()
assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()=='d598ef6a2ff88613f627a4204c411ae6a97f6de5'
s=b.decode()
old="""   const pixels=q.pixels409??(q.pixels409=rows.reduce((n,v)=>n+v.canvas.width*v.canvas.height,0));
   const cost=f.canvas.width*f.canvas.height;
   if(rows.length<116&&pixels+cost<=15000000){rows.push(f);q.pixels409=pixels+cost;stats.dense409=(stats.dense409||0)+1;}else stats.capped409=(stats.capped409||0)+1;"""
new="""   // M410: a full budget must not freeze the ending and then jump to the final pose.
   // Retain the newest real frame, thinning crowded older intervals when necessary.
   const result=retain410(rows,f,q.anchor,q.pixels409,116,15000000);
   q.pixels409=result.pixels;stats.dense409=(stats.dense409||0)+Number(result.kept);
   stats.thinned410=(stats.thinned410||0)+result.removed;"""
anchor=' function capture(b,f){const q=J.highlight221;'
helper=""" // M410: bounded temporal coverage. Protect clip start, newest frame and first
 // visible decision frame. Prefer detail around the decision and recent motion.
 function retain410(rows,frame,anchor,pixels,maxFrames,maxPixels){
   const cost=v=>v.canvas.width*v.canvas.height;
   pixels=Number.isFinite(pixels)?pixels:rows.reduce((n,v)=>n+cost(v),0);
   if(cost(frame)>maxPixels||maxFrames<3)return {pixels,kept:false,removed:0};
   rows.push(frame);pixels+=cost(frame);let removed=0;
   while(rows.length>maxFrames||pixels>maxPixels){
     const decision=rows.findIndex(v=>v.decision357===true);let best=-1,score=Infinity;
     for(let i=1;i<rows.length-1;i++){
       if(i===decision)continue;
       const v=rows[i],a=rows[i-1],b=rows[i+1];
       const near=Math.abs(v.t-anchor)<=650?2:1;
       const recent=frame.t-v.t<=450?2:1;
       const loss=(b.t-a.t)*near*recent;
       if(loss<score){score=loss;best=i;}
     }
     if(best<0){pixels-=cost(rows.pop());return {pixels,kept:false,removed};}
     pixels-=cost(rows[best]);rows.splice(best,1);removed++;
   }
   return {pixels,kept:true,removed};
 }
"""
for a,z in [(anchor,helper+anchor),(old,new),("window.highlightM221={begin,capture,frames,time,diagnostics:","window.highlightM221={begin,capture,frames,time,retain410,diagnostics:"),("logo.textContent='222 M409'","logo.textContent='222 M410'"),("document.title='FIGHT CAMP — Ver.222-M409'","document.title='FIGHT CAMP — Ver.222-M410'")]:
 assert s.count(a)==1,a
 s=s.replace(a,z)
out=s.encode()
assert hashlib.sha256(out).hexdigest()=='8c13dca6876fe9097d23226ace75078ff0b0b7b2e1c3d2edb468a162af3268e7'
p.write_bytes(out)
