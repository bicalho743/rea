// node imprimir.cjs  -> ../build/*.html viram PDFs em ../entrega/
const {chromium}=require('playwright'); const fs=require('fs'); const path=require('path');
(async()=>{
 const build=path.join(__dirname,'..','build'), out=path.join(__dirname,'..','entrega'); fs.mkdirSync(out,{recursive:true});
 const b=await chromium.launch(); const p=await b.newPage();
 const so=process.argv.slice(2);
 for(const f of fs.readdirSync(build).filter(f=>f.endsWith('.html')&&(!so.length||so.some(s=>f.includes(s))))){
   await p.goto('file://'+path.join(build,f)); await p.evaluate(()=>document.fonts.ready); await p.waitForTimeout(300);
   await p.pdf({path:path.join(out,f.replace('.html','.pdf')),preferCSSPageSize:true,printBackground:true});
   console.log('pdf',f);
 }
 await b.close();})();
