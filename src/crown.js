// node src/crown.js [партий] [месяцев] [кто играет за корону]: сюжетные партии, SEED=число.
//  idle   ничего не делает        home   сидит в городах: нанимает, куёт, строит, в поле не выходит
//  ai     играет как соперник
const R = require('../rules.js'), W = R.world(require('../world.json')), N = +process.argv[2] || 20, M = +process.argv[3] || 120, how = process.argv[4] || 'ai', H = R.HOUSES, Y = 'yolt';
const sum = a => a.reduce((x, y) => x + y, 0), med = a => a.length ? [...a].sort((x, y) => x - y)[a.length >> 1] : '-', t0 = Date.now();
const at0 = [], win = [], lose = [], onCrown = { поле: 0, приступ1: 0, приступ2: 0, отбито: 0, место: 0, обоз: 0 }, onLords = { поле: 0, приступ1: 0, приступ2: 0, отбито: 0 }, by = {}, first = [], stock = {}, lord = {}, own = [], five = [], hunt = [], hold = {}; let months = 0, lost = 0, oath = 0;
const eat = e => { if (e.t === 'fight') { const o = e.r, d = o.castle ? o.was : o.e.lord, B = d === Y ? onCrown : o.u.lord === Y ? by : onLords, k = !o.castle ? 'поле' : o.stage ? 'приступ' + o.stage : 'отбито'; B[k] = (B[k] || 0) + 1; return d === Y && o.castle && o.stage === 2; } if (e.t === 'seize' && e.was === Y) onCrown.место++; if (e.t === 'rob' && e.c.h === Y) onCrown.обоз++; };
/* корона под управлением программы. home: как соперник, но дела только домашние */
function* play(S) {
  if (how === 'idle') return; if (how === 'ai') { yield* R.aiMonth(S, W, Y); return; }
  const f = S.units.filter(u => u.lord === Y); f.forEach(u => u.mv = 0); yield* R.aiMonth(S, W, Y);
}
for (let g = 0; g < N; g++) {
  let s = 5000 + g * 131 + (+process.env.SEED || 0); const rnd = () => (s = s * 16807 % 2147483647) / 2147483647, S = R.newGame(W, 1); S.rnd = rnd; S.pool.sort((a, b) => a.i - b.i); let end = 0, cap = 0, m = 0, all5 = 0;
  for (; m < M && !end; m++) {
    if (m) R.tick(S, W); R.carts(S, W); if (m === 3) R.swear(S); months++;
    /* порядок как на странице: сперва соседи, потом игрок */ for (const h of [...H.slice(1).sort(() => rnd() - .5), Y]) for (const e of h === Y ? play(S) : R.aiMonth(S, W, h)) if (eat(e)) { cap++; if (cap === 1) first.push(m); }
    const y = m / 12 | 0; for (const h of H) if (!S.T[h].dead) { const k = h === Y ? 'корона' : 'феодал', q = (stock[y] = stock[y] || {})[k] = stock[y][k] || { n: 0, go: 0, br: 0, ho: 0, ag: 0, men: 0, up: 0 }; q.n++; for (const r of ['go', 'br', 'ho', 'ag']) q[r] += S.T[h][r]; q.men += sum(R.forces(S, h).map(R.men)); q.up += sum(R.castles(S, h).map(c => sum(Object.values(S.gar[c].b)))) / Math.max(1, R.castles(S, h).length); }
    { const n = R.castles(S, Y).length; if (m % 12 === 11) (hold[m + 1 >> 0] = hold[m + 1] || []).push(n); if (n === 5 && !all5) { all5 = m; five.push(m); } }
    if (!R.castles(S, Y).length) end = -1; else if (H.every(h => h === Y || S.T[h].dead)) end = 1;
  }
  for (const h of H.slice(2)) { const q = lord[h] = lord[h] || [0, 0]; q[0] += !S.T[h].dead; q[1] += R.castles(S, h).length; }
  if (end > 0) { win.push(m); hunt.push(m - all5); } if (end < 0) lose.push(m); lost += cap > 0; own.push(R.castles(S, Y).length);
}
const yr = o => Object.entries(o).map(([k, v]) => `${k} ${(v / months * 12).toFixed(2)}`).join(', ');
console.log(`${how}: партий ${N} по ${M} мес. Победа короны ${win.length} (медиана ${med(win)}), гибель ${lose.length} (медиана ${med(lose)}), теряла город в ${lost} партиях, первый раз на ${med(first)} мес, самый ранний ${Math.min(...first)}; городов в конце ${(sum(own) / N).toFixed(1)}`);
console.log(' на корону в год:', yr(onCrown), '\n корона в год:', yr(by), '\n феодалы друг на друга в год:', yr(onLords));
for (const y in stock) if (y < 3 || y % 3 === 0) console.log(` год ${+y + 1}:`, Object.entries(stock[y]).map(([k, q]) => `${k} золото ${(q.go / q.n).toFixed(0)} бронза ${(q.br / q.n).toFixed(0)} кони ${(q.ho / q.n).toFixed(0)} агн ${(q.ag / q.n).toFixed(1)} люди ${(q.men / q.n).toFixed(0)} стройка ${(q.up / q.n).toFixed(1)}`).join(' | '));
console.log(` все пять городов впервые на ${med(five)} мес, от этого до победы ${med(hunt)} мес; городов у короны по годам:`, Object.values(hold).map(a => (sum(a) / a.length).toFixed(1)).join(' '));
console.log(' феодалы в конце (жив в партиях, городов):', H.slice(2).map(h => `${h} ${lord[h].join(' ')}`).join(', '), '|', Date.now() - t0, 'мс');
