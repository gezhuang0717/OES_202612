const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const S=require('../website/static/js/mass-surface.js'),P=require('../website/static/js/physics.js');
const maps=['hfb17','hfb24'].map(k=>new Map(require('../website/static/data/massmodels/'+k+'.json').rows.map(([z,n,m])=>[z*1000+n,P.primitive('model:'+k+':'+(z*1000+n),m,null)])));
const lines=fs.readFileSync(path.join(__dirname,'../results/filter_reference.csv'),'utf8').trimEnd().split('\n').slice(1);
let n=0,blank=0,worst=0;
for(const line of lines){
 const [z,n0,q,...expected]=line.split(',');
 maps.forEach((M,i)=>{
 const v=M.has(+z*1000+ +n0)?S.evaluatePaper(q,+z,+n0,(a,b)=>M.get(a*1000+b)):null;
 if(expected[i]===''){assert.equal(v,null);blank++;return;}
 assert.ok(v,line);assert.equal(v.e,null);assert.equal(v.bound,null);assert.equal(v.diagonal,null);
 const err=Math.abs(v.v-Number(expected[i]));worst=Math.max(worst,err);assert.ok(err<1e-7,line);n++;});
}
console.log({values:n,missing:blank,largest_difference_keV:worst,filters:Object.keys(S.paper).length});
