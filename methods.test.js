const test=require('node:test');
const assert=require('node:assert/strict');
const ot=require('./core');
const {run}=require('./examples/seminar');
test('seminar reference table and evidence',()=>{
 const r=run(ot);
 assert.deepEqual(r.evidence,['1','3','5','7']);
 assert.deepEqual(r.agreement,{n:8,yy:3,yn:1,ny:0,nn:4,observed:.875,kappa:.75});
});
test('explicit-only sensitivity analysis',()=>{
 assert.equal(run(ot,[1,3,5],[1,3,5]).agreement.kappa,1);
});
test('constant positive ratings',()=>assert.equal(run(ot,[1,2,3,4,5,6,7,8],[1,2,3,4,5,6,7,8]).agreement.kappa,null));
test('zero observed and expected agreement',()=>assert.equal(run(ot,[],[1,2,3,4,5,6,7,8]).agreement.kappa,0));
test('all 256 pairs of four-unit ratings match cross-product formula',()=>{
 for(let x=0;x<16;x++)for(let y=0;y<16;y++){
  const p=ot.empty();ot.addDoc(p,'test','a\nb\nc\nd');const c=ot.addCode(p,'example');
  const counts=[0,0,0,0];
  p.segments.forEach((s,i)=>{
   const a=(x>>i)&1,b=(y>>i)&1;counts[2*a+b]++;
   if(a)ot.toggle(p,s.id,c.id,'A');
   if(b)ot.toggle(p,s.id,c.id,'B');
   for(const coder of ['A','B'])ot.reviewed(p,s.id,coder,true);
  });
  const [d,c1,b,a]=counts,den=(a+b)*(b+d)+(a+c1)*(c1+d);
  const k=ot.agreement(p,c.id).kappa;
  if(den) assert.ok(Number.isFinite(k)&&Math.abs(k-2*(a*d-b*c1)/den)<1e-12);
  else assert.equal(k,null);
 }
});
test('one edited unit needs fresh reviews from both coders',()=>{
 const p=ot.empty();ot.addDoc(p,'test','a\nb');
 for(const s of p.segments)for(const coder of ['A','B'])ot.reviewed(p,s.id,coder,true);
 const s=p.segments[0];s.text='revised';
 ot.reviewed(p,s.id,'A',true);assert.equal(ot.agreementReport(p).both,1);
 ot.reviewed(p,s.id,'B',true);assert.equal(ot.agreementReport(p).both,2);
});
