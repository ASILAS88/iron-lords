# город, захват, кольца шанса, партия файлом, второй запуск без сети: сервер на порту 8123
from playwright.sync_api import sync_playwright as P
import os
with P() as p:
    b=p.chromium.launch();c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,accept_downloads=True);er=[];n=[0];g=c.new_page()
    g.on('pageerror',lambda e:er.append((e.stack or str(e))[:400]));c.route('**/fonts.g*/**',lambda r:r.abort());g.goto('http://localhost:8123/index.html#free');ready='!document.getElementById("load")';g.wait_for_function(ready,timeout=90000);g.wait_for_timeout(2500);E=g.evaluate
    def shot(t=400):g.wait_for_timeout(t);g.screenshot(path=f'/tmp/h{n[0]}.png');n[0]+=1
    def wait():
        for _ in range(900):
            g.wait_for_timeout(100)
            if E('!!document.querySelector("#ok")&&!document.querySelector("#card").hidden'):g.click('#ok')
            elif E('!__a.busy()'):return
        raise SystemExit(f'завис {er}')
    hint=lambda:E('document.querySelector("#guide").hidden?"":document.querySelector("#guide").innerText.trim()')
    # без сюжета обучения и подсказок нет; на вкладках ромбики там, где есть дело
    assert hint()=='' and E('document.querySelector("#coach").hidden');shot();g.click('#tw');mark=lambda t:E(f'!!document.querySelector("[data-tab={t}] s")');assert mark('b') and mark('f');g.click('[data-b=br]');assert not mark('b')
    g.click('[data-tab=w]');g.click('[data-t=sp]');g.click('[data-tab=f]');shot();g.click('[data-m=helm]');assert not mark('f')
    # крестик города под рукой и внизу страницы, вкладка не прыгает
    g.click('[data-tab=w]');E('document.querySelector("#town").scrollTop=700');g.wait_for_timeout(200);y=E('document.querySelector("[data-tab=w]").getBoundingClientRect().top');shot(200);g.click('[data-tab=b]');assert abs(E('document.querySelector("[data-tab=b]").getBoundingClientRect().top')-y)<60 or E('document.querySelector("#town").scrollHeight<=innerHeight+260');g.click('[data-tab=w]');E('document.querySelector("#town").scrollTop=700');g.wait_for_timeout(200);r=E('(()=>{const r=document.querySelector("#town>.x").getBoundingClientRect();return[r.left+22,r.top+22]})()');assert 0<r[1]<60;g.mouse.click(*r);assert E('document.querySelector("#town").hidden')
    q=E('(()=>{const p=__a.W().P.b1,[a,b]=__a.S2(p[0],p[1]);__a.set(a,b+300,.5);return[a,b]})()');shot(1500);E('q=>__a.click(...q)',q);g.wait_for_timeout(300);E('q=>__a.click(...q)',q);wait()
    # захват закрывает окно сам и говорит, что получено
    g.click('#k1');assert E('__a.own.b1')=='yolt' and E('document.querySelector("#card").hidden') and '+2' in E('document.querySelector("#tip").innerText');shot();g.click('#end');wait()
    # кольца шанса и одна подсказка о них
    E('(()=>{const u=__a.sel(),L=__a.units.filter(e=>e.lord!=="yolt").slice(0,3);L.forEach((e,i)=>{[e.x,e.z]=__a.free(u.x+5,u.z+3*i);const k=[4,11,30][i];e.men={sp:k,ar:k,cv:k>>1};e.rag=[]});__a.hud();__a.set(...__a.S2(u.x+2,u.z+3),.5)})()');shot(1500)
    print('кольца',E('__a.risk()'));assert set(E('__a.risk()'))>={'#a9cf63','#e2573c'}
    print(hint());assert 'Круг' in hint();E('__a.meet(__a.units.find(e=>e.lord!=="yolt"))');g.click('#card .x');E('__a.hud()');assert hint()=='' and E('localStorage["ironlords-ring"]')=='1'
    # файл: сохранить, сыграть месяц, вернуть; чужой файл не ломает партию
    snap=lambda:E('JSON.stringify([__a.S().turn,__a.own,__a.S().T,__a.units.map(u=>[u.n,u.men,u.x,u.z])])');a=snap();g.click('#sea');shot()
    with g.expect_download() as d:g.click('#fo')
    d.value.save_as('/tmp/party.txt');print('файл',d.value.suggested_filename,os.path.getsize('/tmp/party.txt')//1024,'КБ');g.click('#card .x');g.click('#end');wait();assert snap()!=a
    if not E('document.querySelector("#card").hidden'):g.click('#card .x')
    g.click('#sea');g.set_input_files('#ff','/tmp/party.txt');g.wait_for_timeout(500);assert snap()==a
    for bad in('{"v":3}','не партия','{"v":3,"T":{"yolt":{}},"units":[{"n":"<img src=x onerror=alert(1)>"}]}','{"v":3,"T":{"yolt":{}},"units":[{}]}'):
        open('/tmp/bad.txt','w').write(bad);g.click('#sea');g.set_input_files('#ff','/tmp/bad.txt');g.wait_for_timeout(400);assert snap()==a,bad
    # без сети
    g.wait_for_function("navigator.serviceWorker.controller",timeout=30000);g.wait_for_timeout(1500);c.set_offline(True);g.reload();g.wait_for_selector('#s1',timeout=20000);g.click('#s1');g.wait_for_function(ready);g.wait_for_timeout(1500);g.click('#tw');shot();print('без сети запускается');print('ошибки',er);assert not er;b.close()
