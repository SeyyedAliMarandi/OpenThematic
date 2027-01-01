# Whose turn was it? A worked thematic analysis

**Question.** How do seminar participants describe barriers to taking a turn? This teaching exercise uses invented statements. It makes no claim about real participants or language groups.

**Design.** Eight statements, one unit per line, in their original Persian or Arabic. The same codebook is used by two simulated coders. The theme path is participation → discussion → access to a turn. Apply the binary code “barrier to speaking” to a stated time or turn constraint. Exclude logistics and remarks about chairs. Record ambiguous cases before reconciliation.

| ID | English gloss | A | B |
|---|---|---|---|
|1|Question time ran out|1|1|
|2|The chairs were comfortable|0|0|
|3|My turn never came|1|1|
|4|The meeting was in the hall|0|0|
|5|I found no time to respond|1|1|
|6|The meeting time changed|0|0|
|7|My question went unanswered|1|0|
|8|A book was introduced|0|0|

**Audit trail.** Run `node examples/seminar.js` for the source text, evidence references, agreement table and CSV. Compare the output with [the interactive demonstration](https://seyyedalimarandi.github.io/OpenThematic/). Every unit is marked reviewed by both coders. There are three joint positives and four joint negatives. Observed agreement is 7/8. Expected agreement is (4/8 × 3/8) + (4/8 × 5/8) = 1/2. Cohen’s κ = (0.875 − 0.5)/(1 − 0.5) = 0.75.

**Interpretation.** Units 1 and 5 describe time pressure. Unit 3 concerns turn allocation. Unit 7 shows why the opportunity to speak and the experience of being heard require separate definitions. A question can be voiced and still go unanswered. Preserve the initial disagreement. Under a stricter explicit-barrier rule, both coders retain units 1, 3 and 5. The reconciled κ of 1 is a sensitivity check, not an independent reliability estimate. A follow-up study should pilot a separate code for response quality on fresh material.

**Limits.** The library calculates per-code agreement on paired current reviews. Report excluded units and prevalence. Agreement cannot establish conceptual validity. This exercise illustrates codebook-based analysis and does not prescribe agreement testing for all approaches to thematic analysis.

## گزارش فارسی

در هشت عبارت ساختگی، شواهد مشترک به دو مسئله اشاره دارند. عبارت‌های ۱ و ۵ کمبود زمان و عبارت ۳ نرسیدن نوبت را نشان می‌دهند. اختلاف دربارهٔ عبارت ۷ مرز میان «امکان سخن گفتن» و «دریافت پاسخ» را روشن می‌کند. کدگذار اول بی‌پاسخ ماندن را مانع بیان تلقی کرد. کدگذار دوم شاهد صریحی از محدودیت زمان یا نوبت ندید. در بازبینی، عبارت ۷ از تعریف محدود کنار گذاشته شد. کاپای اولیه ۰٫۷۵ است. عدد ۱ پس از رفع اختلاف را نباید به‌جای پایایی مستقل گزارش کرد.

## Citation

Marandi, S. A. (2027). *OpenThematic* [Computer software]. https://github.com/SeyyedAliMarandi/OpenThematic

Record the exact commit used and the date of access. The original engine credits OpenThematic contributors. For the agreement statistic see Cohen, J. (1960). A coefficient of agreement for nominal scales. Educational and Psychological Measurement, 20(1), 37–46. https://doi.org/10.1177/001316446002000104
