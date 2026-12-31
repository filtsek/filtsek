const fs=require('fs'),{chromium}=require('playwright');const D='/home/user/filtsek/playing-cards/source/cards/';
const L=['js','qs','ks','jh','qh','kh','jc','qc','kc','jd','qd','kd','joker-colour'];
(async()=>{const b=await chromium.launch();await Promise.all(L.map(async n=>{const p=await b.newPage({viewport:{width:1350,height:1884}});
let s=fs.readFileSync(D+n+'.svg','utf8').replace(/<\?xml.*?\?>/,'').replace(/<style>[\s\S]*?<\/style>/,'').replace(/<g class="mini-card">[\s\S]*?<\/g>/,'');
if(!n.startsWith('joker'))s=s.replace(/<use [^>]*#(suit|numeral)[^>]*\/>/g,'');
s=s.replace(/width="225px" height="314px"/,'width="1350" height="1884"');
await p.setContent('<body style="margin:0;background:#fff">'+s.replace(/^<!--.*?-->/,''));await p.screenshot({path:n+'.png'});}));await b.close()})()
