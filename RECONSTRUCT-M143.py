from pathlib import Path
import hashlib
base=Path('index.html').read_bytes()
assert hashlib.sha256(base).hexdigest()=='944dd17499c724b726d59746e41d53bf911c351ebe537d0b5e51fa4bec144c1a'
s=base.decode('utf-8')
old=" if(cam.mat127){tallyM127.stageFrames++;ctx.drawImage(img,cam.tx,cam.ty,w*cam.zoom,h*cam.zoom);return;}\n const z=Math.max(1.006,cam.zoom),x=C(cam.tx+cam.shake,w*(1-z)+.25,-.25),y=C(cam.ty,h*(1-z)+.25,-.25);"
new=" // M143: the mat camera can intentionally expose a few pixels of the stage\n // outside its original bounds. Reuse the director's edge-fill path instead\n // of leaving a transparent strip. A genuine wide shot must also retain the\n // same projection as the actors; never force its background above 1x.\n if(cam.mat127){tallyM127.stageFrames++;return baseStage.call(this,ctx,img,w,h,cam);}\n if(cam.zoom<=1.006)return baseStage.call(this,ctx,img,w,h,cam);\n const z=Math.max(1.006,cam.zoom),x=C(cam.tx+cam.shake,w*(1-z)+.25,-.25),y=C(cam.ty,h*(1-z)+.25,-.25);"
assert s.count(old)==1
s=s.replace(old,new).replace('222 M142','222 M143').replace('222-M142','222-M143')
out=s.encode('utf-8')
assert len(out)==8039102
assert hashlib.sha256(out).hexdigest()=='6e174f4669ece29cbaa3f57622367de47bc233a433df56e559d84200a598e688'
Path('mma-career-v222-M143.html').write_bytes(out)
print('M143 verified:',len(out),hashlib.sha256(out).hexdigest())
