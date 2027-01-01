const test = require('node:test');
const assert = require('node:assert/strict');
const ot = require('./core');
function data() {
  const p = ot.empty();
  ot.addDoc(p, 'جلسه', ' الف\r\n\nب\nج\nد ');
  const {id} = ot.addCode(p, 'بحث');
  return {p, id, ids:p.segments.map(s => s.id)};
}
function rate(a, b) {
  const f = data();
  for (const [coder, values] of [['A',a],['B',b]]) {
    ot.applyCode(f.p, values.map(i=>f.ids[i]), f.id, coder);
    for (const s of f.ids) ot.reviewed(f.p, s, coder, true);
  }
  return f;
}
test('normalize labels without altering source text', () => {
  const p = ot.empty();
  ot.addDoc(p, 'نمونه', 'كِتاب');
  assert.equal(ot.norm('كِتاب'), 'کتاب');
  assert.equal(p.segments[0].text, 'كِتاب');
  assert.equal(ot.norm('گفت‌وگو'), ot.norm('گفت وگو'));
});
test('ignore blank lines and preserve order', () => {
  assert.deepEqual(data().p.segments.map(s=>s.text), ['الف','ب','ج','د']);
});
test('invalid source leaves no partial document', () => {
  const p = ot.empty();
  assert.throws(()=>ot.addSource(p,{title:'مثال'},[{text:'اول'},{text:''}]));
  assert.equal(p.documents.length + p.segments.length,0);
});
test('batch coding is idempotent', () => {
  const {p,id,ids} = data();
  assert.equal(ot.applyCode(p,[...ids,ids[0]],id,'A'),4);
  assert.equal(ot.applyCode(p,ids,id,'A'),0);
});
test('unknown segment rejects entire batch', () => {
  const {p,id,ids} = data();
  assert.throws(()=>ot.applyCode(p,[ids[0],'missing'],id,'A'));
  assert.equal(p.assignments.length,0);
});
test('exclude unreviewed passages', () => {
  const {p,id} = data();
  assert.equal(ot.agreement(p,id).observed,null);
});
test('constant negative judgments give undefined kappa', () => {
  const {p,id} = rate([],[]);
  assert.equal(ot.agreement(p,id).kappa,null);
  assert.equal(ot.agreement(p,id).observed,1);
});
test('worked example has one disagreement', () => {
  const {p,id} = rate([0,2],[0]);
  assert.deepEqual(ot.agreement(p,id),{n:4,yy:1,yn:1,ny:0,nn:2,observed:0.75,kappa:0.5});
});
test('opposite balanced judgments', () => {
  const {p,id} = rate([0,2],[1,3]);
  assert.equal(ot.agreement(p,id).kappa,-1);
});
test('codebook revisions invalidate both sets of reviews', () => {
  const {p} = rate([1],[1]);
  ot.addCode(p,'تازه');
  assert.equal(ot.agreementReport(p).both,0);
});
test('CSV quotes and formula-like prefix', () => {
  const p = ot.empty();
  ot.addDoc(p,'نمونه','=1+2\n"متن"');
  assert.ok(ot.csv(p).includes("'=1+2"));
  assert.ok(ot.csv(p).includes('"""متن"""'));
});
test('reject incorrect theme parent', () => {
  const p = ot.empty();
  const g = ot.addTheme(p,'کل','global');
  assert.throws(()=>ot.addTheme(p,'جزء','base',g.id));
});
