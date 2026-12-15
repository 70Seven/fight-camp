"""Browser smoke check; no production save data or network requests."""
import argparse, hashlib, json, os
from pathlib import Path
from playwright.sync_api import sync_playwright

parser=argparse.ArgumentParser()
parser.add_argument('html',type=Path)
parser.add_argument('--baseline',action='store_true')
parser.add_argument('--out',type=Path,default=Path('browser-report'))
a=parser.parse_args()
raw=a.html.read_bytes()
expected='ad406c4b629f4c11a0d2fe068d54d34fc285d49770a3b30a05d27d33afc58786'
sha=hashlib.sha256(raw).hexdigest()
if not a.baseline: assert sha==expected,(sha,expected)
a.out.mkdir(parents=True,exist_ok=True)
# Origin-less Chromium works in the restricted local environment. Preserve saved data
# across the reload exercise by explicitly recreating the origin's storage snapshot.
SHIM='''<script>Object.defineProperty(window,"localStorage",{configurable:true,value:{getItem(k){return this[k]??null},setItem(k,v){this[k]=String(v)},removeItem(k){delete this[k]},clear(){for(const k of Object.keys(this))if(typeof this[k]!=="function")delete this[k]}}})</script>'''
reports=[]
with sync_playwright() as p:
    exe=os.environ.get('CHROMIUM_EXECUTABLE')
    browser=p.chromium.launch(executable_path=exe,args=['--no-sandbox'])
    for width,height in [(390,844),(320,568)]:
        page=browser.new_page(viewport={'width':width,'height':height},is_mobile=True,has_touch=True,device_scale_factor=1)
        errors=[]
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.route('**/*',lambda route:route.abort())
        page.set_default_timeout(6000)
        def load(snapshot=None):
            state='' if not snapshot else '<script>Object.assign(localStorage,'+json.dumps(snapshot,ensure_ascii=True).replace('<','\\u003c')+')</script>'
            page.set_content(SHIM+state+raw.decode('utf-8'),wait_until='domcontentloaded')
        load()
        page.get_by_role('button',name='NEW GAME',exact=False).click()
        page.locator('#nm').fill('SMOKE TEST')
        page.get_by_role('button',name='キャリア開始',exact=True).click()
        assert page.evaluate('s.a.length')==8
        assert page.evaluate('s.name')=='SMOKE TEST'
        assert a.baseline or page.evaluate('typeof window.ringsideMotionM8?.diagnostics==="function"')
        page.screenshot(path=str(a.out/f'camp-{width}.png'))
        snap=page.evaluate('Object.fromEntries(Object.entries(localStorage).filter(([k,v])=>typeof v==="string"))')
        assert 'fightcamp3' in snap
        page.close()
        page=browser.new_page(viewport={'width':width,'height':height},is_mobile=True,has_touch=True,device_scale_factor=1)
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.route('**/*',lambda route:route.abort());page.set_default_timeout(6000)
        load(snap)
        if not page.evaluate('typeof s!=="undefined" && s && s.name==="SMOKE TEST"'):
            page.get_by_role('button',name='セーブを読み込む',exact=True).click()
        page.wait_for_function('typeof s!=="undefined" && s && s.name==="SMOKE TEST"')
        assert page.evaluate('s.a.length')==8
        page.evaluate('window.sparring122.setup()')
        page.locator('#sp122start').click()
        page.wait_for_function('typeof bout!=="undefined" && bout && bout.st>0')
        before=page.evaluate('({h:bout.h,oh:bout.oh,st:bout.st,turn:bout.turn})')
        page.get_by_role('button',name='ジャブ',exact=False).first.click()
        page.wait_for_function('(old)=>bout && (bout.st!==old.st || bout.oh!==old.oh || bout.turn!==old.turn)',arg=before)
        page.wait_for_timeout(350)
        after=page.evaluate('({h:bout.h,oh:bout.oh,st:bout.st,turn:bout.turn})')
        page.screenshot(path=str(a.out/f'fight-{width}.png'))
        diag=page.evaluate('window.ringsideMotionM8?.diagnostics()??null')
        if not a.baseline: assert diag and diag['frames']>0,diag
        page.locator('#sp122quit').click()
        assert not errors,errors
        reports.append({'viewport':[width,height],'register':True,'save_load':True,'spar_before':before,'spar_after':after,'M8':diag,'page_errors':errors})
        page.close()
    browser.close()
(a.out/'report.json').write_text(json.dumps({'sha256':sha,'baseline':a.baseline,'cases':reports},indent=2),encoding='utf-8')
print(json.dumps(reports,ensure_ascii=False))
