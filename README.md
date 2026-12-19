# arabic-economical

Short Arabic. Same meaning. No filler.

AI assistants write Arabic long: ornate openers, repeated restatements, full tashkeel, stretched words, numbers spelled out. This free skill reshapes the reply: short Fusha, answer first, one idea per sentence, digits 0-9 — while negations, numbers, dates, amounts, names, code, commands, paths, URLs, error messages, and quotes stay exactly as they were.

Part of the EveryMind family · [Arabic Skills Hub](https://dagdog16-beep.github.io/arabic-skills-hub/) · Install: `npx skills add dagdog16-beep/arabic-economical`

العربية في الأسفل — قسم عربي كامل بعد القسم الإنجليزي.

## Modes

- **reply** (default): every Arabic reply follows the economical rules.
- **compress**: shrink a context or memory file, keeping every decision, date, number, name, and negation.
- **off**: say «وقف الاقتصاد» or "stop economical" and it stops. A one-off «اختصر» applies to that reply only.

Derja in, short Derja out: write in dialect, get short dialect back — never converted to Fusha, never lengthened.

## What it does

- Cuts filler: «في الحقيقة», «من المهم أن نلاحظ أن», «تجدر الإشارة إلى».
- No tashkeel, except one ambiguous word when meaning requires it.
- No tatweel. Digits 0-9, converted from Arabic-Indic digits.
- Answer first, one idea per sentence, complete lists.
- Preserves verbatim: negations, numbers, dates, amounts, names, code, commands, paths, URLs, error messages, quotes, conditions, exceptions, warnings.

See `examples/before-after.md` for 12 measured pairs. Every count there was produced by `scripts/count_chars.py` (Python `len()`), and you can recount any pair yourself. Nothing is estimated; if a size was not counted, the skill says "not measured" instead of inventing a percentage.

## Install

Copy the whole `arabic-economical` folder into your agent's skills folder (SKILL.md plus the optional `scripts/count_chars.py` counter).

- No API key.
- No server.
- No network.
- The optional counter script is local-only, Python standard library only.

## Honest limits

- This is a writing-shape skill, not a translator and not a summarizer of facts. It shortens wording; it must never drop a fact to do so.
- Brevity has a floor: legal, religious, and quoted text is never altered, so replies containing them stay as long as the quote.
- One ambiguous word may keep minimal tashkeel; fully vocalized text is given only when the user explicitly asks for it (learner/child).
- Derja handling keeps your dialect short; it does not teach or correct dialect, and mixed dialect/Fusha input gets a best-effort short reply.
- Character counts measure characters, not tokens. Token savings depend on the model and tokenizer and are not claimed here.
- The skill depends on the model following instructions. The test cases in `tests/test_cases.md` show expected behaviour; they are not a guarantee for every model.

## License

MIT. Free and open source, like the rest of EveryMind.

---

# arabic-economical — عربية اقتصادية

عربية قصيرة. نفس المعنى. بلا حشو.

مساعدات الذكاء الاصطناعي تكتب العربية طويلة: مقدمات مزخرفة، تكرار، تشكيل كامل، كلمات ممدودة، أرقام مكتوبة حروفا. هذه المهارة المجانية تغير شكل الرد: فصحى قصيرة، الجواب أولا، فكرة واحدة في كل جملة، أرقام 0-9 — مع بقاء النفي والأرقام والتواريخ والمبالغ والأسماء والكود والأوامر والمسارات والروابط ورسائل الخطأ والاقتباسات كما هي تماما.

## الأوضاع

- **رد** (الافتراضي): كل رد عربي يتبع القواعد الاقتصادية.
- **ضغط**: تصغير ملف سياق أو ذاكرة مع حفظ كل قرار وتاريخ ورقم واسم ونفي.
- **إيقاف**: قل «وقف الاقتصاد» أو "stop economical" وتتوقف. «اختصر» لمرة واحدة تطبق على ذلك الرد فقط.

الدارجة تدخل دارجة قصيرة تخرج: اكتب بالدارجة يصلك رد قصير بالدارجة، لا يحول إلى الفصحى ولا يطول.

## ماذا تفعل

- تحذف الحشو: «في الحقيقة»، «من المهم أن نلاحظ أن»، «تجدر الإشارة إلى».
- بلا تشكيل، إلا كلمة واحدة ملتبسة إذا طلب المعنى.
- بلا تطويل. أرقام 0-9، تحول من الأرقام العربية المشرقية.
- الجواب أولا، فكرة واحدة في كل جملة، قوائم كاملة.
- تحفظ حرفيا: النفي، الأرقام، التواريخ، المبالغ، الأسماء، الكود، الأوامر، المسارات، الروابط، رسائل الخطأ، الاقتباسات، الشروط، الاستثناءات، التحذيرات.

في `examples/before-after.md` اثنا عشر مثالا مقاسا. كل عدد أنتجه `scripts/count_chars.py` بعد حروف بايثون `len()`، ويمكنك إعادة العد بنفسك. لا شيء مقدر؛ إذا لم يقس الحجم تقول المهارة «لم يقس» بدل اختراع نسبة.

## التثبيت

انسخ مجلد `arabic-economical` كاملا إلى مجلد مهارات وكيلك (SKILL.md مع سكريبت العد الاختياري `scripts/count_chars.py`).

- بلا مفتاح API.
- بلا خادم.
- بلا شبكة.
- سكريبت العد الاختياري محلي فقط، مكتبة بايثون القياسية فقط.

## حدود صادقة

- مهارة شكل كتابة، ليست مترجما ولا ملخص حقائق. تقصر الصياغة، ولا يجوز أن تحذف حقيقة لتفعل.
- للاختصار حد: النص الديني والقانوني والمقتبس لا يغير أبدا، فالرد الذي يحتويه يبقى بطول الاقتباس.
- كلمة ملتبسة واحدة قد تبقي تشكيلا خفيفا؛ النص المشكول كاملا يعطى فقط إذا طلبه المستخدم صراحة (متعلم/طفل).
- معالجة الدارجة تبقي دارجتك قصيرة؛ لا تعلم الدارجة ولا تصححها، والمدخل المختلط يأخذ ردا قصيرا بأفضل جهد.
- عد الحروف يقيس الحروف لا الرموز. توفير الرموز يتبع النموذج ومقسمه، ولا يدعى هنا.
- المهارة تعتمد على اتباع النموذج للتعليمات. حالات الاختبار في `tests/test_cases.md` تبين السلوك المتوقع؛ ليست ضمانا لكل نموذج.

## الرخصة

MIT. مجانية ومفتوحة المصدر، كبقية EveryMind.

## Pro version — $19

Arabic Economical Pro compresses whole Arabic files and folders: [Gumroad](https://dagdog2.gumroad.com/l/arabic-economical-pro) · [Payhip](https://payhip.com/b/5Bgdt)
