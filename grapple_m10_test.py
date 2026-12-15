import sys,json,pathlib,os
from playwright.sync_api import sync_playwright
raw=pathlib.Path(sys.argv[1]).read_text(); out=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_EXECUTABLE'),args=['--no-sandbox','--disable-dev-shm-usage'])
 for w,h in [(390,844),(320,568)]:
  page=b.new_page(viewport={'width':w,'height':h},is_mobile=True,has_touch=True,device_scale_factor=1)
  errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  page.route('**/*',lambda r:r.abort());page.set_default_timeout(8000)
  page.set_content('<script>Object.defineProperty(window,"localStorage",{configurable:true,value:{getItem(k){return this[k]??null},setItem(k,v){this[k]=String(v)},removeItem(k){delete this[k]}}});Math.random=()=>.15;</script>'+raw,wait_until='domcontentloaded')
  page.get_by_role('button',name='NEW GAME',exact=False).click();page.locator('#nm').fill('TEST M10');page.get_by_role('button',name='キャリア開始',exact=True).click();assert page.evaluate('s.a.length')==8
  for side in [0,1]:
   for speed in [1,2,4]:
    page.evaluate('sparring122.setup()');page.locator('#sp122start').click();page.wait_for_function('bout && bout.st>0');page.wait_for_timeout(120)
    res=page.evaluate('''({side,speed})=>{
     stopClock();bout.speed34=speed;Math.random=()=>.01;const orig=director101.frame,frames=[];
     director101.frame=function(b,fs,w,h,sc,dt,impact,force,rm,end,age,target){const c=orig.apply(this,arguments);const pts=fs.flatMap(f=>[contact85.head(f,b,sc), ...[true,false].flatMap(lo=>[0,1].flatMap(j=>{const z=contact85.limb(f,lo,j,b,sc);return [z.midWorld,z.tipWorld]}))]);frames.push({t:scene35.lastTime,sc,pts,state:[b.h,b.oh,b.st,b.est,b.range,b.pos]});return c};
     try{
      bout.range=2;bout.wait=0;bout.st=100;bout.est=100;bout.intent='takedown';updateBattle();
      cancelAnimationFrame(scene35.raf);let t=performance.now()-12*16.667;for(let i=0;i<12;i++){frame35(t+i*16.667);cancelAnimationFrame(scene35.raf)}
      if(side===0)attack(5);else enemy16(bout);
      const tr=scene42.transition;if(!tr||tr.kind56!=='takedown')return {failed:true,range:bout.range,pos:bout.pos};
      const first=tr.t,duration=tr.d;frames.length=0;
      for(let u=0;u<=duration+260;u+=16.667){frame35(first+u);cancelAnimationFrame(scene35.raf)}
      const stats={n:frames.length,max:0,sum:0,midMax:0,midSum:0,landMax:0,finite:true};
      for(let i=1;i<frames.length;i++){const a=frames[i-1],b=frames[i];let max=0;for(let j=0;j<b.pts.length;j++){const x=b.pts[j],y=a.pts[j];const d=Math.hypot(x[0]-y[0],x[1]-y[1])/b.sc;if(!Number.isFinite(d))stats.finite=false;max=Math.max(max,d)}stats.max=Math.max(stats.max,max);stats.sum+=max;if(b.t-first<duration){stats.midMax=Math.max(stats.midMax,max);stats.midSum+=max}else stats.landMax=Math.max(stats.landMax,max)}
      return {...stats,final:frames.at(-1).state,diag:window.ringsideMotionM10?.diagnostics(),duration};
     }finally{director101.frame=orig;cancelAnimationFrame(scene35.raf)}
    }''',{'side':side,'speed':speed})
    assert not res.get('failed') and res['finite'] and res['n']>30,res
    assert res['final'][4:]==[3,1 if side==0 else -1],res
    print(w,side,speed,res,flush=True);out.append({'w':w,'side':side,'speed':speed,**res});page.locator('#sp122quit').click();page.wait_for_function('!bout')
  assert not errors,errors;page.close()
 b.close()
pathlib.Path(sys.argv[2]).write_text(json.dumps(out,indent=2))
