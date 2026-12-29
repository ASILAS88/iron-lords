# обучение: новый игрок проходит его по обведённому, пропускает, повторяет из меню; бывалому оно не показывается. python3 src/teach.py [ширина] [высота]
from playwright.sync_api import sync_playwright as P
import sys
W,H=(int(sys.argv[1]),int(sys.argv[2])) if len(sys.argv)>2 else (390,844);touch=W<900
with P() as p:
    b=p.chromium.launch();er=[];n=[0]
    def page():
        c=b.new_context(viewport={'width':W,'height':H},device_scale_factor=2 if touch else 1,has_touch=touch,service_workers='block');g=c.new_page();g.on('pageerror',lambda e:er.append((e.stack or str(e))[:400]));g.route('**/fonts.g*/**',lambda r:r.abort());return g
    def load(g):g.goto('http://localhost:8123/index.html');g.wait_for_function('!document.getElementById("load")||!!document.getElementById("s1")',timeout=90000)
    g=page();load(g);E=g.evaluate;hint=lambda:E('document.querySelector("#coach").hidden?"":document.querySelector("#coach p").innerText');box=lambda:E('(()=>{const b=document.querySelector("#coach>b");if(b.hidden)return null;const r=b.getBoundingClientRect();return[r.left,r.top,r.right,r.bottom]})()')
    g.wait_for_timeout(800);assert hint()=='';[g.click('#tn') for _ in range(3)]
    steps=[];was=''
    for _ in range(400):
        g.wait_for_timeout(120);t=hint()
        if not t or t==was:continue
        g.wait_for_timeout(350)
        if hint()!=t:continue
        was=t;g.wait_for_timeout(150);B=box();steps.append(t);g.screenshot(path=f'/tmp/t{n[0]:02d}.png');n[0]+=1
        pc=E('(()=>{const r=document.querySelector("#coach .pc").getBoundingClientRect();return[r.left,r.top,r.right,r.bottom]})()');assert pc[0]>=0 and pc[1]>=0 and pc[2]<=W+1 and pc[3]<=H+1,('подсказка за краем',t,pc)
        if not B:break
        assert B[0]<W and B[1]<H and B[2]>0 and B[3]>0,(t,B)
        if not(pc[3]<=B[1]+1 or pc[1]>=B[3]-1 or pc[0]>=B[2] or pc[2]<=B[0]):print('  закрывает цель:',t[:40],pc,B)
        # мимо цели нажать нельзя
        s0=E('JSON.stringify([__a.g.go,__a.S().turn])');mx,my=(3,H-3) if B[3]<H-10 or B[0]>8 else (3,3);g.mouse.click(mx,my);assert E('JSON.stringify([__a.g.go,__a.S().turn])')==s0 and hint()==t,(t,'нажалось мимо')
        # урок-пояснение: в рамке нажать нельзя, дальше ведёт кнопка
        if E('!!document.querySelector("#coach .nx")'):
            u0=E('JSON.stringify(__a.units)');g.mouse.click((B[0]+B[2])/2,(B[1]+B[3])/2);g.wait_for_timeout(100);assert E('JSON.stringify(__a.units)')==u0 and hint()==t,(t,'пояснение нажалось');g.click('#coach .nx');continue
        if 'ползунок' in t:B=E('(()=>{const r=document.querySelector("#inv [data-n=rsp]").getBoundingClientRect();return[r.left,r.top,r.right,r.bottom]})()')
        x,y=(max(B[0],0)+min(B[2],W))/2,(max(B[1],0)+min(B[3],H))/2;(g.touchscreen.tap if touch else g.mouse.click)(x,y)
    print(len(steps),'шагов',E('JSON.stringify([__a.own.b1,__a.S().turn,__a.sel().to,__a.S().les])'));[print('  ',s) for s in steps]
    assert 'Дальше решай сам' in steps[-1] and E('__a.own.b1')=='yolt' and E('__a.S().turn')==3 and E('[__a.sel().to.k,__a.sel().to.e]') in (['montan',None],[None,'ve']) and E('__a.S().gar.yolt.b.br')==1
    # второй командир с людьми и в шлеме, рагвар нанят, король на пути в Монтан
    a=E('(()=>{const u=__a.units.find(u=>u.id[0]==="c"),k=__a.units.find(u=>u.id==="ky");return[u.n,u.gear.helm,u.men.sp,k.rag.length,k.men.sp,__a.S().carts.filter(c=>c.h==="yolt").map(c=>[c.item,c.k,c.months]),__a.S().tale.s,__a.P()?.at(-1).d,k.mv,__a.g.go]})()');print(a);assert a[1]==1 and a[2]>4 and a[3]==2,a
    g.click('#coach .sk');g.wait_for_timeout(300);assert hint()=='' and E('localStorage["ironlords-school"]')=='1' and not E('"les" in __a.S()');assert 'Круг' in E('document.querySelector("#guide").innerText');g.click('#guide .x');g.wait_for_timeout(100);assert 'Монтан' in E('document.querySelector("#guide").innerText')
    # новая партия: обучения больше нет; из меню есть; пропуск; посреди обучения можно закрыть страницу
    g.click('#sea');g.click('#ng');g.click('#ng');g.click('#tz');g.wait_for_timeout(400);assert hint()==''
    g.click('#sea');g.click('#lr');g.click('#lr');g.click('#tz');g.wait_for_timeout(500);assert 'твои запасы' in hint();g.click('#coach .nx');g.wait_for_timeout(300);assert 'Это твой город' in hint();x=box();g.mouse.click((x[0]+x[2])/2,(x[1]+x[3])/2);g.wait_for_timeout(700);load(g);g.click('#s1');g.wait_for_timeout(700);assert 'Это твой город' in hint(),hint()
    g.click('#coach .sk');g.wait_for_timeout(300);assert hint()=='';g.click('#tw');assert not E('document.querySelector("#town").hidden')
    # «Назад» закрывает окно, а не игру
    g.go_back();g.wait_for_timeout(300);assert E('document.querySelector("#town").hidden');print('ошибки',er);assert not er;b.close()
