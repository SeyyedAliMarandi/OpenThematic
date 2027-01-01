const ot = require('../core');
const p = ot.empty();
ot.addDoc(p, 'نشست فرضی', 'همه فرصت پرسش داشتند.\nجلسه ساعت ده بود.\nزمان کافی برای پاسخ نبود.\nجلسه در کتابخانه بود.');
const root = ot.addTheme(p, 'مشارکت', 'global');
const group = ot.addTheme(p, 'گفت‌وگو', 'organizing', root.id);
const theme = ot.addTheme(p, 'فرصت بیان', 'base', group.id);
const code = ot.addCode(p, 'زمان بیان', 'اشاره به فرصت پرسیدن یا پاسخ دادن', theme.id);
for (const coder of ['A', 'B']) {
  const selected = coder === 'A' ? [0, 2] : [0];
  ot.applyCode(p, selected.map(i => p.segments[i].id), code.id, coder);
  for (const s of p.segments) ot.reviewed(p, s.id, coder, true);
}
console.log(ot.themeEvidence(p, root.id, 'A').units.map(u => u.segment.text));
console.log(ot.agreement(p, code.id));
