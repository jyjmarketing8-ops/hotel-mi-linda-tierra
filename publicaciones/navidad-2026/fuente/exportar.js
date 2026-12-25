// Exporta cada <section class="p"> de publicaciones.html a JPG. Uso: node exportar.js  (requiere playwright)
const {chromium}=require('playwright'),path=require('path');
(async()=>{
  const solo=process.argv[2]||'',b=await chromium.launch(),p=await b.newPage({viewport:{width:1160,height:1400}});
  p.on('requestfailed',r=>console.log('no cargó:',r.url()));
  await p.goto('file://'+path.join(__dirname,'publicaciones.html'),{waitUntil:'load'});
  await p.evaluate(()=>document.fonts.ready);
  for(const s of await p.$$('.p')){const id=await s.getAttribute('id');if(!id.includes(solo))continue;
    await s.screenshot({path:path.join(__dirname,'..',id+'.jpg'),type:'jpeg',quality:92});console.log(id)}
  await b.close();
})();
