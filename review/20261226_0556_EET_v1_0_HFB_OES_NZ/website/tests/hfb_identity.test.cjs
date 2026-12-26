const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const js=fs.readFileSync('static/js/nuclide-chart.js','utf8'),ctx={crypto:require('node:crypto').webcrypto,TextDecoder};
vm.runInNewContext(js.slice(js.indexOf('  async function checkedModel('),js.indexOf('  function loadModels(k)')),ctx);
const index=require('../static/data/massmodels-index.json').models;
const S=require('../static/js/mass-surface.js'),P=require('../static/js/physics.js');
for(const k of ['hfb17','hfb24'])test(k+' identity, original payload hash, rejected substitutions, no model sigma',async()=>{
 const m=index[k],body=fs.readFileSync('static/data/'+m.data_url),d=await ctx.checkedModel(new Response(body),k,m);
 await assert.rejects(ctx.checkedModel(new Response(body),k,{...m,payload_sha256:'stale'}));
 await assert.rejects(ctx.checkedModel(new Response(body),k,{...m,source:{...m.source,doi:'wrong'}}));
 await assert.rejects(ctx.checkedModel(new Response(body),k==='hfb17'?'hfb24':'hfb17',m));
 const map=new Map(d.rows.map(([z,n,v])=>[z*1000+n,P.primitive('model:'+k+':'+(z*1000+n),v,null)]));
 for(const name of Object.keys(S.paper)){
   const v=S.evaluatePaper(name,50,82,(z,n)=>map.get(z*1000+n));
   assert.ok(Number.isFinite(v.v));assert.equal(v.e,null);assert.equal(v.diagonal,null);assert.equal(v.bound,null);
 }
 if(k==='hfb17')assert.equal(S.evaluatePaper('oes_ro_n',105,150,(z,n)=>map.get(z*1000+n)),null);
});
