const fs=require('fs'),{chromium}=require('playwright');const j=JSON.parse(fs.readFileSync(process.argv[2]));
(async()=>{const b=await chromium.launch(),vb=j.items.map(i=>i[1].split(' ').map(Number)),h=Math.max(...vb.map(v=>j.w*v[3]/v[2])),rows=Math.ceil(j.items.length/j.cols);
const p=await b.newPage({viewport:{width:j.cols*(j.w+12)+12,height:Math.round(rows*(h+12)+12)}});
await p.setContent(`<body style="margin:12px;background:#8f8c88;display:grid;grid-template-columns:repeat(${j.cols},${j.w}px);gap:12px">`+j.items.map((i,k)=>`<img style="border-radius:${j.w*.05}px;background:${j.bg}" width="${j.w}" src="data:image/svg+xml;base64,${Buffer.from(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="${i[1]}" width="${j.w}" height="${j.w*vb[k][3]/vb[k][2]}">${i[0]}</svg>`).toString('base64')}">`).join(''));
await p.evaluate(()=>Promise.all([...document.images].map(i=>i.decode())));await p.screenshot({path:j.out});await b.close()})()
