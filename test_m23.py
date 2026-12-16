"""M22 regression: real Chromium / native storage + controlled overlap rendering."""
import json, hashlib, math, pathlib, tempfile, threading, functools, http.server, sys
from playwright.sync_api import sync_playwright

base=pathlib.Path(sys.argv[1]); candidate=pathlib.Path(sys.argv[2])
report_path=pathlib.Path(sys.argv[3])
probe=r"""window.__probe22=()=>view&&({
 dual:!!view.duel21, scale:view.sc,
 joints:view.fs.map(f=>[head(f,view.b,view.sc),...[true,false].flatMap(lo=>[0,1].flatMap(j=>{const z=limb(f,j,view.b,view.sc,lo);return [z.midWorld,z.tipWorld]}))]),
 strikes:view.struck.map(({q,t})=>{const z=limb(view.fs[q.i],q.leggy||q.k==='jab'?1:0,view.b,view.sc,q.leggy);return {i:q.i,p:t.p,t:t.t,until:t.until,adjust:q.adjust,err:D(q.knee?z.midWorld:z.tipWorld,target7(q,view.fs[1-q.i],view.b,view.sc))/view.sc};})
});"""
anchor="window.ringsideMotionM11={diagnostics:()=>({...tallyM11})};"
class Handler(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass

def register(page):
    page.get_by_role('button',name='NEW GAME',exact=False).click()
    page.locator('#nm').fill('M23 TEST')
    page.get_by_role('button',name='キャリア開始',exact=True).click()
    page.wait_for_function('s && s.a.length===8 && s.name==="M23 TEST"')

def spar(page):
    page.evaluate('sparring122.setup()')
    page.locator('#sp122start').click()
    page.wait_for_function('bout && bout.st>0')
    page.wait_for_timeout(100)

def quit_spar(page):
    page.locator('#sp122quit').click()
    page.wait_for_function('!bout')

def snapshot(page):
    return page.evaluate('({name:s.name,a:[...s.a],week:s.week})')

CASES=[]
# Overlap starts early or late, and one strike ends during the other's recovery.
# Both sides lead; punch/punch, punch/kick, two kicks and knee/punch.
for k0,k1,range_ in [('jab','punch',1),('punch','highkick',0),('kick','highkick',0),('knee','punch',2)]:
    for side in (0,1):
        for speed in (1,2,4):
            for lag in (.19,.57):
                CASES.append(dict(k0=k0,k1=k1,range=range_,side=side,speed=speed,lag=lag))
DRAW=r"""({k0,k1,range,side,speed,lag})=>{
 stopClock();Math.random=()=>.15;cancelAnimationFrame(scene35.raf);
 bout.speed34=speed;bout.range=range;bout.st=100;bout.est=100;bout.wait=0;
 updateBattle();cancelAnimationFrame(scene35.raf);
 scene42.transition=null;scene42.hit=null;
 const t0=100000,dt=1000/60,defs={jab:[430,.46],punch:[520,.48],kick:[630,.49],highkick:[740,.52],knee:[600,.48]};
 const ks=[k0,k1],acts=ks.map((k,i)=>({k,hit:true,t:t0+(i===side?0:lag*defs[ks[side]][0]/Math.sqrt(speed)),d:defs[k][0]/Math.sqrt(speed),contact:defs[k][1]}));
 scene35.acts=[null,null];scene35.lastTime=t0-220;
 for(let n=0;n<12;n++){frame35(t0-200+n*dt);cancelAnimationFrame(scene35.raf)}
 scene35.acts=acts;
 const out=[];
 const end=Math.max(...acts.map(a=>a.t+a.d))+180;
 for(let now=t0;now<=end;now+=dt){
    frame35(now);cancelAnimationFrame(scene35.raf);
    const z=window.__probe22();if(z)out.push({...z,now});
 }
 return {out,acts,diag:window.ringsideMotionM23?.diagnostics()??null,state:[bout.h,bout.oh,bout.st,bout.est,bout.range,bout.pos]};
}"""
def metric(result):
    frames=result['out']; acts=result['acts']
    assert len(frames)>12
    # Focus on the same ongoing technique across the dual/solo boundary,
    # not on the newly started strike or an intentional hit.
    jumps=[]; joint=[]; contact=[]; full=[]
    for i,f in enumerate(frames):
        assert all(math.isfinite(x) for pair in f['joints'] for xy in pair for x in xy)
        for a in f['strikes']:
            assert math.isfinite(a['adjust']) and math.isfinite(a['err'])
            if abs(a['p']-a['t'])<.055: contact.append(a['err'])
        if i==0: continue
        old=frames[i-1]
        full.append(max(math.dist(x,y)/f['scale'] for p,q in zip(old['joints'],f['joints']) for x,y in zip(p,q)))
        if old['dual']!=f['dual']:
            for a in f['strikes']:
                prev=next((x for x in old['strikes'] if x['i']==a['i']),None)
                if not prev or abs(a['p']-a['t'])<=.055: continue
                jumps.append(abs(a['adjust']-prev['adjust']))
                joint.append(max(math.dist(x,y)/f['scale'] for x,y in zip(old['joints'][a['i']],f['joints'][a['i']])))
    return {'boundaryAdjust':jumps,'boundaryJoint':joint,'contact':contact,'fullJoint':full,'frames':len(frames),'state':result['state'],'diag':result['diag']}

with tempfile.TemporaryDirectory() as tmp:
    folder=pathlib.Path(tmp)
    for key,path in [('old',base),('new',candidate)]:
        raw=path.read_bytes();(folder/(key+'.html')).write_bytes(raw)
        s=raw.decode();assert s.count(anchor)==1
        (folder/(key+'-probe.html')).write_text(s.replace(anchor,probe+'\n'+anchor),encoding='utf-8')
    server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Handler,directory=tmp))
    threading.Thread(target=server.serve_forever,daemon=True).start()
    origin='http://127.0.0.1:'+str(server.server_port)
    smoke=[]; compare=[]
    with sync_playwright() as p:
        browser=p.chromium.launch(args=['--no-sandbox','--disable-dev-shm-usage'])
        for w,h in [(390,844),(320,568)]:
            context=browser.new_context(viewport={'width':w,'height':h},is_mobile=True,has_touch=True,device_scale_factor=1)
            page=context.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
            page.route('**/*',lambda r:r.continue_() if r.request.url.startswith(origin) else r.abort())
            page.set_default_timeout(10000)
            page.goto(origin+'/old.html',wait_until='domcontentloaded')
            register(page); old=snapshot(page)
            assert page.evaluate('!!localStorage.getItem("fightcamp3")')
            page.goto(origin+'/new.html',wait_until='domcontentloaded')
            if not page.evaluate('typeof s!=="undefined" && s && s.name==="M23 TEST"'):
                page.get_by_role('button',name='セーブを読み込む',exact=True).click()
            page.wait_for_function('s && s.name==="M23 TEST"')
            assert snapshot(page)==old
            spar(page);before=page.evaluate('({st:bout.st,oh:bout.oh,turn:bout.turn})')
            page.get_by_role('button',name='ジャブ',exact=False).first.click()
            page.wait_for_function('(v)=>bout && (bout.st!==v.st || bout.oh!==v.oh || bout.turn!==v.turn)',arg=before)
            after=page.evaluate('({st:bout.st,oh:bout.oh,turn:bout.turn})')
            assert after!=before
            quit_spar(page);assert not errors,errors
            smoke.append({'viewport':[w,h],'nativeSaveMigration':True,'before':before,'after':after})
            context.close()
        # One compact and one larger viewport; real canvas render, fixed clocks,
        # manually injected actions solely for the comparison, not AI tests.
        for w,h in [(390,844),(320,568)]:
            results=[]
            for key in ['old','new']:
                context=browser.new_context(viewport={'width':w,'height':h},is_mobile=True,has_touch=True,device_scale_factor=1)
                page=context.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
                page.route('**/*',lambda r:r.continue_() if r.request.url.startswith(origin) else r.abort())
                page.set_default_timeout(10000)
                page.goto(origin+'/'+key+'-probe.html',wait_until='domcontentloaded');register(page)
                batch=[]
                for cfg in CASES:
                    spar(page);res=page.evaluate(DRAW,cfg);batch.append(metric(res));quit_spar(page)
                assert not errors,errors
                context.close();results.append(batch)
            for cfg,a,b in zip(CASES,*results):
                assert a['state']==b['state'],(cfg,a,b)
                assert len(a['boundaryAdjust'])==len(b['boundaryAdjust'])
                compare.append({'viewport':w,'cfg':cfg,'old':a,'new':b})
        browser.close()
    server.shutdown()
