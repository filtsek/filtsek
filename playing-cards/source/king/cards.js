const fs=require('fs'),R=__dirname+'/../../';const {chromium}=require('playwright');const {THEMES}=require(R+'build.js');
const W=69.85,H=95.25,PL=`transform="translate(${W/2} ${H/2}) scale(${.95*63.5/225}) translate(-112.5 -157)"`;
const X=31.8,Y=28.1,PW=161.4,PH=PW*958/600,y0=157-PH/2;
const mk=(src,theme,img)=>{const t=THEMES[theme],s=fs.readFileSync(R+`source/cards/${src}.svg`,'utf8'),black=/[sc]$/.test(src),ink=black?t.dark:t.main;
 const maxi=s.slice(s.indexOf('<g class="maxi-card">'));const uses=maxi.match(/<use [^>]*\/>/g).filter(u=>/#(suit|numeral)/.test(u)).join('');
 const defs=s.match(/<(path|polygon) id="(suit|numeral)"[\s\S]*?\/>/g).map(d=>d.replace(/ fill="[^"]*"/,'')).join('');
 const b='data:image/png;base64,'+fs.readFileSync(img).toString('base64');
 return `<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="${W}mm" height="${H}mm" viewBox="0 0 ${W} ${H}"><rect width="${W}" height="${H}" fill="#fff"/><defs>${defs}<clipPath id="p"><rect x="${X}" y="${y0}" width="${PW}" height="${PH}"/></clipPath></defs><g ${PL} fill="${ink}"><image clip-path="url(#p)" href="${b}" x="${X}" y="${y0}" width="${PW}" height="${PH}"/><rect x="${X}" y="${y0}" width="${PW}" height="${PH}" fill="none" stroke="${t.dark}" stroke-width="1.7"/>${uses}</g></svg>`};
(async()=>{const br=await chromium.launch();await Promise.all([['kh','pink','king-pink-red.png','K-hearts-pink'],['ks','pink','king-black.png','K-spades-pink'],['kh','beige','king-beige-red.png','K-hearts-beige']].map(async([a,t,i,o])=>{
 const v=mk(a,t,i);fs.writeFileSync(o+'.svg',v);const p=await br.newPage({viewport:{width:1650,height:2250}});await p.setContent(`<body style="margin:0"><img style="display:block;width:1650px;height:2250px" src="data:image/svg+xml;base64,${Buffer.from(v).toString('base64')}">`);await p.locator('img').evaluate(e=>e.decode());await p.screenshot({path:o+'.png'})}));await br.close()})()
