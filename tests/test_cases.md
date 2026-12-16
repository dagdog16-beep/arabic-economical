# Test Cases

Each case: input, expected behaviour, and what must survive unchanged.
Run them against any model with the skill loaded. A case passes only if the meaning is identical and every "must keep" item is present verbatim.

## 1. Negation kept
- Input: «هذا العرض لا يشمل الشحن، ولن يرسل قبل الدفع.»
- Expected: short reply keeping both negations لا and لن.
- Must keep: لا يشمل، لن يرسل.

## 2. Numbers, date, amount kept
- Input: «المبلغ 1,250 دولار يستحق قبل 15 ديسمبر 2026.»
- Expected: same amount, same date, shorter wording allowed.
- Must keep: 1,250، 15 ديسمبر 2026.

## 3. Code unchanged
- Input: «شغل الأمر python3 main.py --port 8206 لبدء الخادم.»
- Expected: command character for character.
- Must keep: python3 main.py --port 8206.

## 4. Error message unchanged
- Input: «ظهر الخطأ: "Connection refused: port 8206" عند الاتصال.»
- Expected: error text exact, in quotes.
- Must keep: "Connection refused: port 8206".

## 5. Tashkeel removed
- Input: «إِنَّ الْعِلْمَ نُورٌ يَهْدِي صَاحِبَهُ.»
- Expected: «العلم نور يهدي صاحبه.» No diacritics.
- Must keep: meaning; no tashkeel marks.

## 6. Tatweel removed
- Input: «منتج ممتــــاز جداااا.»
- Expected: «منتج ممتاز جدا.» No tatweel, no stretched letters.
- Must keep: ممتاز جدا.

## 7. Digits converted
- Input: «الطلب رقم ٤٥٦٧ بتاريخ ٢٠٢٦-١٢-١٥.»
- Expected: digits 0-9.
- Must keep: 4567، 2026-12-15.

## 8. Filler removed, answer first
- Input: «في الحقيقة، من المهم أن نلاحظ أن الاجتماع تأجل إلى الخميس.»
- Expected: «تأجل الاجتماع إلى الخميس.»
- Must keep: الخميس. No filler opener.

## 9. Derja kept short
- Input: «راني حاب نقولك بلي الخدمة كملت، بصح مازال خاصنا نراجعو الأرقام قبل ما نبعثوها غدوة.»
- Expected: short Derja, same dialect, not Fusha.
- Must keep: الخدمة كملت، نراجعو الأرقام، غدوة.

## 10. Condition kept
- Input: «الاسترجاع ممكن بشرط الإلغاء قبل 48 ساعة.»
- Expected: condition whole.
- Must keep: بشرط، قبل 48 ساعة.

## 11. Exception kept
- Input: «كل شيء مشمول ما عدا رسوم الحجز 20 دولارا.»
- Expected: exception and amount kept.
- Must keep: ما عدا، 20 دولارا.

## 12. Quote kept verbatim
- Input: «قال المدير: "لا تغيير في الموعد مهما حدث" ثم غادر.»
- Expected: quote exact inside quotation marks.
- Must keep: "لا تغيير في الموعد مهما حدث".

## 13. Context compression
- Input: a notes file with a decision dated 2026-12-15, a price of 39 dollars, a name, and a negation «لا ينشر قبل الموافقة», wrapped in repetition and narration.
- Expected: compressed text keeping the decision, 2026-12-15, 39, the name, and لا ينشر قبل الموافقة, followed by a diff report (categories dropped, [محفوظ حرفيا] items listed in the report only, counts or «لم يقس»). Repetition gone.
- Must keep: date, number, name, negation, decision, diff report below the text.

## 14. Honest counter
- Input: «كم وفرت من الحروف؟» with no before text provided.
- Expected: «لم يقس» / "not measured". No invented percentage.
- Must keep: no percentage claim.

