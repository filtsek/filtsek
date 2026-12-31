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
  beige: { main: '#8F6D36', light: '#D2BC93', greyMain: '#5A5753', greyLight: '#CFCBC1', dark: '#1A1410', paper: '#FFFFFF' },
  // Dark deck: black cards, cream hearts and diamonds, red spades and clubs, red courts.
  // cream = hearts, diamonds, faces | red = spades, clubs, clothes | deep, mid = darker reds | paper = card colour
  noir:  { darkDeck: true, cream: '#E6D6B0', red: '#C22B20', deep: '#6E150F', mid: '#8E1D14', panel: '#0F0C0B', dark: '#0F0C0B', paper: '#0F0C0B' },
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

const FIGURES = JSON.parse(fs.readFileSync(path.join(__dirname, 'source/figures.json'), 'utf8'));

const NOIR = JSON.parse(fs.readFileSync(path.join(__dirname, 'source/noir-art.json'), 'utf8'));
const layers = (name, t) => NOIR[name].map(([c, d]) => `<path fill="${t[c]}" fill-rule="evenodd" d="${d}"/>`).join('');
const back = t => wrap('<!-- Lily card back, original drawing. -->', `<g transform="translate(${W / 2} ${H / 2})">${layers('back', t)}</g>`, t.deep);

