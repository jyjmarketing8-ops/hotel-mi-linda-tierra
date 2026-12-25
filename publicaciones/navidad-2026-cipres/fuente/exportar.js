// Exporta cada pieza a JPG. Uso: node exportar.js [carpeta con los recortes] [filtro]   (requiere playwright)
const {chromium}=require('playwright'),path=require('path');
(async()=>{
  const r=path.resolve(process.argv[2]||path.join(__dirname,'stock/recortes')),solo=process.argv[3]||'';
  const b=await chromium.launch(),p=await b.newPage({viewport:{width:1160,height:1400}});
  p.on('requestfailed',q=>console.log('no cargó:',q.url()));
  await p.goto('file://'+path.join(__dirname,'publicaciones.html')+'?r='+encodeURIComponent('file://'+r),{waitUntil:'load'});
  await p.evaluate(()=>document.fonts.ready);
  for(const s of await p.$$('.p')){const id=await s.getAttribute('id');if(!id.includes(solo))continue;
    await s.screenshot({path:path.join(__dirname,'..',id+'.jpg'),type:'jpeg',quality:92});console.log(id)}
  await b.close();
})();
