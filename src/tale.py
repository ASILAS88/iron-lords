# сюжет: пролог, дорога в Монтан, присяга, кто с кем воюет, взятие города, победа, партия без сюжета. Сервер на порту 8123. python3 src/tale.py [ширина] [высота]
from playwright.sync_api import sync_playwright as P
import sys
W,H=(int(sys.argv[1]),int(sys.argv[2])) if len(sys.argv)>2 else (390,844)
with P() as p:
    b=p.chromium.launch();c=b.new_context(viewport={'width':W,'height':H},device_scale_factor=1.5,service_workers='block');g=c.new_page();er=[];n=[0]
    g.on('pageerror',lambda e:er.append((e.stack or str(e))[:400]));g.route('**/fonts.g*/**',lambda r:r.abort());U='http://localhost:8123/index.html';E=g.evaluate
    g.add_init_script("try{localStorage['ironlords-taught']='1';localStorage['ironlords-ring']='1'}catch(e){}")
    def load():g.goto(U);g.wait_for_timeout(300);g.wait_for_function('!document.getElementById("load")||!!document.getElementById("s1")',timeout=90000)
    def shot(t=700):g.wait_for_timeout(t);g.screenshot(path=f'/tmp/s{n[0]}.png');n[0]+=1
    T=lambda s:E(f'document.querySelector("{s}").hidden?"":document.querySelector("{s}").innerText.replace(/\\n+/g," / ")')
    def wait():
        for _ in range(900):
            g.wait_for_timeout(100)
            if E('!!document.querySelector("#ok")&&!document.querySelector("#card").hidden'):g.click('#ok')
            elif T('#tale') or E('!__a.busy()'):return
        raise SystemExit(f'завис {er}')
    load();g.wait_for_timeout(1500)
    for w in('Агнестию ни с чем','Аристократы','Корону Пентии'):assert w in T('#tale'),T('#tale');shot();g.click('#tn')
    assert T('#tale')=='';E('__a.bag(__a.sel())');assert 'Король Пентии, дом Кинон' in T('#inv');shot();g.click('#inv .x')
    assert 'Монтан' in T('#guide');g.click('#mp');shot();assert 'присяге' in T('#ai');g.click('#atl .x')
    # чужое до присяги не взять, дорога по-настоящему
    E('__a.visit("m2")');assert 'Ведена' in T('#card') and not g.query_selector('#k1')
    at=lambda k:E("k=>{const p=__a.W().P[k],[a,b]=__a.S2(p[0],p[1]);__a.click(a,b)}",k)
    at('montan');g.wait_for_timeout(300);assert 'приедет сам' in T('#card');shot();g.click('#k2');m=0
    while E('__a.S().tale.s')==1 and m<8:
        for _ in range(200):
            g.wait_for_timeout(150)
            if E('!__a.busy()'):break
        if g.query_selector('#k1') and 'Потребуй' in T('#card'):break
        g.click('#end');wait();m+=1
        if E('!!__a.P()'):g.click('#rd')
    print('месяцев до Монтана',m+1);assert m<=4;shot();f0=E('[__a.S().gar.yolt.castle,__a.units.filter(u=>u.lord==="yolt").length,__a.g.go]');go=E('__a.S().T.montan.go');g.click('#k1')
    assert 'присягнул' in T('#tale') and E('__a.own.montan')=='yolt' and E('__a.units.filter(u=>u.lord==="yolt").length')==f0[1]+1 and E('__a.g.go')==f0[2]+go;shot();g.click('#tn');assert 'отказались' in T('#tale');shot();g.click('#tn');shot(1500)
    assert not E('Object.values(__a.own).includes("montan")||__a.S().carts.some(c=>c.h==="montan")');g.click('#mp');E('__a.S().tale.war["berm+khon"]=99');g.click('#atl .x');g.click('#mp');shot();assert 'Корона' in T('#ai') and 'Хонстан, Бермиды, Веонис' in T('#ai');g.click('#atl .x')
    # месяцы идут, партия переживает перезагрузку
    for _ in range(6):g.click('#end');wait()
    s0=E('JSON.stringify(__a.S().tale)');g.wait_for_timeout(600);load();g.click('#s1');g.wait_for_timeout(800);assert E('JSON.stringify(__a.S().tale)')==s0 and T('#tale')==''
    def rest():   # месяц до конца, чужие казни пролистываем
        g.click('#end')
        for _ in range(60):
            wait()
            if T('#tale'):print('  сцена:',T('#tale')[:70]);g.click('#tn');continue
            if E('!__a.busy()'):return
    HIT="""k=>{const S=__a.S(),u=__a.sel(),d=__a.W().D[k];u.rest=-1;u.men={sp:300,ar:300,cv:200};[u.x,u.z]=[(d[0]|0)+.5,(d[1]|0)+.5];S.siege[k]={by:"yolt",turn:S.turn-1};__a.visit(k)}"""
    PUT="""([h,inn])=>{const S=__a.S(),d=__a.W().D[h];S.units=S.units.filter((u,i,L)=>u.lord!==h||u===L.find(v=>v.lord===h));const u=S.units.find(u=>u.lord===h);__a.units.splice(0,99,...S.units);[u.x,u.z]=inn?[(d[0]|0)+.5,(d[1]|0)+1.5]:__a.free(d[0]+14,d[1]+6);u.men={sp:9,ar:8,cv:3};u.rag=[];return u.i}"""
    # лишние командиры соседей в проверке не нужны: возвращаем их рагваров в запас, чтобы счёт сошёлся
    E("""()=>{const S=__a.S();for(const h of['khon','berm','veon']){const L=S.units.filter(u=>u.lord===h),k=L.find(u=>u.i<5)||L[0];for(const u of L)if(u!==k){S.pool.push({i:u.i,lvl:1,xp:0},...u.rag.map(r=>({i:r.i,lvl:1,xp:0})));S.units.splice(S.units.indexOf(u),1)}}}""")
    # Сигрен сидел в городе: город и казнь сразу
    assert E(PUT,['khon',1])==2;E(HIT,'khon');g.click('#k1');wait();t=T('#tale');print(t[:90]);assert 'Хонстан взят' in t and 'в городе не было' not in t;g.click('#tn');t=T('#tale');print(t);assert 'У Сигрена не осталось' in t and 'Король велел' in t;shot();g.click('#tn');g.wait_for_timeout(200);assert E('__a.S().T.khon.dead&&!__a.busy()')
    # Арвис был в поле: бродит без замка, ходит, потом добит
    assert E(PUT,['berm',0])==3;E(HIT,'berm');g.click('#k1');wait();t=T('#tale');print(t);assert 'Арвиса в городе не было' in t and 'добей' in t;shot();g.click('#tn');g.wait_for_timeout(200);assert not E('__a.S().T.berm.dead') and E('__a.units.some(u=>u.lord==="berm"&&u.wild)')
    E('__a.bag(__a.units.find(u=>u.i===3))');assert 'Феодал без замка' in T('#inv');g.click('#inv .x');g.click('#mp');assert 'обить войско без замка: Бермиды' in T('#ai'),T('#ai');shot();g.click('#atl .x')
    p0=E('(u=>[u.x,u.z])(__a.units.find(u=>u.i===3))');rest();rest();u=E('(u=>u&&[u.x,u.z])(__a.units.find(u=>u.i===3))');print('Арвис шёл',p0,'→',u)
    if u:E("()=>{const u=__a.sel(),e=__a.units.find(u=>u.i===3);u.rest=e.rest=-1;u.men={sp:300,ar:300,cv:200};e.men={sp:3,ar:2,cv:0};[u.x,u.z]=__a.free(e.x,e.z,1);__a.meet(e)}");g.click('#k1');wait();t=T('#tale');print(t);assert 'У Арвиса не осталось' in t;g.click('#tn');g.wait_for_timeout(200)
    assert E('__a.S().T.berm.dead')
    # последний город: взятие, казнь, победа
    assert E(PUT,['veon',1])==4;E(HIT,'veon');g.click('#k1');wait()
    for w in('Веонис взят','У Торсена не осталось','снова под одной короной'):t=T('#tale');assert w in t,t;g.click('#tn');g.wait_for_timeout(300)
    shot();assert 'Пентия твоя' in T('#card');g.click('#ag');assert 'Агнестию' in T('#tale');g.click('#tz');assert T('#tale')==''
    # поражение
    E('(()=>{const S=__a.S();S.own.yolt="khon";__a.over()})()');assert 'потерян' in T('#tale');g.click('#tn');assert 'Корона пала' in T('#card')
    # проигранную партию можно сохранить, открыть и начать заново
    g.click('#card .x');E('(()=>{const S=__a.S();S.units=S.units.filter(u=>u.lord!=="yolt");for(const k in S.own)if(S.own[k]==="yolt")S.own[k]=null;const t=JSON.parse(JSON.stringify(S));__a.begin(t)})()');g.wait_for_timeout(600);assert 'потерян' in T('#tale');g.click('#tn');g.click('#card .x');g.click('#tw');g.click('#mp');g.click('.pm[data-k=khon]');assert not g.query_selector('#a5');g.click('#atl .x');g.click('#end');g.click('#tn');g.click('#ag');assert 'Агнестию' in T('#tale')
    # партии с прежнего адреса переезжают один раз
    E('(()=>{const t=localStorage["ironlords-2"]||JSON.stringify(__a.S());localStorage.clear();localStorage["agnestida-0"]=t;localStorage["agnestida-2"]=t})()');g.evaluate('window.addEventListener("pagehide",e=>e.stopImmediatePropagation(),true)');load();assert g.query_selector('#s1') and E('!!localStorage["ironlords-2"]&&!!localStorage["agnestida-0"]')
    print('ошибки',er);assert not er;b.close()
