const test=require('node:test'),assert=require('node:assert/strict');
const OT=require('../src/core'),A=require('../src/article'),sample=require('../src/article-sample');
function fixture(){
 const p=OT.empty();OT.addDoc(p,'D & "E"','😀 متن فارسی\nنَصّ English');OT.addDoc(p,'Second','مصدر');
 const [s,t,u]=p.segments,q=OT.extractQuote(p,s.id,3,6);
 const x=OT.addCode(p,'A&B'),y=OT.addCode(p,'<Y>');
 OT.toggle(p,q.id,x.id,'A');OT.toggle(p,q.id,x.id,'B');OT.toggle(p,t.id,y.id,'A');OT.toggle(p,u.id,y.id,'B');
 p.notes[q.id]='memo <private>';return p;
}
test('distinct users on one span, Unicode offsets, escaped XML and private defaults',()=>{
 const p=fixture(),xml=A.interchange(p)['project.qde'];
 assert.equal((xml.match(/<Coding /g)||[]).length,4);
 const users=[...xml.matchAll(/startPosition="2" endPosition="5" creatingUser="([^"]+)"/g)].map(m=>m[1]);
 assert.equal(new Set(users).size,2);assert.match(xml,/A&amp;B/);assert.doesNotMatch(xml,/private/);
 assert.match(A.interchange(p,true)['project.qde'],/memo &lt;private&gt;/);
});
test('published evidence indexed without changing project or duplicating passages',()=>{
 const p=sample.create(),before=JSON.stringify(p),rows=A.evidenceIndex(p);
 assert.equal(rows.length,104);assert.equal(new Set(rows.map(r=>r.s.id)).size,94);
 assert.ok(rows.every(r=>r.path.length===3));assert.equal((A.interchange(p)['project.qde'].match(/<Coding /g)||[]).length,104);
 assert.equal(JSON.stringify(p),before);
});
test('nested quotes retain original offsets and separate codes share one selection',()=>{
 const p=fixture(),q=OT.extractQuote(p,p.segments.at(-1).id,0,2);
 for(const c of p.codes)OT.toggle(p,q.id,c.id,'B');
 const xml=A.interchange(p)['project.qde'];
 assert.match(xml,/startPosition="2" endPosition="4"/);assert.equal((xml.match(/<PlainTextSelection /g)||[]).length,5);
 assert.equal((xml.match(/<Coding /g)||[]).length,6);
});
test('reject empty project and keep incomplete evidence paths available',()=>{
 assert.throws(()=>A.qdpx(OT.empty()));assert.ok(A.evidenceIndex(fixture()).every(r=>!r.path.length));
});
test('HTML marks only jointly reviewed conflicts, escapes content and defaults to private memos',()=>{
 const p=fixture(),s=p.segments[1];p.title='<script>unsafe</script>';p.notes[s.id]='internal memo';
 assert.equal(A.reviewData(p).conflicts.length,0);
 for(const who of ['A','B'])OT.reviewed(p,s.id,who,true);
 const h=A.researchReport(p,'fa');
 assert.equal(A.reviewData(p).conflicts.length,1);assert.match(h,/href="#u1"/);assert.doesNotMatch(h,/internal memo|<script>/);assert.match(A.researchReport(p,'en',true),/internal memo/);
});
