// "Sol" deck: white cards, watercolour gold and ink, eclipse back.
// Run:  node build-sol.js      -> output/sol/
// Sizes follow the MakePlayingCards poker template (cut 2.48 x 3.46 in, bleed 2.72 x 3.7 in).
const fs = require('fs'), path = require('path');
const { art, FIGURES, CARDS } = require('./build.js');

// ---------- CHANGE COLOURS HERE ----------
const C = { paper: '#FFFFFF', face: '#FFF8EA', sky: '#FFFDF7', rays: '#E2BF7C', line: '#16120F',
            paleGold: '#F0D9A6', paleGrey: '#D9D0C2' };
// The gold, ink and robe paint are the pictures in source/sol/*.jpg

const CUT = [2.48, 3.46], PAGE = [2.72, 3.7], DPI = 600;      // inches
const U = 225 / CUT[0], W = PAGE[0] * U, H = PAGE[1] * U;      // drawing units: a cut card is 225 wide
const SHRINK = 0.95, PLACE = `transform="scale(${SHRINK}) translate(-112.5 -157)"`;
const ART = JSON.parse(fs.readFileSync(path.join(__dirname, 'source/sol-art.json'), 'utf8'));
const TEX = {}; for (const n of ['gold', 'suitgold', 'ink', 'robe', 'bronze', 'night']) TEX[n] = fs.readFileSync(path.join(__dirname, `source/sol/${n}.jpg`)).toString('base64');

