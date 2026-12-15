"""Check M1 to M2 edits against an independent FIGHT CAMP build. No network or HTML execution."""
import argparse
from hashlib import sha256
from pathlib import Path

M1 = "853fdc14342cab37ca3577d53963487f3c398fdd7e5479f1a681f86a58a52e04"
M2 = "1a5b404cba4e3a5ba2d27eb087229ed40f06bae060acbee7360df4e53f1a175e"

# Name, old text, replacement, original line SHA-256.
PATCH = [
    ('title', 'FIGHT CAMP V222-M1 — RINGSIDE', 'FIGHT CAMP V222-M2 — MAT CONTROL', '8bf99f349d8c5da6e5e225fc787c37077a2cc834f79ab4f8fc3db2e051c09570'),
    ('logo', "logo.textContent='222 M1'", "logo.textContent='222 M2'", 'e9d40e633669682d0ffaef1401dcd9e9f5f5c261dd2cf97e9e4ed22790637c25'),
    ('skin layers', 'function renderSkin(ctx,f,asset,b,sc){', 'function renderSkin(ctx,f,asset,b,sc,layer=0){', 'b848a0a33e9c05e9889138a8dbe605f4abcf84c968446ee1c59ca7ecfab6d553'),
    ('arm order', ' legLayer(1);legLayer(0);upper(1);torso();', ' if(layer===1){legLayer(1);upper(1);if(view.pair.kind==="back")lower(1);torso();part(\'head\',R.neck,R.head,n,face,1);ctx.restore();return}\n if(layer===2){legLayer(0);if(view.pair.kind!=="back")lower(1);upper(0);lower(0);ctx.restore();return}\n if(layer===3){lower(0);ctx.restore();return}\n legLayer(1);legLayer(0);upper(1);torso();', '71d2303a711cabcb171bbdeb7a07f87ca819874780d8ae083b871936c45eec38'),
    ('paired rendering', ' const asset=art(i,view.b.o);', ' if(view.pair?.layer){\n   const a=view.pair.w,v=1-a,atlas=art(a,view.b.o),other=art(v,view.b.o);\n   if(atlas&&other){\n     if(++view.drawn===1)return;\n     const draw=(j,l)=>renderSkin(ctx,view.fs[j],j===a?atlas:other,view.b,sc,l);\n     draw(a,1);draw(v,0);draw(a,2);draw(v,3);\n     afterActors(ctx,view);return\n   }\n }\n const asset=art(i,view.b.o);', 'c43c40298bc5c03e109650cae30e0562b478e8240d6b01d0c1d9e3b5abbf680b'),
    ('mat animation', 'const previous=director101.frame;', '// V222-M2. Keep the pair in the same local frame while the camera follows the mat.\n// The game chooses fighter, contact, guard, score and stoppage. These keys only draw them.\nconst holdsM2=new WeakMap();\nconst titlesM2={arm:\'腕十字\',back:\'バックチョーク\',choke:\'絞め技\'};\nconst tallyM2={arm:0,choke:0,back:0,stops:0,misses:0,protected:0};\nfunction pairedMat(fs,b,sc,now,tr,live,end){\n if(tr||b.range!==3)return;\n const e=b.cine39,stop=end&&e?.m===\'一本\'&&!!e.r;\n if(end&&!stop)return;\n const i=stop?(e.r===1?0:1):live.findIndex(m=>m?.k===\'submission\'&&titlesM2[m.sub88]);\n if(i<0)return;\n const m=stop?scene35.acts[i]:live[i],kind=m?.sub88;\n if(!titlesM2[kind]||m.k!==\'submission\'||(!stop&&fs[i].k!==\'submission\')||(stop&&(!m.hit||Math.abs(e.start-m.t)>m.d+60)))return;\n const j=1-i,a=fs[i],v=fs[j],d=a.dir;\n if(!stop&&(![\'idle\',\'recoil\',\'guard\'].includes(v.k)||live[j]?.k===\'submission\')){tallyM2.protected++;return}\n const ct=stop?C((now-e.start)/e.duration):0;\n const c=m.contact||.5,ph=C((now-m.t)/m.d);\n const hit=!!m.hit,back=kind===\'back\',bar=kind===\'arm\',top=a.top;\n let q=holdsM2.get(m);\n if(!q||q.scene!==scene){\n   const prev=scene.last||fs;\n   q={scene,kind,base:prev.map(captureActor),mid:(prev[0].x+prev[1].x)/2};\n   holdsM2.set(m,q);tallyM2[kind]++;if(!hit)tallyM2.misses++;\n }\n if(stop&&!q.stop){q.stop=e;tallyM2.stops++}\n if(stop&&ct>.424)return separateM2(q,a,v,b,sc,ct);\n const t=stop?ct:c===.5?ph:ph<c?.5*ph/c:.5+.5*(ph-c)/(1-c);\n const engage=step(t,0,stop?.21:.46),letGo=stop?step(t,.429,.625):step(t,hit?.653:.443,hit?.99:.836),\n   load=engage*(1-letGo),lock=gate(t,stop?.064:.135,stop?.19:.465,stop?.389:hit?.636:.411,stop?.536:hit?.877:.683),\n   escape=hit?0:gate(t,.351,.55,.57,.89),\n   resist=hit?gate(t,stop?.17:.45,stop?.27:.55,stop?.345:.594,stop?.424:.76):0;\n const sub=scene42.hit,blocked=!!(sub?.k===\'submission\'&&sub.w===i&&sub.exchange103?.guard);\n const strain=(blocked?.45:1)*resist;\n const floor=view.h*.916;\n const mid=q.mid,place=(f,x,y,angle,turn,legs)=>{\n   const o=captureActor(f),p=o.p;\n   o.x=mid+d*x*sc;o.y=floor;\n   Object.assign(p,{root:0,dx:0,dy:373-y*6.35/body46(f.i,b.o).height,angle,headTurn:turn,turnM1:0,toeM1:0});\n   legs.forEach((u,k)=>leg(p,k,u));\n   return o\n };\n // Separate the chest and head silhouettes; elbows and wrists are solved after placement.\n let A0,B0;\n const sgn=top?1:-1;\n if(back){\n   A0=place(a,sgn*(12+3*escape),17,-sgn*(.09+.07*strain),sgn*.24,\n     top?[[-77,707],[9,689]]:[[513,685],[461,699]]);\n   B0=place(v,-sgn*(7+7*escape),13,sgn*(.235+.25*escape-.095*strain),sgn*.14,\n     top?[[482,697],[607,706]]:[[-82,699],[7,708]]);\n }else if(bar){\n   A0=place(a,-7-5*escape,16,-.227-.166*strain+.38*escape,.25,[[523,550],[572,623]]);\n   B0=place(v,5+5*escape,14,-1.245+.16*escape-.104*strain,.20,[[428,709],[548,688]]);\n }else if(top){\n   A0=place(a,-5-8*escape,25,1.032-.181*escape+.036*strain,.09,[[45,704],[302,705]]);\n   B0=place(v,4+4*escape,14,-1.477+.084*escape,.15,[[392,707],[552,680]]);\n }else{\n   A0=place(a,-6-5*escape,14,-1.467+.039*strain,.185,[[524,471],[513,516]]);\n   B0=place(v,7+7*escape,27,1.012-.18*escape+.047*strain,.135,[[62,700],[325,700]]);\n }\n // Start on the last painted frame. On release restore the idle pose directly, never\n // the generic submission pose that the simulation continues to supply until expiry.\n const base=q.base;\n for(const f of fs){\n    const leader=f===a;\n    let target=leader?A0:B0;\n \n    const start=captureActor(base[f.i]);\n\n    f.x=start.x;f.y=start.y;f.p=start.p;\n    blendActor(f,target,load);\n    const arc=4*load*(1-load)*(leader?1:.65);\n    f.p.dy-=arc*(leader?36:12);\n    if(back&&f.top){\n      // Lift first, so the heads never pass through one another when sitting up.\n      f.p.dy-=arc*83;\n    }\n    if(back&&leader&&top)f.p.angle+=.046*load;\n }\n\n const n=world(v,b,sc,rot(v.p,R.neck)),an=world(a,b,sc,rot(a.p,R.neck));\n const offset=(xy,x,y)=>shift(xy,x*d*sc,y*sc);\n if(back&&top)a.p.turnM1=78*lock;\n const defend=hit?lock:lock*.62;\n\n if(bar){\n    const g=offset(an,13+14*escape,12+4*escape);\n    reach(v,1,g,b,sc,lock);\n    const l=limb(v,1,b,sc);\n    reach(a,1,offset(P(l.midWorld,l.tipWorld,.86),-1.4,-1),b,sc,lock);\n    reach(a,0,offset(P(l.midWorld,l.tipWorld,.46),-.2,1.6),b,sc,defend);\n    reach(v,0,offset(l.midWorld,2,4),b,sc,lock);\n }else{\n    const fwd=back?-sgn:top?1:-1;\n    reach(a,1,offset(n,back?3*fwd:6*fwd,back?11:4),b,sc,lock);\n    reach(a,0,offset(n,back?(top?11:6)*fwd:-3,back?10:6),b,sc,defend);\n    const glove=limb(a,0,b,sc);\n    reach(v,0,offset(P(glove.midWorld,glove.tipWorld,.78),-1,3),b,sc,lock);\n    reach(v,1,back?top?offset(glove.tipWorld,1,4):offset(glove.midWorld,-3,6):offset(an,3,8),b,sc,lock*(back||blocked?1:.76));\n }\n if(!hit){\n   reach(v,0,offset(an,3,3),b,sc,escape);\n   reach(a,0,offset(an,2,20),b,sc,escape);\n   reach(a,1,offset(an,10,11),b,sc,escape);\n }\n const tap=stop?gate(ct,.164,.215,.398,.467):0;\n // A real finish gets two taps. The seated fighter taps the visible thigh.\n let pulse=0;\n if(tap>0){\n   pulse=gate(ct,.202,.247,.252,.295)+gate(ct,.303,.346,.351,.392);\n   const root=world(v,b,sc,sh(v.p,0));\n   const land=back?offset(root,-sgn*14,22):offset(root,top||bar?12:13,24);\n   land[1]=Math.min(floor-4*sc,land[1]);\n   reach(v,0,shift(land,0,(-11+11*pulse)*sc),b,sc,tap);\n }\n view.pair={w:i,kind,load,layer:(back||bar||!top)&&load>.42,pulse,hit,stop,t};\n}\nconst originalAfterM2=afterActors;\nafterActors=function(ctx,v){\n originalAfterM2(ctx,v);\n const q=v.pair;\n if(!q?.pulse||q.pulse<.65)return;\n const p=limb(v.fs[1-q.w],0,v.b,v.sc).tipWorld;\n ctx.save();ctx.translate(...p);ctx.scale(v.sc,v.sc);ctx.globalAlpha=(q.pulse-.65)*2.1;\n ctx.strokeStyle=\'#ffe6a8\';ctx.lineWidth=1;ctx.lineCap=\'round\';\n for(const a of [-2.97,-2.47,-.69,-.18]){\n  ctx.beginPath();ctx.moveTo(7*Math.cos(a),7*Math.sin(a));ctx.lineTo(11*Math.cos(a),11*Math.sin(a));ctx.stroke()\n }\n ctx.restore()\n};\nwindow.ringsideMotionM2={diagnostics:()=>({...tallyM2}),hud(ctx,b,w,h,now,rm,end){\n const q=view?.pair;\n if(!q||view.b!==b||rm||end)return false;\n if(window.signature76?.visible(b,now))return true;\n const small=h<147,t=q.t,span=Math.min(w*.39,small?100:122),height=small?18:22,x=7,y=6;\n const tint=t<.5?\'#ffe1a1\':q.hit?\'#ffcc81\':\'#a0def5\';\n ctx.save();ctx.globalAlpha=gate(t,0,.088,.86,1);ctx.translate(x,y);\n ctx.fillStyle=\'#07121ee6\';shape(ctx,[[3,0],[span,0],[span-4,height],[0,height]]);ctx.fill();\n ctx.fillStyle=tint;ctx.fillRect(1,height-2,(span-5)*q.load,1.7);\n ctx.font=\'bold \'+(small?10:12)+\'px system-ui,"Noto Sans CJK JP",sans-serif\';ctx.textAlign=\'left\';ctx.textBaseline=\'middle\';\n ctx.fillText(titlesM2[q.kind],8,height*.46,span-13);ctx.restore();return true\n}};\n\n// Project lower joints into the mat plane. Preserve the femur and shin lengths;\n// use the same projected endpoint for rendering, camera bounds and contact shadows.\nfunction matPlaneM2(fs,b,sc){\n if(!view.pair)return;\n for(const f of fs)for(let j=0;j<2;j++){\n   const l=limb(f,j,b,sc,true),q=localBones[1][j],o=l.origin;\n   const limit=758-35-(f.y-view.h*.916)/body(f,b,sc)[1];\n   if(l.mid[1]<=limit||o[1]>=limit||l.tip[0]>=o[0])continue;\n   const dx=Math.sqrt(Math.max(0,q.l*q.l-(limit-o[1])**2));\n   const ankle=C(l.tip[1],limit-q.r+2,limit-7);\n   const x=o[0]-dx-Math.sqrt(Math.max(0,q.r*q.r-(limit-ankle)**2));\n   leg(f.p,j,[x,ankle]);\n }\n}\n// Release in place, post the hand and rise. The athlete who tapped sits up\n// independently of who started on top, without cutting back to a mount.\nfunction separateM2(q,a,v,b,sc,t){\n const d=a.dir,floor=view.h*.916,w=view.w;\n if(!q.release)q.release=(scene.last||view.fs).map(captureActor);\n const pose=(f,x,y,angle,turn,arms,legs)=>{\n    const z=captureActor(f),p=z.p;z.x=x;z.y=floor;\n    Object.assign(p,{angle,dx:0,dy:373-y*6.35/body46(z.i,b.o).height,headTurn:turn,root:0,turnM1:0,toeM1:0});\n    for(let k=0;k<2;k++){arm(p,k,arms[k]);leg(p,k,legs[k])}\n    return z\n };\n const mid=w*.50,near=mid-d*Math.min(w*.19,38*sc),far=mid+d*Math.min(w*.20,42*sc);\n const poseAt=(f,keys)=>{\n    let prev=keys[0];\n    for(const next of keys.slice(1)){\n      if(t<=next[0]){\n        const k=step(t,prev[0],next[0]);\n        f.x=prev[1].x;f.y=prev[1].y;f.p=clone(prev[1].p);\n        blendActor(f,next[1],k);return\n      }\n      prev=next\n    }\n };\n const win=q.release[a.i],def=q.release[v.i];\n const straight=captureActor(a);\n arm(straight.p,0,[69,7]);arm(straight.p,1,[413,11]);straight.p.headTurn=-.045;\n const kneel=pose(a,near,27,.31,-.12,[[168,698],[386,499]],[[48,716],[415,701]]);\n const push=pose(a,L(near,straight.x,.51),39,.27,-.17,[[234,442],[426,401]],[[48,716],[401,709]]);\n const stand=pose(a,straight.x,58,.052,-.046,[[145,342],[372,303]],[[115,701],[377,698]]);\n poseAt(a,[[.424,win],[.579,kneel],[.672,push],[.764,stand],[.919,straight],[1,straight]]);\n const bend=.09*Math.sin(step(t,.645,1)*pi);\n const seated=pose(v,far,15,-.317+bend,.37,[[47,719],[439,601]],[[471,704],[618,701]]);\n const tired=pose(v,far,14,-.034,.379,[[135,706],[432,568]],[[467,704],[618,701]]);\n poseAt(v,[[.424,def],[.677,seated],[1,tired]]);\n // The upper athlete clears the other fighter before the winner straightens up.\n const arch=gate(t,.424,.535,.549,.67);\n a.p.dy-=arch*72;\n if(q.kind==="back"&&a.top){\n   const pass=gate(t,.424,.457,.492,.568);\n   a.p.dy-=pass*79;v.p.angle-=pass*.19;v.p.dy+=pass*12;\n }\n v.p.dy+=arch*10;\n view.pair={w:a.i,kind:q.kind,stop:true,pulse:0,layer:t<.49&&(q.kind!==\'choke\'||!a.top)};\n}\n\nconst previous=director101.frame;', 'd75c7f0715f5aecff46f606679bb3ae216573e0657dd4d60d42e35654cc44963'),
    ('mat frame', '   continuity(fs,b,sc,now,tr,live,end,dt);', '   pairedMat(fs,b,sc,now,tr,live,end);\n   continuity(fs,b,sc,now,tr,live,end,dt);', '60d3f76ede01cf610dc0759cdc89c73b10a229cbbb3a39a93c2fc459db5e1edc'),
    ('HUD', 'if(rm||end||!q||b.range!==3||scene42.transition||window.signature76?.visible(b,now))return;const ph=q.phase', 'if(window.ringsideMotionM2?.hud(ctx,b,w,h,now,rm,end))return;if(rm||end||!q||b.range!==3||scene42.transition||window.signature76?.visible(b,now))return;const ph=q.phase', '8610819286b8cdb7df4a289c9bef670d86d6f55b581f3d08340c4d35b2843d4c'),
    ('contact response', "if(!view||!e||e.kind==='submission'||e.b!==view.b)return hitBase", "if(e?.kind==='submission'&&view&&e.b===view.b&&hit?.k==='submission'&&['arm','back','choke'].includes(e.a?.sub88)){\n   if(!view.b.cine39&&exchange103.latest()?.kind==='submission'&&exchange103.visible(view.b,view.now))score(ctx,e,age,w,h);\n   return true\n }\n if(!view||!e||e.kind==='submission'||e.b!==view.b)return hitBase", '14eb76e1276b2c68d000bd435f77ce7ea980a92574d1179bca3ceae2a77197ae'),
    ('escape response', " if(!e||e.kind==='submission'||e.damage>0||!act", " if(e?.kind==='submission'&&view&&!view.rm&&act?.sub88&&e.damage<=0&&act.k===e.kind&&b===view.b&&!b.cine39){\n   ctx.save();ctx.beginPath();ctx.rect(0,0,0,0);ctx.clip();try{missBase.apply(this,arguments)}finally{ctx.restore()}\n   if(exchange103.visible(b,now))score(ctx,e,now-act.t-act.d*act.contact,w,h);\n   return\n }\n if(!e||e.kind==='submission'||e.damage>0||!act", '6762b86c61e5798dce26dade8c576097de8f10ee13ed3c4e3f870e11a061446c'),
    ('score text', "label=guard?'GUARD':e.result", "label=e.kind==='submission'?(guard?'GUARD':hit?'LOCK':'ESCAPE'):guard?'GUARD':e.result", '9b4d0bb953d3cc12d75a5aacf5ccaac59ab95f9a4a7d638055d0805a96592757'),
    ('score side', 'let side=cardSides.get(key);', "let side=e.kind==='submission'?1:cardSides.get(key);", '4cb37e66bf33bf098556466cf3f0f6b3459eba8e5f8908d2e7a71576e81b81cd'),
    ('mat alignment', '   scene.last=fs.map(captureActor);', '   matPlaneM2(fs,b,sc);\n   scene.last=fs.map(captureActor);', '3189342e96ff50afb809b2f41249228530090ba56774349d122184f1fe4fd36e'),
    ('camera target', 'const x=C(settled?w*(won?.61:.39):.5*(pos[0]+pos[1]),w*.28,w*.72);', 'const x=C(settled?w*(won?.61:.39):ko?.5*(pos[0]+pos[1]):w*.5,w*.28,w*.72);', 'a4a0f46b68b9506a6f1df535df81c76fbe7da2d4da2436822cba32890b403797'),
    ('camera scale', 'Math.min(w*.27,Math.abs(pos[1]-pos[0])*.69,99)', '(ko?Math.min(w*.27,Math.abs(pos[1]-pos[0])*.69,99):Math.min(98,w*.33))', 'e61308621e73b6454448b59d4f6b2a89c376a0d82b6dd8e5e188fe6824c6ede9'),
    ('release pause', 'if(u<.179)return;', "if(u<.179||e.m==='一本'&&u<.235)return;", '64987eecc77b2adb7d36961324d44d5aced05dea06973f5343eb8c5013e3aa58'),
    ('release timing', 'const a=still?1:step(u,.179,.269)', 'const a=still?1:step(u,ko?.179:.235,ko?.269:.316)', '7236b7ce3f0cfb5608f6beb771fe967abe561eb75be7f0bbf83d35e33b338409'),
    ('changelog', '  Standalone presentation pass', '  M2 adds paired ground poses, separation, mat taps and a compact technique HUD.\n  Standalone presentation pass', '04ca3600fc86c2c82429e2fb0906d093f4db6f46a29e16a09b67f6e7fe19ff57'),
    ('finish transition', '1-gate(u,.65,.701,.711,.773)', '1-gate(u,ko?.65:.45,ko?.701:.535,.711,.773)', '7236b7ce3f0cfb5608f6beb771fe967abe561eb75be7f0bbf83d35e33b338409'),
]


