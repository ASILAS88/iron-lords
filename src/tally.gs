/** @OnlyCurrentDoc */
/* Приёмник счётчика: живёт в Google Таблице автора (Расширения → Apps Script), сюда положен для памяти. Игра шлёт итог из tally.js.
   Поставить: вставить целиком, запустить setup, разрешить; «Начать развертывание» → веб-приложение, выполнять от моего имени, доступ у всех. Адрес …/exec вписать в TO в tally.js.
   Правишь этот файл: в таблице нужна новая версия того же развертывания, иначе адрес сменится.
   Листы: «Игроки» строка на браузер, «Дни» строка на день, «Ссылка» личный адрес сводки. Ключ из ссылки в репозиторий не класть: он открыт всем. */
const HEAD = ['Номер', 'Первый раз', 'Последний раз', 'Дней', 'Заходов', 'Минут', 'Партий', 'Урок', 'Обучение до конца', 'Присяга', 'Лучший месяц', 'Городов, лучшее', 'Побед', 'Поражений', 'Месяц сейчас', 'Городов сейчас', 'Телефон', 'Откуда'];
const DAYS = ['День', 'Игроков', 'Новых', 'Минут'], MAX = 20000;

function sheet_(n, head) {
  const B = SpreadsheetApp.getActive(); let s = B.getSheetByName(n);
  if (!s) { s = B.insertSheet(n); s.getRange('A:C').setNumberFormat('@'); if (n === 'Дни') s.getRange('B:C').setNumberFormat('0'); s.getRange(1, 1, 1, head.length).setValues([head]).setFontWeight('bold'); s.setFrozenRows(1); }
  return s;
}
function setup() {
  const P = PropertiesService.getScriptProperties(); if (!P.getProperty('key')) P.setProperty('key', Utilities.getUuid().replace(/-/g, ''));
  sheet_('Игроки', HEAD); sheet_('Дни', DAYS); link_();
}
/* личная ссылка на сводку появляется в таблице сама, как только у программы есть адрес */
function link_() {
  try { const s = sheet_('Ссылка', ['Твоя сводка, никому не давай']), u = ScriptApp.getService().getUrl(); if (u && !s.getRange('A2').getValue()) s.getRange('A2').setValue(u.replace(/\/dev$/, '/exec') + '?key=' + PropertiesService.getScriptProperties().getProperty('key')); } catch (e) {}
}
const rows_ = (s, n) => s.getLastRow() < 2 ? [] : s.getRange(2, 1, s.getLastRow() - 1, n).getValues();

function doPost(e) {
  const L = LockService.getScriptLock();
  try {
    const t = JSON.parse(String(e.postData.contents).slice(0, 2000)); if (!/^[a-z0-9]{12,24}$/.test(t.id)) throw 0;
    const n = (k, top) => Math.max(0, Math.min(top, Math.floor(Number(t[k]) || 0))), now = Utilities.formatDate(new Date(), 'Europe/Kiev', 'yyyy-MM-dd HH:mm'), day = now.slice(0, 10);
    L.waitLock(20000);
    const s = sheet_('Игроки', HEAD), last = s.getLastRow(), at = last < 2 ? -1 : s.getRange(2, 1, last - 1, 1).getValues().findIndex(r => r[0] === t.id);
    if (at < 0 && last > MAX) throw 0;
    const o = at < 0 ? null : s.getRange(at + 2, 1, 1, HEAD.length).getValues()[0], up = (i, v) => Math.max(o ? Number(o[i]) || 0 : 0, v), fresh = !o || String(o[2]).slice(0, 10) !== day;
    /* лучшее только растёт: старая посылка, пришедшая позже новой, ничего не портит */
    const r = [t.id, o ? o[1] : now, now, (o ? Number(o[3]) || 0 : 0) + (fresh ? 1 : 0), up(4, n('visits', 1e5)), up(5, Math.round(n('secs', 36e5) / 60)), up(6, n('games', 1e4)), up(7, n('les', 99)), up(8, n('taught', 1)), up(9, n('oath', 1)), up(10, n('best', 9999)), up(11, n('cities', 5)), up(12, n('won', 9999)), up(13, n('lost', 9999)), n('turn', 9999), n('city', 5), n('phone', 1), o ? o[17] : String(t.from || '').toLowerCase().replace(/[^a-z0-9а-яё._]/g, '').slice(0, 60)];
    s.getRange(at < 0 ? last + 1 : at + 2, 1, 1, HEAD.length).setValues([r]);
    const d = sheet_('Дни', DAYS), D = rows_(d, 4), i = D.findIndex(x => String(x[0]) === day), x = i < 0 ? [day, 0, 0, 0] : D[i];
    d.getRange(i < 0 ? D.length + 2 : i + 2, 1, 1, 4).setValues([[day, Number(x[1]) + (fresh ? 1 : 0), Number(x[2]) + (o ? 0 : 1), Number(x[3]) + Math.max(0, r[5] - (o ? Number(o[5]) || 0 : 0))]]);
    if (!o) link_();
  } catch (err) {} finally { L.releaseLock(); }
  return ContentService.createTextOutput('');
}

