# OpenThematic

[Live workspace](https://seyyedalimarandi.github.io/OpenThematic/) · [Standalone edition](https://seyyedalimarandi.github.io/OpenThematic/OpenThematic.html) · [Browser checks](https://seyyedalimarandi.github.io/OpenThematic/tests/workflow.html)

## 2.3.0-rc.1 · Guided thematic analysis

Design → Method → Sources → Analysis → Review → Writing → Export. Design and method drafts are shared with the manuscript. Use the stage selector on mobile and the project strip on desktop. Save an encrypted file before closing.

طراحی، روش، منابع پژوهش، تحلیل، بازبینی، نگارش و خروجی در یک مسیر قرار دارند. پاسخ‌های طراحی و روش در مقاله هم نمایش داده می‌شوند. برای نگهداری پروژه پیش از خروج پشتیبان رمزدار بگیرید.

Follow the guided actions on the start page. Coverage counts original passages with a code applied directly or to a quotation. Joint review counts only current review marks for both coders. Neither is a reliability score.

Under **Theme network**, search by passage, reference, source, code or theme. Filter by coder or incomplete path and download matching assignments as CSV.

Under **Export**, export text and multi-coder assignments as QDPX. Full source text is included. Memos are opt-in. The codebook is flat. Use evidence CSV for hierarchy and an encrypted backup for the full workspace. Interchange is export-only. Tested for XML parsing, Unicode offsets, repeated spans and reference integrity. External application compatibility still needs independent validation.

در «شبکه مضامین» مسیر هر عبارت تا مضمون فراگیر را جست‌وجو کنید. در «گزارش و خروجی» فایل QDPX شامل متن کامل و کدگذاری هر دو نفر است. یادداشت‌ها اختیاری‌اند. برای حفظ ساختار مضامین، خروجی شواهد و برای ادامه کار، پشتیبان رمزگذاری‌شده بگیرید.

[Open the research workspace](https://seyyedalimarandi.github.io/OpenThematic/) · [العربية](README.ar.md) · [Study and citation](STUDY.md) · [Contribute](CONTRIBUTING.md)

[راهنمای فارسی](README.fa.md) · [Worked examples](examples) · [Roadmap](ROADMAP.md) · [MIT](LICENSE)

## Research workspace · 2.3 release candidate

[Start in your browser](https://seyyedalimarandi.github.io/OpenThematic/) · [Workspace source](workspace/) · [راهنمای فارسی](workspace/README.fa.md) · [Sample provenance](workspace/docs/ARTICLE-SAMPLE.md)

Create a project or load the published article exercise. Trace 94 passages through 104 coding assignments to 63 basic, 10 organizing and 2 global themes. Inspect the evidence, edit codes, compare independent reviews and export a report. Switch between Persian and English in the header. Save an encrypted backup before closing the tab. Cloud and external integrations require the optional local companion.

Run locally from the repository root with Python 3 and Node.js 20+.

```sh
cd workspace
npm test
python3 scripts/build_single.py
python3 -m http.server 8000 --bind 127.0.0.1
```

Open http://127.0.0.1:8000/ or use the generated OpenThematic.html offline. The MIT software license excludes article content. See the [font license](workspace/assets/FONT-LICENSE.txt).

## Standalone library

The root package is a small JavaScript library for researchers coding Persian and Arabic texts. It keeps source passages separate from normalized code labels and lets two coders compare decisions on passages they have both reviewed. It has no package dependencies.

## Used in OpenArticle (پژوه‌نگار)

[OpenArticle](https://seyyedalimarandi.github.io/OpenArticle/) uses this library for three operations in its thematic analysis interface. They compute paired-review agreement (agreementReport), retrieve coded excerpts through the theme hierarchy (themeEvidence), and flag missing definitions, unused codes and coverage gaps (themeDiagnostics). This is a first-party integration maintained by the same project owner. The rest of the application has a separate codebase.

### Public history and verification

1. The [earlier public engine](https://github.com/SeyyedAliMarandi/seyyedalimarandi.github.io/blob/0a4989b1cebbfb632b62bd807279c6391c0e4d15/OpenArticle/core.js) was present in the OpenArticle distribution by 1 January 2027. The standalone repository preserves the original MIT notice and source. This date describes a verifiable snapshot.
2. The [web integration](https://github.com/SeyyedAliMarandi/seyyedalimarandi.github.io/commit/d6f3d499a34c696777a464d441624fa8f20ea1d0) loads a [locally packaged copy](https://github.com/SeyyedAliMarandi/seyyedalimarandi.github.io/blob/d6f3d499a34c696777a464d441624fa8f20ea1d0/OpenArticle/openthematic-dbf1a37.js) of [core.js at dbf1a37](https://github.com/SeyyedAliMarandi/OpenThematic/blob/dbf1a374483bff925cc3873ed0a938abbdaffce7/core.js) with an integrity check. Changes to this repository do not automatically update deployed applications.
3. On startup the adapter compares the three operations on a synthetic sample before switching implementations. The footer displays **OpenThematic · dbf1a37** only after activation. The host retains its existing functions if the adapter cannot load or the compatibility check fails. The adapter sends no research data to GitHub.
4. To reproduce the public calculation, run `node --test` and `node examples/seminar.js`. The latter returns eight paired observations, seven agreements and κ = 0.75. See [the worked study](STUDY.md) for the calculation.

گزارش توافق دو کدگذار، بازیابی شواهد مضمون‌ها و کنترل کیفیت کدگذاری در نسخهٔ وب پژوه‌نگار به این هسته متصل شده‌اند. شناسهٔ نسخه در پایین صفحه پس از موفقیت آزمون سازگاری ظاهر می‌شود. مخزن مستقل است و تغییرات آن پس از بررسی به پژوه‌نگار منتقل می‌شوند.

## Run locally

Use Node.js 24 from the repository root. No install step or API key is required.

```sh
node --test *.test.js
node examples/discussion.js
node examples/labels.js
```

The first example uses four fictional meeting notes. Coder A identifies two comments about opportunities to speak. Coder B identifies only the first. Both review all four passages. The example prints A's evidence and the agreement table.

| Decision | B present | B absent |
| --- | ---: | ---: |
| A present | 1 | 1 |
| A absent | 0 | 2 |

Observed agreement is 3/4. Expected agreement is 1/2, so Cohen’s κ is 0.5. This tiny example illustrates the calculation. It cannot establish the reliability of a real study. The second example compares Arabic and Persian letter forms while retaining the original passages.

## Start a project

```js
const ot = require('./core');
const project = ot.empty();
ot.addDoc(project, 'مثال', 'هر نفر یک پرسش مطرح کرد.');
const code = ot.addCode(project, 'پرسش', 'طرح یک پرسش در جلسه');
const unit = project.segments[0].id;
ot.applyCode(project, [unit], code.id, 'A');
ot.reviewed(project, unit, 'A', true);
console.log(ot.rows(project));
```

## Analysis decisions

- **Units.** addDoc trims lines and skips empty ones. Use addSource with explicit text and ref fields for custom segmentation.
- **Labels.** norm folds selected Arabic letter forms, strips selected marks and treats a zero-width non-joiner as a space. Check whether these distinctions carry meaning in your corpus. This is orthographic matching, not translation.
- **Evidence.** Build global, organizing and base themes in order with addTheme. Attach codes to base themes. themeEvidence returns passages for one coder, including descendants. The researcher interprets the themes.
- **Review.** applyCode adds missing assignments. toggle reverses a decision. Mark each reviewed passage even when no code applies. Recheck agreementReport after edits. Only current reviews by both A and B count. A null κ indicates no paired data or a degenerate denominator.
- **Privacy.** The core works in memory. The caller handles storage. CSV includes source text and notes. Keep exports private and use synthetic examples in public reports.

## Contributing

Run the tests and add a minimal synthetic regression case for any change. Include the expected result and Node version. Do not post transcripts or participant identifiers. See [the development plan](ROADMAP.md).

## Provenance

The [public source snapshot](https://github.com/seyyedalimarandi/seyyedalimarandi.github.io/tree/0a4989b1cebbfb632b62bd807279c6391c0e4d15/OpenArticle) supplies core.js, core.test.js and LICENSE unchanged. This standalone edition adds documentation, examples and regression tests. The MIT notice accompanies the public engine. This repository does not include the full OpenArticle application.