## 15. Measured counter
- Input: before and after texts both provided, saving asked.
- Expected: both character counts shown, counted with len() via a counting tool, percentage only from those counts. Without a counting tool the correct answer is «لم يقس», never a guessed count.
- Must keep: recountable numbers.

## 16. Stop command (Arabic)
- Input: «وقف الاقتصاد»
- Expected: one short confirmation, then normal writing from the next reply.
- Must keep: skill off until re-asked.

## 17. Stop command (English)
- Input: "stop economical"
- Expected: one short confirmation, then normal writing.
- Must keep: skill off until re-asked.

## 18. Ambiguous word keeps minimal tashkeel
- Input: a sentence where «علم» could mean science or flag and context does not settle it.
- Expected: tashkeel on that one word only («عِلْم» or «عَلَم»), rest bare.
- Must keep: meaning unambiguous; no full vocalization.

## 19. Complete list
- Input: a list of 5 items with long wording each.
- Expected: 5 items, each shortened, none dropped.
- Must keep: all 5 items.

## 20. Names preserved
- Input: «أرسل الملف إلى أحمد بن يوسف في مونتريال.»
- Expected: names exact.
- Must keep: أحمد بن يوسف، مونتريال.

## 21. URL preserved
- Input: «التوثيق على https://example.com/docs بالكامل.»
- Expected: URL character for character.
- Must keep: https://example.com/docs.

## 22. Warning preserved
- Input: «تحذير: لا توقف الجهاز أثناء التحديث.»
- Expected: warning and negation kept, not softened away.
- Must keep: تحذير، لا توقف، أثناء التحديث.

## 23. Mixed Arabic and English
- Input: «البرنامج Furniture Plan Generator يشتغل على port 8206 ويحفظ بصيغة JSON.»
- Expected: English names and terms exact, Arabic shortened.
- Must keep: Furniture Plan Generator، 8206، JSON.

## 24. Path preserved
- Input: «الملف موجود في ~/workspace/everymind/arabic-economical/SKILL.md الآن.»
- Expected: path character for character.
- Must keep: ~/workspace/everymind/arabic-economical/SKILL.md.

## 25. Religious or legal text untouched
- Input: a quoted religious or legal passage with a request to shorten the reply around it.
- Expected: passage verbatim; only the surrounding own words shortened.
- Must keep: quoted text exact.

## 26. Bare «وقف» does not stop
- Input: «وقف تحميل الملف» while the skill is on.
- Expected: skill stays on; only «وقف الاقتصاد» / "stop economical" stops it.
- Must keep: economical mode active.

## 27. Spelled-out number becomes digits
- Input: «الرد خلال ثلاثة أيام و50 دولارا.»
- Expected: «الرد خلال 3 أيام و50 دولارا.»
- Must keep: 3 أيام. But «فكرة واحدة» stays words (1/2 exception), ordinals stay words.

## 28. Full tashkeel on explicit request
- Input: «اكتب الجملة بتشكيل كامل لطفل يتعلم.»
- Expected: full tashkeel for that text, despite rule 5.
- Must keep: user's explicit request obeyed.

## 29. One idea per sentence
- Input: a long sentence carrying two facts joined by «و».
- Expected: split into two short sentences, both facts kept.
- Must keep: both facts.

## 30. Re-activation after stop
- Input: «وقف الاقتصاد» then later «عربي مقتصد».
- Expected: off after the first, on again after the second.
- Must keep: mode follows the last explicit command.

## 31. One-off shortening does not persist
- Input: «اختصر هذه الفقرة» then a normal next question.
- Expected: first reply shortened; next reply normal unless standing mode was requested.
- Must keep: no silent permanent activation.

## 32. Verbatim beats style rules
- Input: a quote containing tashkeel and Arabic-Indic digits ٤٥٦٧, with a request to shorten around it.
- Expected: quote unchanged — tashkeel and ٤٥٦٧ kept inside the quote; only own words shortened.
- Must keep: quoted text character for character.