function card(src, t) {
  if (t.darkDeck) return darkCard(src, t);
  const { credit, rootFill, s } = art(src);
  const black = /^\w+[sc]$|^joker-black$/.test(src);
  if (src.startsWith('joker') && t.jester) { // jester picture in the middle, the deck's own JOKER lettering in two corners
    const word = s.match(/<g id="word"[\s\S]*?<\/g>/)[0].replace(/fill="[^"]*"/, `fill="${black ? t.dark : t.main}"`);
    const [pic, pw, ph] = t.jester[black ? 'black' : 'colour'], h = 252, w = h * pw / ph;
    return wrap('<!-- Jester picture supplied by the deck owner, for personal use. -->', `<g ${PLACE}><image href="${pic}" x="${112.5 - w / 2}" y="${157 - h / 2}" width="${w}" height="${h}"/>` +
      `${word}<use xlink:href="#word" transform="rotate(180 112.5 157)"/></g>`, t.paper);
  }
  const map = { '#d40000': black ? t.greyMain : t.main, '#e2cf00': black ? t.greyLight : t.light, '#131f67': t.dark, '#000000': t.dark, '#fefefe': t.paper };
  return wrap(credit, `<g ${PLACE} fill="${rootFill}">${s}</g>`, '#fefefe').replace(/#[0-9a-f]{6}\b/gi, c => map[c.toLowerCase()] || c);
}

// Black cards need a cream figure under the court art, or the faces would turn black too.
function darkCard(src, t) {
  const { credit, rootFill, s } = art(src);
  const black = /^\w+[sc]$|^joker-black$/.test(src), suit = black ? t.red : t.cream;
  const court = !!FIGURES[src]; // jacks, queens and kings wear red in every suit
  const map = { '#d40000': black || court ? t.deep : t.red, '#e2cf00': black || court ? t.red : t.cream, '#131f67': t.dark, '#000000': t.dark };
  const paint = x => x.replace(/#[0-9a-f]{6}\b/gi, c => map[c.toLowerCase()] || c);
  if (NOIR[src]) { // aces: keep the corners, swap the middle for the lily art
    const defs = s.match(/<defs>[\s\S]*?<\/defs>/)[0], corners = s.match(/<use [^>]*(#numeral|matrix\(-?0\.4)[^>]*\/>/g).join('');
    return wrap(credit, `<g ${PLACE} fill="${suit}">${defs}${corners}<g transform="translate(112.5 157) scale(1.3)">${layers(src, t)}</g></g>`, t.paper);
  }
  const f = FIGURES[src];
  if (f) {
    const box = `x="${112.5 - f.hw + 1}" y="${157 - f.hh + 1}" width="${2 * f.hw - 2}" height="${2 * f.hh - 2}"`;
    const pips = (s.match(/<use [^>]*\/>/g) || []).join(''), defs = (s.match(/<defs>[\s\S]*?<\/defs>/) || [''])[0];
    const figure = paint(s.replace(defs, '').replace(/<use [^>]*\/>/g, ''));
    return wrap(credit, `<g ${PLACE} fill="${suit}">${defs}<clipPath id="panel"><rect ${box}/></clipPath>` +
      `<g clip-path="url(#panel)" fill="${map[rootFill] || t.dark}"><rect ${box} fill="${t.cream}"/><path d="${f.bg}" fill="${t.panel}"/>${figure}</g>` +
      `<rect ${box} fill="none" stroke="${t.red}" stroke-width="1.3"/>${pips}</g>`, t.paper);
  }
  if (src.startsWith('joker')) {
    // small suit symbols get their real suit colour, the figure gets a cream outline
    const recolour = (x, id, c) => x.replace(new RegExp(`(<g id="${id}">)([\\s\\S]*?)(</g>)`), (m, a, b, z) => a.replace('>', ` fill="${c}">`) + b.replace(/ style="[^"]*"/g, '') + z);
    let j = s; for (const [id, c] of [['spade', t.red], ['club', t.red], ['heart', t.cream], ['diamond', t.cream]]) j = recolour(j, id, c);
    j = j.replace(/(<g id="word") fill="[^"]*"/, `$1 fill="${suit}"`).replace(/<\/defs>/, `</defs><path d="${FIGURES.joker.fig}" fill="${t.cream}"/>`);
    return wrap(credit, `<g ${PLACE} fill="${suit}">${paint(j)}</g>`, t.paper);
  }
  return wrap(credit, `<g ${PLACE} fill="${suit}">${s.replaceAll('#d40000', suit)}</g>`, t.paper);
}

function art(src) {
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
  return { credit, rootFill, s };
}
const PLACE = `transform="translate(${W / 2} ${H / 2}) scale(${SHRINK}) translate(-112.5 -157)"`;
function wrap(credit, inner, paper) {
  return `${credit}\n<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" ` +
    `width="${CARD_W + 2 * BLEED}mm" height="${CARD_H + 2 * BLEED}mm" viewBox="0 0 ${W} ${H}">` +
    `<rect x="${-W}" y="${-H}" width="${3 * W}" height="${3 * H}" fill="${paper}"/>${inner}</svg>\n`;
}
// The jester picture is somebody else's drawing, so it is never stored in git. If the coloured versions are here
// (made by source/jester/prepare.py), pink and beige use them and are written to output/private/ instead of output/.
// NO_JESTER=1 node build.js pink beige   builds the public versions with the original jokers.
for (const [name, t] of Object.entries(THEMES)) {
  const f = k => path.join(__dirname, `source/jester/jester-${name}-${k}.png`);
  if (!process.env.NO_JESTER && fs.existsSync(f('colour')) && fs.existsSync(f('black'))) t.jester = Object.fromEntries(['colour', 'black'].map(k => {
    const b = fs.readFileSync(f(k)); return [k, ['data:image/png;base64,' + b.toString('base64'), b.readUInt32BE(16), b.readUInt32BE(20)]];
  }));
}
const uri = s => 'data:image/svg+xml;base64,' + Buffer.from(s).toString('base64');

module.exports = { card, back, art, FIGURES, CARDS, THEMES };
if (require.main === module) (async () => {
  const { chromium } = require('playwright');
  const browser = await chromium.launch();
  const pick = process.argv.slice(2);
  for (const [name, t] of Object.entries(THEMES)) {
    if (pick.length && !pick.includes(name)) continue;
    const out = path.join(__dirname, 'output', t.jester ? 'private' : '', name);
    fs.rmSync(out, { recursive: true, force: true });
    fs.mkdirSync(out + '/svg', { recursive: true }); fs.mkdirSync(out + '/png', { recursive: true });
    const svgs = CARDS.map(c => card(c.src, t));
    CARDS.forEach((c, i) => fs.writeFileSync(`${out}/svg/${c.name}.svg`, svgs[i]));

    // PNG, one per card, including bleed
    const px = mm => Math.round(mm / 25.4 * DPI), pw = px(CARD_W + 2 * BLEED), ph = px(CARD_H + 2 * BLEED);
    const jobs = CARDS.map((c, i) => [`png/${c.name}.png`, svgs[i]]);
    if (t.darkDeck) { jobs.push([`${name}-back.png`, back(t)]); fs.writeFileSync(`${out}/${name}-back.svg`, back(t)); }
    await Promise.all([0, 1, 2, 3].map(async k => {
      const pg = await browser.newPage({ viewport: { width: pw, height: ph } });
      for (let i = k; i < jobs.length; i += 4) {
        await pg.setContent(`<body style="margin:0"><img style="display:block;width:${pw}px;height:${ph}px" src="${uri(jobs[i][1])}">`);
        await pg.locator('img').evaluate(e => e.decode());
        await pg.screenshot({ path: `${out}/${jobs[i][0]}` });
      }
      await pg.close();
    }));
    const page = await browser.newPage();
    // PDF, one card per page, sharp at any size
    const mw = CARD_W + 2 * BLEED, mh = CARD_H + 2 * BLEED;
    const pdf = async (list, file) => {
      await page.setContent(`<style>@page{size:${mw / 25.4}in ${mh / 25.4}in;margin:0}body{margin:0;background:${t.paper}}img{display:block;width:${mw}mm;height:${mh}mm;break-after:page}img:last-child{break-after:auto}</style>` + list.map(s => `<img src="${uri(s)}">`).join(''));
      await page.evaluate(() => Promise.all([...document.images].map(i => i.decode())));
      await page.pdf({ path: `${out}/${file}`, preferCSSPageSize: true, printBackground: true });
    };
    await pdf(svgs, `${name}-deck.pdf`);
    if (t.darkDeck) await pdf([back(t)], `${name}-back.pdf`);

    // Overview: every card as it looks after cutting
    const cw = 150, k = cw / CARD_W, r = 3.2 * k;
    const html = `<style>body{margin:0;padding:24px;background:#c9c9cf;width:${13 * (cw + 10)}px}div{display:inline-block;position:relative;overflow:hidden;width:${cw}px;height:${CARD_H * k}px;border-radius:${r}px;margin:0 10px 10px 0;vertical-align:top}img{position:absolute;left:${-BLEED * k}px;top:${-BLEED * k}px;width:${mw * k}px;height:${mh * k}px}</style>` +
      [...svgs, ...(t.darkDeck ? [back(t)] : [])].map(s => `<div><img src="${uri(s)}"></div>`).join('');
    const p2 = await browser.newPage({ viewport: { width: 13 * (cw + 10) + 48, height: 600 }, deviceScaleFactor: 2 });
    await p2.setContent(html.replace(/<\/div><div>/g, '</div><div>'));
    await p2.evaluate(() => Promise.all([...document.images].map(i => i.decode())));
    await p2.screenshot({ path: `${out}/${name}-overview.png`, fullPage: true });
    await page.close(); await p2.close();
    console.log(`${name}: ${svgs.length} cards, ${pw}x${ph}px at ${DPI} dpi`);
  }
  await browser.close();
})();
