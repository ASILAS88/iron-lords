/* приёмник счётчика (src/tally.gs) на поддельной таблице. node src/tally.test.js [посылки.json] [сводка.html] */
const fs = require('fs'), vm = require('vm'), A = require('assert'), T = {}, prop = {}; let clock = new Date('2026-12-31T10:00:00Z'), busy = 0;
const sheet = () => { const C = []; const rng = (r, c, h = 1, w = 1) => { if (typeof r === 'string') { if (r.includes(':')) return { setNumberFormat() {} }; c = r.charCodeAt(0) - 64; r = +r.slice(1); } const o = {
  getValues: () => Array.from({ length: h }, (_, i) => Array.from({ length: w }, (_, j) => C[r - 1 + i]?.[c - 1 + j] ?? '')), getValue: () => C[r - 1]?.[c - 1] ?? '', setFontWeight: () => o,
  setValues: v => { A.equal(v.length, h); v.forEach((x, i) => { A.equal(x.length, w); x.forEach((y, j) => { (C[r - 1 + i] ||= [])[c - 1 + j] = y; }); }); return o; }, setValue: v => { (C[r - 1] ||= [])[c - 1] = v; } }; return o; };
  return { C, getRange: rng, getLastRow: () => C.length, setFrozenRows() {} }; };
const g = { SpreadsheetApp: { getActive: () => ({ getSheetByName: n => T[n] || null, insertSheet: n => T[n] = sheet() }) }, PropertiesService: { getScriptProperties: () => ({ getProperty: k => prop[k] || null, setProperty: (k, v) => prop[k] = v }) },
  Utilities: { getUuid: () => 'aaaa-bbbb', formatDate: d => new Date(+d + 72e5).toISOString().slice(0, 16).replace('T', ' ') }, ScriptApp: { getService: () => ({ getUrl: () => 'https://script.google.com/macros/s/X/exec' }) }, LockService: { getScriptLock: () => ({ waitLock() { busy = 1; }, releaseLock() { busy = 0; } }) },
  ContentService: { createTextOutput: t => ({ text: t }) }, HtmlService: { createHtmlOutput: h => { const o = { html: h, setTitle: () => o, addMetaTag: () => o }; return o; } }, Date: class extends Date { constructor(...a) { a.length ? super(...a) : super(+clock); } } };
vm.createContext(g); vm.runInContext(fs.readFileSync(__dirname + '/tally.gs', 'utf8'), g);
const post = t => { g.doPost({ postData: { contents: typeof t === 'string' ? t : JSON.stringify(t) } }); A.equal(busy, 0); }, P = () => T['Игроки'].C.slice(1), D = () => T['Дни'].C.slice(1);
g.setup(); A.equal(T['Ссылка'].C[1][0], 'https://script.google.com/macros/s/X/exec?key=aaaabbbb');
const a = { id: 'aaaaaaaaaaaaaaaaaa', visits: 1, secs: 600, games: 1, les: 5, best: 2, cities: 1, turn: 2, city: 1, phone: 1, from: 't.me' };
post(a); post({ ...a, secs: 1200, best: 7, cities: 3, oath: 1, taught: 1, turn: 7, city: 2 }); post(a);   // запоздавшая посылка лучшее не портит
A.equal(P().length, 1); A.deepEqual([P()[0][5], P()[0][10], P()[0][11], P()[0][3]], [20, 7, 3, 1]); A.deepEqual(D(), [['2026-12-31', 1, 1, 20]]);
clock = new Date('2027-01-01T10:00:00Z'); post({ ...a, visits: 2, secs: 1500, best: 14, won: 1 }); post({ id: 'b'.repeat(18), visits: 1, from: '=HYPERLINK("x")<b>', secs: 1e99 });
A.equal(P()[0][3], 2); A.deepEqual(D()[1].slice(0, 3), ['2027-01-01', 2, 1]); A.equal(P()[1][17], 'hyperlinkxb');
for (const bad of ['', '{', '[]', 'null', { id: '<script>' }, { id: 5 }]) post(bad); A.equal(P().length, 2);
A.equal(g.doGet({ parameter: {} }).text, ''); A.equal(g.doGet({ parameter: { key: 'нет' } }).text, '');
if (process.argv[2]) for (const t of JSON.parse(fs.readFileSync(process.argv[2]))) post(t);
const h = g.doGet({ parameter: { key: 'aaaabbbb' } }).html; A(h.includes('всего людей') && !/undefined|NaN/.test(h)); if (process.argv[3]) fs.writeFileSync(process.argv[3], '<!DOCTYPE html><meta charset="utf-8"><meta name="viewport" content="width=device-width">' + h);
for (const n of ['Игроки', 'Дни']) T[n].C.length = 1; A(!/undefined|NaN/.test(g.doGet({ parameter: { key: 'aaaabbbb' } }).html));
console.log('приёмник счётчика в порядке');
