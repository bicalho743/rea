// node render-area-membros.js PASTA_SAIDA
const {chromium}=require('playwright'); const path=require('path');
(async()=>{
 const out=process.argv[2]; const b=await chromium.launch(); const p=await b.newPage({viewport:{width:2000,height:1200}});
 await p.goto('file://'+path.join(__dirname,'area-membros.html')); await p.waitForTimeout(1500); await p.evaluate(()=>document.fonts.ready);
 const itens={banner:'banner-desktop-1920x600',mobile:'banner-celular-720x960',m1:'modulo-1-comece-aqui',m2:'modulo-2-planilhas',m3:'modulo-3-desafios',m4:'modulo-4-ebooks',m5:'modulo-5-bonus',cab:'logo-cabecalho-transparente'};
 for(const [id,nome] of Object.entries(itens)){ await p.locator('#'+id).screenshot({path:path.join(out,nome+'.png'),omitBackground:id==='cab'}); }
 await b.close();})();
