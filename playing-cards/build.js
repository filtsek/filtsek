// Recolours the 54 source cards and writes print-ready files.
// Run:  node build.js            (all themes)
//       node build.js pink       (one theme)
const fs = require('fs'), path = require('path');

// ---------- CHANGE COLOURS HERE ----------
// main  = hearts, diamonds, strongest colour in the clothes
// light = second colour in the clothes
// greyMain / greyLight = the same two, but for spades, clubs and the black joker
// dark  = outlines, spades, clubs
// paper = card background
const THEMES = {
  pink:  { main: '#E8418F', light: '#F9BBD6', greyMain: '#5A5A5A', greyLight: '#CFCFCF', dark: '#1A1416', paper: '#FFFFFF' },
  beige: { main: '#8F6D36', light: '#D2BC93', greyMain: '#5A5753', greyLight: '#CFCBC1', dark: '#1A1410', paper: '#FFFBEE' },
};
// ---------- PRINT SIZE (mm) ----------
const CARD_W = 63.5, CARD_H = 88.9; // poker size, same as Bicycle
const BLEED = 3.175;                // extra edge on each side that gets cut off
const DPI = 600;
const SHRINK = 0.95;                // keeps corner symbols away from the cut line

const UNIT = CARD_W / 225;          // source cards are 225 x 314 units
const W = (CARD_W + 2 * BLEED) / UNIT, H = (CARD_H + 2 * BLEED) / UNIT;
const SUITS = [['s', 'spades'], ['h', 'hearts'], ['c', 'clubs'], ['d', 'diamonds']];
const RANKS = [['1', 'ace'], ...[2,3,4,5,6,7,8,9,10].map(n => [`${n}`, `${n}`]), ['j', 'jack'], ['q', 'queen'], ['k', 'king']];
const CARDS = SUITS.flatMap(([s, sn]) => RANKS.map(([r, rn]) => [`${r}${s}`, `${sn}-${rn}`]))
  .concat([['joker-colour', 'joker-colour'], ['joker-black', 'joker-black']])
  .map(([src, name], i) => ({ src, name: `${String(i + 1).padStart(2, '0')}-${name}` }));

