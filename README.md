# OpenThematic

[Interactive demo](https://seyyedalimarandi.github.io/OpenThematic/) · [العربية](README.ar.md) · [Study and citation](STUDY.md) · [Contribute](CONTRIBUTING.md)

[راهنمای فارسی](README.fa.md) · [Worked examples](examples) · [Roadmap](ROADMAP.md) · [MIT](LICENSE)

OpenThematic is a small JavaScript library for researchers coding Persian and Arabic texts. It keeps source passages separate from normalized code labels and lets two coders compare decisions on passages they have both reviewed. It has no package dependencies.

## Run locally

Use Node.js 24 from the repository root. No install step or API key is required.

```sh
node --test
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
