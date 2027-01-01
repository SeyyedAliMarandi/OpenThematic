const test=require('node:test');
const assert=require('node:assert/strict');
const OT=require('../src/core');
const sample=require('../src/article-sample');
test('published exercise reconstructs the article tables and contains no completed reviewer judgments',()=>{
 const p=sample.create();
 assert.equal(p.segments.length,94);
 assert.equal(p.documents.length,22);
 assert.equal(new Set(p.segments.map(s=>OT.pageKey(s))).size,21);
 assert.equal(p.codes.length,63);
 assert.equal(p.themes.length,75);
 assert.equal(p.reviewed.length,0);
 assert.equal(p.assignments.length,104);assert.ok(p.assignments.every(a=>a.coder==='A'));
 assert.equal(OT.agreement(p,p.codes[0].id).n,0);
 assert.doesNotThrow(()=>OT.validate(p));
});
test('sample copies are independent and preserve requested settings',()=>{
 const a=sample.create({language:'en'}), b=sample.create();
 assert.equal(a.settings.language,'en');
 const original=b.segments[0].text;
 a.segments[0].text='edited';a.codes[0].name='changed';a.notes={};
 assert.equal(b.segments[0].text,original);
 assert.notEqual(b.codes[0].name,'changed');
 assert.equal(sample.create().segments[0].text,original);
});
test('matrix counts reconcile with evidence and coder selection',()=>{
 const p=sample.create(),m=OT.matrix(p,'page','A'),b=OT.matrix(p,'document','B');
 assert.equal(m.columns.length,21);
 assert.equal(m.rows.length,63);
 for(const row of m.rows)for(const [i,n] of row.counts.entries()){
  assert.equal(OT.retrieve(p,{code:row.id,coder:'A'}).filter(s=>OT.pageKey(s)===m.columns[i].key).length,n);
 }
 assert.equal(m.rows.flatMap(r=>r.counts).reduce((a,b)=>a+b,0),p.assignments.length);
 assert.ok(b.rows.every(r=>r.counts.every(n=>n===0)));
});

test('article tables reconcile all excerpt IDs, base themes and assignments',()=>{
 const p=sample.create(),t=OT.codingTables(p);
 assert.equal(t.evidence.length,94);assert.equal(t.findings.length,104);assert.equal(t.hierarchy.length,63);
 assert.equal(new Set(t.evidence.map(r=>r[0])).size,94);
 assert.equal(new Set(t.hierarchy.map(r=>r[1])).size,10);
 assert.equal(new Set(t.hierarchy.map(r=>r[2])).size,2);
 assert.ok(t.findings.every(r=>t.evidence.some(e=>e[0]===r[0])&&t.hierarchy.some(h=>h.join('|')===r.slice(2).join('|'))));
 assert.equal(OT.codingTables(p,'B').findings.length,0);
 assert.equal(sample.url,'https://quarterly.risstudies.org/article_172406.html');
});
