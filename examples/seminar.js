(function(){
const study = {
 fa:['آیا همه فرصت صحبت داشتند؟','وقت پرسش تمام شد.','المقاعد كانت مريحة.','نوبت من نرسید.','نشست در سالن بود.','لم أجد وقتاً للرد.','ساعت جلسه تغییر کرد.','سؤال من بی‌پاسخ ماند.','کتاب معرفی شد.'],
 a:[1,3,5,7], b:[1,3,5]
};
function run(ot,a=study.a,b=study.b){
 const p=ot.empty();
 ot.addDoc(p,'نشست فرضی',study.fa.slice(1).join('\n'));
 const g=ot.addTheme(p,'مشارکت','global');
 const m=ot.addTheme(p,'گفت‌وگو','organizing',g.id);
 const t=ot.addTheme(p,'دسترسی به نوبت','base',m.id);
 const code=ot.addCode(p,'مانع بیان','اشاره به محدودیت زمان یا نوبت',t.id);
 for(const [who,list] of [['A',a],['B',b]]){
  ot.applyCode(p,list.map(i=>p.segments[i-1].id),code.id,who);
  for(const s of p.segments) ot.reviewed(p,s.id,who,true);
 }
 return {agreement:ot.agreement(p,code.id),evidence:ot.themeEvidence(p,g.id).units.map(u=>u.segment.ref),csv:ot.csv(p)};
}
if(typeof module==='object'){
 module.exports={run,study};
 if(require.main===module) console.log(run(require('../core')));
}else window.seminar={run,study};
})();
