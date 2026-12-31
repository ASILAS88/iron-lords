/* Счётчик для автора: сколько людей зашло, сколько играли, докуда дошли. Игроку не виден.
   Знает только случайный номер браузера и числа о партии: ни имени, ни адреса. Весь итог лежит в браузере и уходит целиком, поэтому потерянная посылка ничего не портит: следующая принесёт то же и больше.
   Принимает таблица автора, программа для неё в src/tally.gs. Пустой TO: ничего не уходит, итог только копится.
   Свой браузер не считать: один раз открыть игру с #me в конце адреса, в Telegram по ссылке t.me/бот?startapp=me. Ссылка с ?from=слово покажет, откуда пришли.
   Сломаться игра из-за счётчика не должна: всё в try, страница зовёт его через window.tally?.() */
function tally() {}
{
  const TO = window.TALLY || 'https://script.google.com/macros/s/AKfycbwhNG68Mv7BGrr5V57sJLg-kRViosommieUDNtXwA8oYnwvo2ysMT-ukS9n76e8gbdHSg/exec', KEY = 'ironlords-tally', STEP = 5, IDLE = 6e4;   // window.TALLY подставляет только проверка src/tally.py
  try {
    /* внутри Telegram адрес получает хвост #tgWebApp…; метка из ссылки t.me/бот?startapp=слово лежит в tgWebAppStartParam. Имя и номер из Telegram не берём */
    const ask = new URLSearchParams(location.search), tg = /tgWebApp/.test(location.hash), word = ask.get('tgWebAppStartParam') || ask.get('from') || '';
    if (location.hash === '#me' || word === 'me') localStorage.setItem('ironlords-mine', '1');
    const off = localStorage.getItem('ironlords-mine') || !window.TALLY && (navigator.webdriver || !/github\.io$/.test(location.hostname));
    if (!off) {
      const read = () => { try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) { return {}; } };
      const save = f => { try { const t = read(); f(t); localStorage.setItem(KEY, JSON.stringify(t)); } catch (e) {} };
      const top = (t, k, v) => { if (v > (t[k] || 0)) t[k] = v; };
      let sent = '', touch = Date.now();
      const send = () => { try { const t = JSON.stringify(read()); if (TO && t !== sent && t.length > 2 && navigator.sendBeacon(TO, t)) sent = t; } catch (e) {} };
      save(t => {
        t.id ||= [...crypto.getRandomValues(new Uint8Array(9))].map(v => v.toString(36).padStart(2, '0')).join('');
        t.visits = (t.visits || 0) + 1; t.phone = matchMedia('(pointer:coarse)').matches ? 1 : 0;
        if (t.from == null) t.from = word || (tg ? 'telegram' : document.referrer && new URL(document.referrer).hostname !== location.hostname ? new URL(document.referrer).hostname : '');
      });
      /* o: turn ход, city городов, les номер урока, oath присяга, taught обучение пройдено до конца, start новая партия, end 1 победа или -1 поражение */
      window.tally = o => {
        save(t => {
          t.turn = o.turn + 1; t.city = o.city; top(t, 'best', t.turn); top(t, 'cities', o.city); top(t, 'les', o.les + 1 || 0);
          if (o.oath) t.oath = 1; if (o.taught) t.taught = 1; if (o.start) t.games = (t.games || 0) + 1;
          if (o.end) t[o.end > 0 ? 'won' : 'lost'] = (t[o.end > 0 ? 'won' : 'lost'] || 0) + 1;
        });
        if (o.end || document.hidden) send();
      };
      /* время считаем, только пока страницу видно и её трогали в последнюю минуту */
      for (const k of ['pointerdown', 'pointermove', 'keydown', 'wheel']) addEventListener(k, () => touch = Date.now(), { passive: true, capture: true });
      setInterval(() => { if (!document.hidden && Date.now() - touch < IDLE) save(t => t.secs = (t.secs || 0) + STEP); }, STEP * 1000);
      addEventListener('visibilitychange', () => document.hidden && send()); addEventListener('pagehide', send); send();
      setInterval(() => { if (!document.hidden && Date.now() - touch < IDLE) send(); }, 12e4);   // Telegram может закрыть окно без предупреждения
    }
  } catch (e) {}
}
