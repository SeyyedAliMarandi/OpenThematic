const ot = require('../core');
const p = ot.empty();
ot.addDoc(p, 'مثال', 'ناقشنا حرية التعبير.\nدربارهٔ آزادی بیان گفت‌وگو کردیم.');
const first = ot.addCode(p, 'كِتاب');
console.log(first.name, ot.norm(first.name) === ot.norm('کتاب'));
console.log(p.segments.map(s => s.text));