function svg(inner, defs = '') {
  const used = Object.keys(TEX).filter(n => (inner + defs).includes(`url(#${n})`));
  const pat = used.map(n => `<pattern id="${n}" patternUnits="userSpaceOnUse" x="${-W / 2}" y="${-H / 2}" width="${W}" height="${H}"><image href="data:image/jpeg;base64,${TEX[n]}" width="${W}" height="${H}" preserveAspectRatio="none"/></pattern>`).join('');
  return `<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="${PAGE[0]}in" height="${PAGE[1]}in" viewBox="${-W / 2} ${-H / 2} ${W} ${H}">` +
    `<defs>${pat}${defs}</defs><rect x="${-W}" y="${-H}" width="${2 * W}" height="${2 * H}" fill="${C.paper}"/>${inner}</svg>`;
}
// paint a texture or flat colour only where the shapes are
let id = 0;
const paint = (shapes, fill) => { const m = 'm' + id++; return { d: `<mask id="${m}" maskUnits="userSpaceOnUse" x="${-W / 2}" y="${-H / 2}" width="${W}" height="${H}">${shapes}</mask>`, s: `<rect x="${-W / 2}" y="${-H / 2}" width="${W}" height="${H}" fill="${fill}" mask="url(#${m})"/>` }; };
const recolour = (x, map) => x.replace(/#[0-9a-f]{6}\b/gi, c => map[c.toLowerCase()] || c);

const rays = (() => { // soft light behind the heads of the royals
  let d = '';
  for (const cy of [78, 236]) for (let i = 0; i < 90; i++) { const a = 2 * Math.PI * (i + .5) / 90, r = [150, 96, 122, 84][i % 4], w = .42, c = Math.cos(a), s = Math.sin(a); d += `M${(112.5 + c * 20 - s * w).toFixed(2)} ${(cy + s * 20 + c * w).toFixed(2)}L${(112.5 + c * r).toFixed(2)} ${(cy + s * r).toFixed(2)}L${(112.5 + c * 20 + s * w).toFixed(2)} ${(cy + s * 20 - c * w).toFixed(2)}Z`; }
  return d;
})();

function card(src) {
  const { rootFill, s } = art(src);
  const black = /^\w+[sc]$|^joker-black$/.test(src), suit = `url(#${black ? 'ink' : 'suitgold'})`;
  const defs = (s.match(/<defs>([\s\S]*?)<\/defs>/) || ['', ''])[1], body = s.replace(/<defs>[\s\S]*?<\/defs>/, '');
  const uses = body.match(/<use [^>]*\/>/g) || [];
  if (src.startsWith('joker')) {
    const word = s.match(/<g id="word"[\s\S]*?<\/g>/)[0].replace(/fill="[^"]*"/, 'fill="#fff"') + '<use xlink:href="#word" transform="rotate(180 112.5 157)"/>';
    const p = paint(`<g ${PLACE}>${word}</g>`, suit);
    return svg(ART[src].art + p.s, ART[src].defs + p.d);
  }
  if (ART[src]) { // aces
    const p = paint(`<g ${PLACE} fill="#fff">${uses.filter(u => /#numeral|matrix\(-?0\.4/.test(u)).join('')}</g>`, suit);
    return svg(p.s + `<g transform="scale(1.12)">${ART[src].art}</g>`, defs + p.d);
  }
  const f = FIGURES[src];
  if (!f) { const p = paint(`<g ${PLACE} fill="#fff">${body}</g>`, suit); return svg(p.s, defs + p.d); }
  // jacks, queens, kings
  const box = `x="${112.5 - f.hw + 1}" y="${157 - f.hh + 1}" width="${2 * f.hw - 2}" height="${2 * f.hh - 2}"`;
  const fig = body.replace(/<use [^>]*\/>/g, '').replace(/<!--[\s\S]*?-->/g, '');
  const roles = { main: ['#d40000'], light: ['#e2cf00'], line: ['#131f67', '#000000'] };
  const layer = (role, fill) => { // white = this colour, black = everything drawn over it
    const map = { '#d40000': '#000', '#e2cf00': '#000', '#131f67': '#000', '#000000': '#000' }; roles[role].forEach(c => map[c] = '#fff');
    return paint(`<g ${PLACE}><g clip-path="url(#panel)" fill="${map[rootFill.toLowerCase()] || '#000'}">${recolour(fig, map)}</g></g>`, fill);
  };
  const L = [layer('main', black ? 'url(#robe)' : 'url(#gold)'), layer('light', black ? C.paleGrey : C.paleGold), layer('line', C.line)];
  const pips = paint(`<g ${PLACE} fill="#fff">${uses.join('')}</g>`, suit), frame = paint(`<g ${PLACE}><rect ${box} fill="none" stroke="#fff" stroke-width="1.7"/></g>`, 'url(#bronze)');
  const inner = `<g ${PLACE}><rect x="${112.5 - f.hw + 2.6}" y="${157 - f.hh + 2.6}" width="${2 * f.hw - 5.2}" height="${2 * f.hh - 5.2}" fill="none" stroke="${C.line}" stroke-width="1.9"/></g>`;
  return svg(`<g ${PLACE}><g clip-path="url(#panel)"><rect ${box} fill="${C.face}"/><g clip-path="url(#bg)"><rect ${box} fill="${C.sky}"/><path d="${rays}" fill="${C.rays}"/></g></g></g>` +
    L.map(l => l.s).join('') + inner + frame.s + pips.s,
    `${defs}<clipPath id="panel"><rect ${box}/></clipPath><clipPath id="bg"><path d="${f.bg}" clip-rule="evenodd"/></clipPath>${[...L, frame, pips].map(l => l.d).join('')}`);
}
const back = () => svg(ART.back.art, ART.back.defs);
module.exports = { card, back, CARDS, svg };

if (require.main === module) (async () => {
  const { chromium } = require('playwright');
  const out = path.join(__dirname, 'output/sol'); fs.rmSync(out, { recursive: true, force: true }); fs.mkdirSync(out + '/png', { recursive: true });
  const jobs = [...CARDS.map(c => [`png/${c.name}.png`, card(c.src)]), ['sol-back.png', back()]];
  const browser = await chromium.launch(), pw = Math.round(PAGE[0] * DPI), ph = Math.round(PAGE[1] * DPI);
  await Promise.all([0, 1, 2, 3].map(async k => {
    const pg = await browser.newPage({ viewport: { width: pw, height: ph } });
    for (let i = k; i < jobs.length; i += 4) {
      await pg.setContent(`<body style="margin:0"><img style="display:block;width:${pw}px;height:${ph}px" src="data:image/svg+xml;base64,${Buffer.from(jobs[i][1]).toString('base64')}">`);
      await pg.locator('img').evaluate(e => e.decode()); await pg.screenshot({ path: `${out}/${jobs[i][0]}` });
    }
    await pg.close();
  }));
  // overview: what the cards look like after cutting
  const cw = 150, k = cw / CUT[0], b = (PAGE[0] - CUT[0]) / 2 * k, bh = (PAGE[1] - CUT[1]) / 2 * k;
  const p = await browser.newPage({ viewport: { width: 13 * (cw + 10) + 48, height: 600 }, deviceScaleFactor: 2 });
  const file = path.join(out, 'tmp.html');
  fs.writeFileSync(file, `<style>body{margin:0;padding:24px;background:#b9b4ab}div{float:left;position:relative;overflow:hidden;width:${cw}px;height:${CUT[1] * k}px;border-radius:${.126 * k}px;margin:0 10px 10px 0}img{position:absolute;left:${-b}px;top:${-bh}px;width:${PAGE[0] * k}px;height:${PAGE[1] * k}px}</style>` + jobs.map(j => `<div><img src="${j[0]}"></div>`).join(''));
  await p.goto('file://' + file); await p.evaluate(() => Promise.all([...document.images].map(i => i.decode())));
  await p.screenshot({ path: `${out}/sol-overview.png`, fullPage: true }); fs.unlinkSync(file);
  await browser.close(); console.log(`sol: ${CARDS.length} cards + back, ${pw}x${ph}px at ${DPI} dpi`);
})();
