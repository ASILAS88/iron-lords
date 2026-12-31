# счётчик автора: что уходит из игры и что нет. Сервер на порту 8123, посылки ловит свой приёмник на 8124
from playwright.sync_api import sync_playwright as P
from http.server import BaseHTTPRequestHandler as H,ThreadingHTTPServer as TS
import json,threading,subprocess,sys
got=[]
class R(H):
    def do_POST(s):got.append(json.loads(s.rfile.read(int(s.headers['Content-Length']))));s.send_response(200);s.end_headers()
    def log_message(*a):0
threading.Thread(target=TS(('localhost',8124),R).serve_forever,daemon=True).start()
U='http://localhost:8123/index.html'
with P() as p:
    b=p.chromium.launch();er=[]
    def ctx(on=1,school=1):
        c=b.new_context(viewport={'width':390,'height':844},has_touch=True,is_mobile=True)
        if on:c.add_init_script("window.TALLY='http://localhost:8124/'")
        if school:c.add_init_script("localStorage.setItem('ironlords-school','1')")
        return c
    def page(c,h='',old=0):
        g=c.new_page();g.on('pageerror',lambda e:er.append(str(e)));g.route('**/fonts.g*/**',lambda r:r.abort());g.goto(U+h);g.wait_for_function('!document.getElementById("load")||document.getElementById("s1")',timeout=90000)
        if old:g.click('#s1')
        g.wait_for_function('!document.getElementById("load")');g.wait_for_timeout(600);return g
    mem=lambda g:json.loads(g.evaluate("localStorage.getItem('ironlords-tally')")or'null')
    # зашёл, походил, ушёл, вернулся
    c=ctx();g=page(c,'?from=tg');assert got and got[0]['visits']==1 and got[0]['from']=='tg',got;t=mem(g);assert t['games']==1 and t['turn']==1 and t['city']==1,t
    if g.query_selector('#tz') and g.is_visible('#tz'):g.click('#tz')
    for _ in range(3):
        g.evaluate('__a.month()')
        for _ in range(600):
            g.wait_for_timeout(100)
            if g.evaluate('!!document.querySelector("#ok")&&!document.querySelector("#card").hidden'):g.click('#ok')
            elif not g.evaluate('__a.busy()'):break
    g.wait_for_timeout(5500);t=mem(g);assert t['best']==4 and t['secs']>=5,t;n=len(got);g.close(run_before_unload=False);
    g=page(c,'',1);t=mem(g);assert t['visits']==2 and t['games']==1 and t['id']==got[0]['id'] and t['from']=='tg',t
    assert got[-1]['best']==4,got[-1]
    # победа и поражение: по одному разу, даже если открыть итог снова
    g.evaluate("for(const h of['montan','khon','berm','veon'])if(__a.S().T[h])__a.S().T[h].dead=1;for(const k in __a.own)if(__a.S().T[k])__a.own[k]='yolt';__a.over()");g.wait_for_timeout(300);t=mem(g);assert t['won']==1 and t['cities']==5 and got[-1]['won']==1,t
    g.evaluate("document.querySelector('#end').onclick()");assert mem(g)['won']==1
    g.evaluate("__a.begin();for(const k in __a.own)__a.own[k]='khon';__a.over()");t=mem(g);assert t['lost']==1 and t['won']==1 and t['games']==2,t;c.close()
    # уроки: пропустил на первом
    c=ctx(school=0);g=page(c);g.click('#tz');g.wait_for_selector('#coach .sk');g.click('#coach .sk');g.wait_for_timeout(400);t=mem(g);assert t['les']>=1 and 'taught' not in t,t;c.close()
    # не считаем: автора (#me и потом без него), проверки #free, страницу без адреса приёмника; без счётчика игра идёт
    n=len(got);c=ctx();g=page(c,'#me');assert mem(g) is None;g.close();g=page(c,'',1);assert mem(g) is None;c.close()
    c=ctx(on=0);g=page(c);assert mem(g) is None;c.close();assert len(got)==n
    c=ctx();g=page(c,'#free');assert 'games' not in mem(g);c.close()
    c=ctx();c.route('**/tally.js*',lambda r:r.abort());g=page(c);g.evaluate('__a.over()');assert mem(g) is None and g.evaluate('__a.S().turn')==0;c.close()
    # внутри Telegram: метка, свой телефон по startapp=me, окно развёрнуто и не закрывается от движения вниз
    T='#tgWebAppData=user%3DIvan&tgWebAppVersion=8.0&tgWebAppPlatform=android'
    c=ctx();c.add_init_script("window.TG=[];window.TelegramWebviewProxy={postEvent:(t,d)=>TG.push([t,JSON.parse(d)])}");g=page(c,T);t=mem(g);assert t['from']=='telegram' and 'Ivan' not in json.dumps(t),t
    assert g.evaluate('TG')==[['web_app_ready',{}],['web_app_expand',{}],['web_app_setup_swipe_behavior',{'allow_vertical_swipe':False}]];c.close()
    c=ctx();g=page(c,'?tgWebAppStartParam=miorg'+T);assert mem(g)['from']=='miorg';c.close()
    n=len(got);c=ctx();g=page(c,'?tgWebAppStartParam=me'+T);assert mem(g) is None and len(got)==n;c.close()
    assert not er,er
    json.dump(got,open('/tmp/tally.json','w'));print('посылок',len(got),got[-1]);subprocess.run(['node','src/tally.test.js','/tmp/tally.json','/tmp/tally.html'],check=True)
    g=b.new_page(viewport={'width':390,'height':844});g.goto('file:///tmp/tally.html');g.screenshot(path='/tmp/tally.png',full_page=True);b.close()