function card(src, t) {
  let s = fs.readFileSync(path.join(__dirname, 'source/cards', src + '.svg'), 'utf8');
  const credit = (s.match(/^<!--.*?-->/) || ['<!-- Card art: Chris Aguilar / Twist Digital (ace of spades: Byron Knoll), LGPL-3.0. Modified: recoloured, resized, bleed added. -->'])[0];
  const rootFill = (s.match(/<svg[^>]*?\sfill="([^"]+)"/) || [])[1] || '#000000';
  s = s.replace(/<\?xml.*?\?>/, '').replace(/^\s*<!--[\s\S]*?-->/, '').replace(/<svg[\s\S]*?>/, '').replace(/<\/svg>\s*$/, '')
    .replace(/<style>[\s\S]*?<\/style>/, '')
    .replace(/<g class="mini-card">[\s\S]*?<\/g>/, '')
    .replace(/<rect width="100%" height="100%"[^>]*\/>/, '');
  // Source art fixes: make symbol positions mirror exactly (card centre is 112.5, 157)
  s = s.replace('(1,0,0,1,84,120.5)', '(1,0,0,1,84,128)').replaceAll(',128.5)', ',128)')
    .replaceAll(',221)', ',219)').replaceAll('141,248.5)', '141,249.5)').replaceAll('140,236)', '141,231.5)').replaceAll('(-0.4,0,0,-0.4,218,263)', '(-0.4,0,0,-0.4,219,263)');
  const black = /^\w+[sc]$|^joker-black$/.test(src);
  const map = { '#d40000': black ? t.greyMain : t.main, '#e2cf00': black ? t.greyLight : t.light, '#131f67': t.dark, '#000000': t.dark, '#fefefe': t.paper };
  const body = `<rect x="${-W}" y="${-H}" width="${3 * W}" height="${3 * H}" fill="#fefefe"/>` +
    `<g transform="translate(${W / 2} ${H / 2}) scale(${SHRINK}) translate(-112.5 -157)" fill="${rootFill}">${s}</g>`;
  return `${credit}\n<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" ` +
    `width="${CARD_W + 2 * BLEED}mm" height="${CARD_H + 2 * BLEED}mm" viewBox="0 0 ${W} ${H}">` +
    body.replace(/#[0-9a-f]{6}\b/gi, c => map[c.toLowerCase()] || c) + '</svg>\n';
}
const uri = s => 'data:image/svg+xml;base64,' + Buffer.from(s).toString('base64');

(async () => {
  const { chromium } = require('playwright');
  const browser = await chromium.launch();
  const pick = process.argv.slice(2);
  for (const [name, t] of Object.entries(THEMES)) {
    if (pick.length && !pick.includes(name)) continue;
    const out = path.join(__dirname, 'output', name);
    fs.rmSync(out, { recursive: true, force: true });
    fs.mkdirSync(out + '/svg', { recursive: true }); fs.mkdirSync(out + '/png', { recursive: true });
    const svgs = CARDS.map(c => card(c.src, t));
    CARDS.forEach((c, i) => fs.writeFileSync(`${out}/svg/${c.name}.svg`, svgs[i]));

    // PNG, one per card, including bleed
    const px = mm => Math.round(mm / 25.4 * DPI), pw = px(CARD_W + 2 * BLEED), ph = px(CARD_H + 2 * BLEED);
    const page = await browser.newPage({ viewport: { width: pw, height: ph } });
    for (let i = 0; i < svgs.length; i++) {
      await page.setContent(`<body style="margin:0"><img style="display:block;width:${pw}px;height:${ph}px" src="${uri(svgs[i])}">`);
      await page.locator('img').evaluate(e => e.decode());
      await page.screenshot({ path: `${out}/png/${CARDS[i].name}.png` });
    }
    // PDF, one card per page, sharp at any size
    const mw = CARD_W + 2 * BLEED, mh = CARD_H + 2 * BLEED;
    await page.setContent(`<style>@page{size:${mw / 25.4}in ${mh / 25.4}in;margin:0}body{margin:0;background:${t.paper}}img{display:block;width:${mw}mm;height:${mh}mm;break-after:page}img:last-child{break-after:auto}</style>` + svgs.map(s => `<img src="${uri(s)}">`).join(''));
    await page.evaluate(() => Promise.all([...document.images].map(i => i.decode())));
    await page.pdf({ path: `${out}/${name}-deck.pdf`, preferCSSPageSize: true, printBackground: true });

    // Overview: every card as it looks after cutting
    const cw = 150, k = cw / CARD_W, r = 3.2 * k;
    const html = `<style>body{margin:0;padding:24px;background:#c9c9cf;width:${13 * (cw + 10)}px}div{display:inline-block;position:relative;overflow:hidden;width:${cw}px;height:${CARD_H * k}px;border-radius:${r}px;margin:0 10px 10px 0;vertical-align:top}img{position:absolute;left:${-BLEED * k}px;top:${-BLEED * k}px;width:${mw * k}px;height:${mh * k}px}</style>` +
      svgs.map(s => `<div><img src="${uri(s)}"></div>`).join('');
    const p2 = await browser.newPage({ viewport: { width: 13 * (cw + 10) + 48, height: 600 }, deviceScaleFactor: 2 });
    await p2.setContent(html.replace(/<\/div><div>/g, '</div><div>'));
    await p2.evaluate(() => Promise.all([...document.images].map(i => i.decode())));
    await p2.screenshot({ path: `${out}/${name}-overview.png`, fullPage: true });
    await page.close(); await p2.close();
    console.log(`${name}: ${svgs.length} cards, ${pw}x${ph}px at ${DPI} dpi`);
  }
  await browser.close();
})();
