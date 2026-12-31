// Puts the card art into editor.html and writes one stand-alone page: output/private/deck-editor.html
// With source/jester/jester-map.png (never in git) the page uses the jester as joker, otherwise the original jokers.
const fs = require('fs'), path = require('path'), R = path.join(__dirname, '../../');
const { art, FIGURES, CARDS } = require(R + 'build.js');
const tidy = s => s.replace(/\s+/g, ' '), map = R + 'source/jester/jester-map.png', out = R + 'output/private/';
const D = { cards: CARDS, figures: Object.fromEntries(Object.entries(FIGURES).filter(([k]) => k !== 'joker')), art: {} };
for (const c of CARDS) { const a = art(c.src); D.art[c.src] = { root: a.rootFill, s: tidy(a.s) }; }
D.word = art('joker-colour').s.match(/<g id="word"[\s\S]*?<\/g>/)[0].replace(/ fill="[^"]*"/, '');
if (fs.existsSync(map)) { D.jester = 'data:image/png;base64,' + fs.readFileSync(map).toString('base64'); delete D.art['joker-colour']; delete D.art['joker-black']; }
fs.mkdirSync(out, { recursive: true });
fs.writeFileSync(out + 'deck-editor.html', fs.readFileSync(__dirname + '/editor.html', 'utf8').replace('/*DATA*/null', () => JSON.stringify(D).replace(/<\//g, '<\\/')));
console.log('deck-editor.html', (fs.statSync(out + 'deck-editor.html').size / 1e6).toFixed(1) + ' MB');