def summarize(key,field):
    vals=[v for r in compare for v in r[key][field]]
    return {'n':len(vals),'mean':sum(vals)/len(vals),'max':max(vals)} if vals else {'n':0}
summary={key:{field:summarize(key,field) for field in ('boundaryAdjust','boundaryJoint','contact','fullJoint')} for key in ('old','new')}
data={'sha256':hashlib.sha256(candidate.read_bytes()).hexdigest(),'bytes':candidate.stat().st_size,'smoke':smoke,'conditions':len(compare),'frames':sum(r[k]['frames'] for r in compare for k in ('old','new')),'summary':summary,'comparison':compare}
report_path.write_text(json.dumps(data,indent=2),encoding='utf-8')
print(json.dumps({k:v for k,v in data.items() if k!='comparison'},ensure_ascii=False),flush=True)
# M23 gate: no damage to contact or overall motion, and fewer boundary jumps.
a,b=summary['old'],summary['new']
assert b['boundaryJoint']['mean']<a['boundaryJoint']['mean'],(a,b)
assert b['boundaryJoint']['max']<=a['boundaryJoint']['max']*1.005,(a,b)
assert b['contact']['n']==a['contact']['n'] and b['contact']['max']<=a['contact']['max']+1e-6,(a,b)
assert b['contact']['mean']<=a['contact']['mean']+1e-6,(a,b)
assert b['fullJoint']['mean']<=a['fullJoint']['mean']*1.005 and b['fullJoint']['max']<=a['fullJoint']['max']*1.005,(a,b)
assert any(r['new']['diag']['frames']>0 for r in compare)
# Reject material per-condition regressions, not just aggregate values.
for r in compare:
    for field in ('boundaryJoint','fullJoint'):
        aa,bb=r['old'][field],r['new'][field]
        assert not aa or max(bb)<=max(aa)+.75,(r['viewport'],r['cfg'],field,max(aa),max(bb))
