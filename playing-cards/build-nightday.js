// "Night & Day" deck: every card is drawn by the Python scripts in source/nightday/.
// Run:  node build-nightday.js      -> output/nightday/      (needs python3 with shapely, numpy, fonttools, brotli)
// To change colours edit the first lines of source/nightday/eng.py (NAVY, BEIGE, SAND, ...).
// Sizes follow the MakePlayingCards poker template (cut 2.48 x 3.46 in, bleed 2.72 x 3.7 in).
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const CUT = [2.48, 3.46], PAGE = [2.72, 3.7], DPI = 600, U = 225 / CUT[0], W = PAGE[0] * U, H = PAGE[1] * U, PAPER = '#FFFFFF';
const src = path.join(__dirname, 'source/nightday'), out = path.join(__dirname, 'output/nightday');
execFileSync('python3', ['-B', path.join(src, 'faces.py')], { stdio: 'inherit' });
const deck = JSON.parse(fs.readFileSync(path.join(src, 'deck.json'), 'utf8')); fs.unlinkSync(path.join(src, 'deck.json'));
const svg = art => `<svg xmlns="http://www.w3.org/2000/svg" width="${PAGE[0]}in" height="${PAGE[1]}in" viewBox="${-W / 2} ${-H / 2} ${W} ${H}"><rect x="${-W}" y="${-H}" width="${2 * W}" height="${2 * H}" fill="${PAPER}"/>${art}</svg>`;
(async () => {
  const { chromium } = require('playwright');
  fs.rmSync(out, { recursive: true, force: true }); fs.mkdirSync(out + '/png', { recursive: true });
  const jobs = Object.entries(deck).map(([n, a], i) => [`png/${String(i + 1).padStart(2, '0')}-${n}.png`, svg(a)]);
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
  const cw = 150, k = cw / CUT[0], b = (PAGE[0] - CUT[0]) / 2 * k, bh = (PAGE[1] - CUT[1]) / 2 * k, file = path.join(out, 'tmp.html');
  const p = await browser.newPage({ viewport: { width: 13 * (cw + 10) + 48, height: 600 }, deviceScaleFactor: 2 });
  fs.writeFileSync(file, `<style>body{margin:0;padding:24px;background:#8e8a86}div{float:left;position:relative;overflow:hidden;width:${cw}px;height:${CUT[1] * k}px;border-radius:${.126 * k}px;margin:0 10px 10px 0}img{position:absolute;left:${-b}px;top:${-bh}px;width:${PAGE[0] * k}px;height:${PAGE[1] * k}px}</style>` + jobs.map(j => `<div><img src="${j[0]}"></div>`).join(''));
  await p.goto('file://' + file); await p.evaluate(() => Promise.all([...document.images].map(i => i.decode())));
  await p.screenshot({ path: `${out}/nightday-overview.png`, fullPage: true }); fs.unlinkSync(file);
  await browser.close(); console.log(`night & day: ${jobs.length} cards, ${pw}x${ph}px at ${DPI} dpi`);
})();