def candidate(raw):
    original = sha256(raw).hexdigest() == M1
    doc = raw.decode('utf-8')
    crlf = '\r\n' in doc
    if crlf and '\n' in doc.replace('\r\n', ''):
        raise ValueError('Mixed line endings. Inspect before merging.')
    doc = doc.replace('\r\n', '\n')
    if any(k in doc for k in ('ringsideMotionM2', 'pairedMat(', 'separateM2(', 'matPlaneM2(')):
        raise ValueError('M2 markers present. Inspect existing code before merging.')
    opening = '<script id="ringside-motion-m1">'
    if doc.count(opening) != 1:
        raise ValueError('Expected one ringside-motion-m1 block. Inspect the motion system manually.')
    start = doc.index(opening)
    end = doc.index('</script>', start)
    edits, conflicts = [], []
    for name, before, after, digest in PATCH:
        if not original and name in ('title', 'logo', 'changelog'):
            continue
        left, right = (0, len(doc)) if name in ('title', 'changelog') else (
            (0, start) if name == 'HUD' else (start, end))
        count = doc.count(before, left, right)
        if count != 1:
            conflicts.append(f'{name} ({count} matches): {before[:80]}')
            continue
        pos = doc.index(before, left, right)
        line = doc[doc.rfind('\n', 0, pos)+1:doc.index('\n', pos)]
        if sha256(line.encode()).hexdigest() != digest:
            conflicts.append(f'{name} (modified line {doc.count(chr(10), 0, pos)+1})')
            continue
        edits.append((pos, before, after))
    if conflicts:
        raise ValueError('Overlapping changes. No output written.\n'+'\n'.join(conflicts))
    for pos, before, after in sorted(edits, reverse=True):
        if not doc.startswith(before, pos):
            raise ValueError('Overlapping edits')
        doc = doc[:pos] + after + doc[pos+len(before):]
    result = (doc.replace('\n','\r\n') if crlf else doc).encode()
    if original and sha256(result).hexdigest() != M2:
        raise ValueError('M2 reference check failed')
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('--output', type=Path, help='Write an unpublished candidate to a new path')
    args = parser.parse_args()
    try:
        data = candidate(args.source.read_bytes())
        print('Candidate SHA-256:', sha256(data).hexdigest())
        if args.output:
            with args.output.open('xb') as f:
                f.write(data)
            print('Review animation hooks and test before publishing:', args.output)
        else:
            print('Dry run only. No file written.')
    except (ValueError, OSError) as err:
        parser.exit(1, str(err)+'\n')
