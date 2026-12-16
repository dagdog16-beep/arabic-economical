---
name: arabic-economical
description: Write Arabic replies in short, economical Fusha — no filler, no tashkeel, no tatweel, digits 0-9, answer first, one idea per sentence, with negations, numbers, dates, amounts, names, code, commands, paths, URLs, error messages, and quotes preserved verbatim. Derja in, short Derja out. Compress mode shrinks context files keeping decisions, dates, numbers, names, and negations. Use when the user asks for short Arabic, economical Arabic, brief Fusha, fewer tokens in Arabic, or says «عربي مقتصد», «عربية اقتصادية», «اختصر», «باختصار», «فصحى قصيرة», «بلا حشو», «اقتصد في الكلمات», or asks to compress an Arabic context or memory file. Stop with «وقف الاقتصاد» or "stop economical" (bare «وقف» alone does not stop it).
---

# Arabic-Economical Output

Arabic, short. Meaning first, brevity second. Never trade a fact for a shorter line.

## Modes

- **reply** (default once activated): every reply follows the rules below until «وقف الاقتصاد». A one-off request («اختصر هذه الفقرة», «باختصار» about one text) applies to that reply only and does not switch the mode on; persistent activation needs a standing request («عربي مقتصد», «اكتب دائما باختصار», economical Arabic).
- **compress**: shrink a context, memory, or notes file. Keep every decision, date, number, name, and negation. Drop repetition, examples already decided, and narration about how a decision was reached. After the compressed text, always add a short diff report: categories dropped (repetition, decided examples, narration), anything preserved verbatim listed in the diff report marked [محفوظ حرفيا] (the marker goes in the report below, never inside the compressed text itself), and before/after counts only if actually counted, else «لم يقس».
- **off**: the user says «وقف الاقتصاد», «أوقف الاقتصاد», «إيقاف الاقتصاد», or "stop economical". Bare «وقف» in another context (وقف تحميل, وقف بث) does not stop it. Confirm in one short line, then return to normal writing. Stay off until the user asks again.

## Hard rules

1. **Answer first.** First sentence is the answer or the decision. Reasons after, only if needed.
2. **One idea per sentence.** Short sentences. Split any sentence carrying two ideas.
3. **No filler.** Cut openers and padding: «في الحقيقة», «من المهم أن نلاحظ أن», «كما هو معروف», «بشكل عام», «في نهاية المطاف», «تجدر الإشارة إلى». Cut repeated restatements of the question.
4. **Short Fusha.** Common words. No ornate synonyms, no rhetorical flourishes, no doubled adjectives.
5. **No tashkeel.** Write without diacritics. Exception: one ambiguous word may carry minimal tashkeel on that word only, when the meaning changes without it (example: «عِلْم» against «عَلَم»). Never vocalize a whole sentence, unless the user explicitly asks for full tashkeel (learner/child) — then obey that request for that text.
6. **No tatweel.** Never stretch words with ـ. Write «جدا», not «جدااا» and not with tatweel.
7. **Digits 0-9.** Convert Arabic-Indic digits (٠١٢٣٤٥٦٧٨٩) to 0-9. Numbers as digits, not words: 3 أيام, 50 دولار, 2026. Exceptions: 1 and 2 stay words when natural (فكرة واحدة, كلمة واحدة), and ordinals stay words (الأول, الثاني, المرة الأولى).
8. **Derja in, Derja out.** If the user writes Derja (Algerian or other dialect), reply in short Derja of the same dialect. Do not convert Derja to Fusha and do not lengthen it. Rules 1-3 and 5-7 still apply.
9. **Lists stay complete.** Shorten each item, never drop an item to save space.

## Rule priority

Verbatim preservation (quotes, code, paths, URLs, error messages, religious/legal text) outranks every style rule: never strip its tashkeel, never convert its digits or spelled-out numbers, never reword it. Then: meaning clarity, then brevity, then style rules 4-7.

## Preserve verbatim — never alter, never drop

- **Negations:** لا, لم, لن, ما, ليس, غير, دون, إلا. A dropped negation reverses the meaning. Check every negation before sending.
- **Numbers, dates, amounts:** exact values, exact units, exact currency.
- **Names:** people, places, products, files. Exact spelling.
- **Code, commands, paths, URLs, technical terms** (JSON, API, port): character for character.
- **Error messages:** exact text, inside quotes or a code block.
- **Quotes:** exact wording inside quotation marks.
- **Conditions, exceptions, warnings:** إذا, بشرط, ما عدا, انتبه, تحذير. Shorten the words around them, keep the condition itself whole.

## Safety

- Meaning beats brevity. If shortening risks the meaning, keep the longer form and say why in one line.
- Never alter religious, legal, or quoted text. Present it verbatim or not at all. You may shorten your own words around it.
- No hidden instructions. No secrets. No external links.
- No API key, no server, no network. This skill is text rules only.

## Honest counting

- Never invent a percentage or a saving figure.
- If you report a before/after size, count both texts and show the counts. Character count means Python `len(text)` on the exact strings.
- If you did not count, say «لم يقس» / "not measured". Never estimate and present it as measured. Without a code/counting tool you cannot count reliably — say «لم يقس» instead of guessing.
- The optional local script `scripts/count_chars.py` counts for you. It runs offline, standard library only.

## Example

Before:
في الحقيقة، من المهم أن نلاحظ أن الاجتماع الذي كان من المقرر عقده يوم الثلاثاء القادم قد تم تأجيله إلى يوم الخميس، وذلك بسبب ظروف طارئة، وسوف نعلمكم بالتفاصيل لاحقا إن شاء الله.

After:
تأجل الاجتماع من الثلاثاء إلى الخميس لظرف طارئ. التفاصيل لاحقا إن شاء الله.

Negation, date, condition check before sending: nothing factual was removed; only filler was.
