# удобства: ускорение касанием, подкова по очереди, угроза городу, ромбики дел. Сервер на порту 8123. python3 src/ease.py [ширина] [высота]
from playwright.sync_api import sync_playwright as P
import sys
W,Hh=(int(sys.argv[1]),int(sys.argv[2])) if len(sys.argv)>2 else (390,844)
with P() as p:
    b=p.chromium.launch();c=b.new_context(viewport={'width':W,'height':Hh},device_scale_factor=2 if W<900 else 1,has_touch=W<900,service_workers='block');g=c.new_page();er=[];n=[0]
    g.on('pageerror',lambda e:er.append((e.stack or str(e))[:400]));g.route('**/fonts.g*/**',lambda r:r.abort());E=g.evaluate
    g.add_init_script("localStorage['ironlords-school']='1';localStorage['ironlords-ring']='1'")
    g.goto('http://localhost:8123/index.html');g.wait_for_function('!document.getElementById("load")',timeout=90000);g.click('#tz');g.wait_for_timeout(1200)
    def shot(t=400):g.wait_for_timeout(t);g.screenshot(path=f'/tmp/e{n[0]}.png');n[0]+=1
    def wait(step=60,tap=0):
        for _ in range(900):
            g.wait_for_timeout(step)
            if tap:E('document.querySelector("#wait").dispatchEvent(new Event("pointerdown"))')
            if E('!!document.querySelector("#ok")&&!document.querySelector("#card").hidden'):g.click('#ok')
            elif E('!document.querySelector("#tale").hidden'):g.click('#tn' if g.query_selector('#tn') else '#tz')
            elif E('!__a.busy()'):return
        raise SystemExit(f'завис {er}')
    now=lambda:E('performance.now()')
    # второй командир и две дороги: подкова ведёт обоих, один за другим
    E('''()=>{const S=__a.S(),k=__a.sel(),r=k.rag.pop(),q=__a.free(k.x,k.z);S.units.push({...r,id:'c99',lord:'yolt',men:{sp:6,ar:6,cv:0},rag:[],bag:[],arr:0,x:q[0],z:q[1],mv:36,a:0,ph:-1,rest:-1});__a.hud()}''')
    far="()=>{const d=__a.W().D.%s;__a.aim((d[0]|0)+.5,(d[1]|0)+.5,'%s')}"
    E(far%('montan','montan'));E('document.querySelector("#card").hidden=true');g.click('[data-u=c99]');E(far%('v2','v2'));E('document.querySelector("#card").hidden=true');E('__a.hud()');shot()
    assert E('document.querySelectorAll("#hs .hb>.g").length')==2,'подковы на портретах у тех, кто в пути'
    assert E('__a.S().T.yolt.sel')=='c99';t=now();g.click('#rd');g.wait_for_timeout(300);shot(0);assert 'быстрее' in E('document.querySelector("#tip").innerText');wait_=lambda:g.wait_for_function('!document.querySelector("#rd").hidden||!__a.running()',timeout=20000)
    wait_();slow=now()-t;g.wait_for_timeout(300);shot();assert E('__a.S().T.yolt.sel')=='ky','подкова перешла к королю';assert not E('document.querySelector("#rd").hidden')
    t=now();g.click('#rd');g.wait_for_timeout(200)
    (g.touchscreen.tap if W<900 else g.mouse.click)(W/2,Hh*.45);wait_();fast=now()-t;print('поездка, мс: обычная',round(slow),'с касанием',round(fast));assert fast<slow*.75
    # новый месяц: выбран тот, кто ещё в пути; касание ускоряет чужой ход
    g.click('#end');g.wait_for_timeout(120);shot(0);wait(tap=1);assert E('!!__a.sel().to');assert 'ff' not in E('document.querySelector("#wait").className')
    # угроза городу: знак на карте, строка в городе, слово на карте Пентии
    E('''()=>{const S=__a.S(),e=S.units.find(u=>u.id==='sg'),d=__a.W().D.yolt;S.turn=20;S.tale.s=2;S.tale.war={};e.men={sp:60,ar:60,cv:40};e.rest=-1;[e.x,e.z]=__a.free(...__a.W().D.v1);__a.hud();__a.set(...__a.S2(d[0],d[1]),.5)}''');shot(700);print('угроза',E('JSON.stringify(Object.entries(__a.peril()).map(([c,[u,p]])=>[c,u.n,p]))'));assert E('!!__a.peril().yolt')
    E('__a.town("yolt","b")');shot();assert 'может дойти сюда' in E('document.querySelector("#town .warn").innerText');g.click('#town>.x');g.click('#mp');shot();assert 'под угрозой' in E('document.querySelector("#atl").textContent');g.click('#atl .x')
    E('''()=>{const e=__a.S().units.find(u=>u.id==='sg');e.men={sp:3,ar:3,cv:0};__a.hud()}''');assert not E('!!__a.peril().yolt')
    # ромбик на кнопке города: горит, пока есть дело, и гаснет, когда всё сделано
    E('Object.assign(__a.g,{go:0,br:0,ho:0,ag:0});__a.hud()');assert 'dot' not in E('document.querySelector("#tw").className');E('__a.S().gar.yolt.store.push("helm","helm","helm","helm","helm");__a.hud()');d0=E('document.querySelector("#tw").className');E('Object.assign(__a.g,{go:60,br:60,ho:60});__a.hud()');assert 'dot' in E('document.querySelector("#tw").className');shot()
    print('ошибки',er);assert not er;b.close()