/* сводка: страница для телефона, открывается только с ключом */
function doGet(e) {
  const key = PropertiesService.getScriptProperties().getProperty('key'); if (!key || !e || !e.parameter || e.parameter.key !== key) return ContentService.createTextOutput('');
  return HtmlService.createHtmlOutput(page_(rows_(sheet_('Игроки', HEAD), HEAD.length), rows_(sheet_('Дни', DAYS), 4))).setTitle('Железные лорды: игроки').addMetaTag('viewport', 'width=device-width,initial-scale=1');
}
function page_(R, D) {
  const N = R.length, esc = v => String(v).replace(/[&<>"]/g, c => '&#' + c.charCodeAt(0) + ';'), cnt = f => R.filter(f).length, sum = i => R.reduce((a, r) => a + Number(r[i]), 0), pc = v => N ? Math.round(v / N * 100) : 0;
  const M = R.map(r => Number(r[5])).sort((a, b) => a - b), mid = N ? M[N >> 1] : 0, hours = m => m < 60 ? m + ' мин' : Math.floor(m / 60) + ' ч ' + m % 60 + ' мин';
  const bar = (t, v) => `<tr><td>${esc(t)}<i style="width:${pc(v)}%"></i><td>${v}<td>${pc(v)}%`, list = L => `<table>${L.map(([t, f]) => bar(t, cnt(f))).join('')}</table>`, big = L => `<div class="b">${L.map(([v, t]) => `<p><b>${v}</b>${t}</p>`).join('')}</div>`;
  const src = {}; R.forEach(r => { const k = r[17] || 'прямо или неизвестно'; src[k] = (src[k] || 0) + 1; });
  return `<style>body{margin:0 auto;max-width:560px;padding:16px;background:#17100b;color:#f1e3c3;font:17px/1.4 Georgia,serif}h1{font-size:22px;margin:0 0 12px}h2{font-size:18px;color:#f0cf83;margin:24px 0 6px}.b{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}.b p{margin:0;padding:8px;border:1px solid #6b4a28;font-size:14px;color:#cdb68c}.b b{display:block;font-size:22px;color:#f1e3c3}table{width:100%;border-collapse:collapse}td,th{padding:5px 8px 5px 0;border-bottom:1px solid #3a2817;text-align:right;font-weight:400;vertical-align:top}td:first-child,th:first-child{text-align:left}th{color:#a08a66;font-size:14px}i{display:block;height:4px;background:#b3402c;margin-top:3px}small{color:#a08a66}</style>
<h1>Железные лорды: игроки</h1>${big([[N, 'всего людей'], [cnt(r => r[3] > 1), 'вернулись в другой день'], [hours(mid), 'обычно играют'], [hours(sum(5)), 'наиграли все'], [sum(6), 'партий начато'], [sum(12) + ' / ' + sum(13), 'побед / поражений']])}
<h2>Докуда дошли</h2>${list([['Закончили обучение', r => r[8] > 0], ['Дожили до 3-го месяца', r => r[10] >= 3], ['Монтан присягнул', r => r[9] > 0], ['Дожили до полугода', r => r[10] >= 6], ['Дожили до года', r => r[10] >= 12], ['Взяли чужой город', r => r[11] >= 3], ['Дожили до двух лет', r => r[10] >= 24], ['Дожили до четырёх лет', r => r[10] >= 48], ['Победили', r => r[12] > 0], ['Потеряли корону', r => r[13] > 0]])}
<h2>На каком уроке остановились</h2><table>${Object.entries(R.filter(r => !(r[8] > 0) && r[7] > 0).reduce((a, r) => (a[r[7]] = (a[r[7]] || 0) + 1, a), {})).map(([k, v]) => bar('Урок ' + k + ' из 19', v)).join('') || '<tr><td>никто'}</table>
<h2>Сколько играли</h2>${list([['Меньше 5 минут', r => r[5] < 5], ['От 5 до 20 минут', r => r[5] >= 5 && r[5] < 20], ['От 20 минут до часа', r => r[5] >= 20 && r[5] < 60], ['Больше часа', r => r[5] >= 60]])}
<h2>По дням</h2><table><tr><th>День<th>Играли<th>Новых<th>Минут${D.slice(-14).reverse().map(d => `<tr>${d.map(v => `<td>${esc(v)}`).join('')}`).join('')}</table>
<h2>Откуда пришли</h2><table>${Object.entries(src).sort((a, b) => b[1] - a[1]).slice(0, 12).map(([k, v]) => bar(k, v)).join('')}</table>
<h2>С чего играют</h2>${list([['Телефон или планшет', r => r[16] > 0], ['Компьютер', r => !(r[16] > 0)]])}
<p><small>Один человек здесь это один браузер: с телефона и с компьютера он посчитается дважды.</small></p>`;
}
