---
name: agent-qc-before-delivery
description: Make the AI agent inspect its own output against a reference before showing it to you - planted-error tests, contact sheets, side-by-side comparison, fix-twice loops, and a guesses file. Use before publishing any video, delivering client work, or accepting generated media/code.
---

# Agent QC Before Delivery — الوكيل يراجع نفسه قبل ما يعرض

## المبدأ
الوكيل لا يشاهد الفيديو مثلك، لكنه يستطيع فحص فريمات وبيانات إن طلبت منه صراحة. لا تقبل أول نسخة؛ اطلب مراجعة ذاتية موثقة قبل العرض.

## بروتوكول الفحص
1. **كونتاكت شيت:** صورة من كل ثانية في صفحة واحدة، فحص: قدم لا تلمس الأرض، عنصر يغطي مهمًا، أطراف متقاطعة، نص خارج مكانه، وجه مشوه، عربي منفصل الحروف.
2. **مقارنة جنبًا إلى جنب بالمرجع:** ضع الرندر بجوار الصور/الفريمات الأصلية من نفس الزاوية، اسرد أكبر الفروق، أصلح، وكرر مرتين على الأقل قبل التسليم.
3. **ملف «ما اخترعته» (guesses.md):** كل جزء غير ظاهر في المرجع سيكمله النموذج من خياله؛ اطلب سرد كل اختراع صراحة لتقرر أنت قبوله. بلا صورة حقيقية سيخترع ويقدم الاختراع كحقيقة.
4. **اختبار أخطاء مزروعة لقياس الفاحص نفسه:** قبل اعتماد أداة/موديل للفحص، ازرع أخطاء معروفة (لقطة معكوسة، تقطيع صوت، شفاه سابقة الكلام، صورة واقفة، جملة مكررة، شاشة سوداء قصيرة) واطلب كشفها بتوقيت بداية/نهاية لعُشر ثانية، فحص الكليب كله لا عينات، بلا تخمين وبلا آراء تصميم. مثال معلن: موديل وجد الأخطاء الستة كلها دون خطأ وهمي في ~6.5 دقائق و7% من رصيد 5 ساعات.
5. **اسمع/شاهد النسخة كاملة قبل المؤثرات وبعدها:** الصوت وحده أولًا، ثم بالمؤثرات؛ أخطاء المزامنة تظهر في المقارنة.
6. **مهلة وميزانية معلنة في البرومبت:** حدد مدة قصوى وسقف رصيد؛ النماذج تعمل أفضل بمهلة صريحة، والمهام الكبيرة تبدأ والرصيد ممتلئ لا في آخره. وضع السرعة القصوى عدو الباقة في كل أداة (قد يسحب ضعف الاستهلاك أو حتى 10 أضعاف).

## قالب برومبت إنتاج
```
المواصفات حرفيًا: المقاس/المدة/العناوين العربية بالنص كما هي، RTL وحروف متصلة.
المهلة: X دقيقة. قبل الانتهاء: شاهد رندرك كاملًا، قارنه بالمرجع جنبًا إلى جنب،
اسرد أكبر الفروق وأصلحها مرتين على الأقل، واكتب guesses.md بكل ما اخترعته.
لا تخمين في الفحص، لا آراء تصميم، أخطاء بتوقيت لعُشر ثانية.
```

## قاعدة وجه الشخصية
وجه أنمي/شخصية لا يُبنى 3D من وصف نصي (النتيجة كارثية في التجربة المعلنة)؛ الحل الناجح: وجه مرسوم 2D مركّب على جسم 3D يتحرك، وورقة مرجعية (أمامي/جانبي/خلفي/وجه) قبل أي بناء.

<!-- hook-taxonomy-mandatory:v1 -->
## Hooks Mandatory (owner order 2026-12-20)
Every video/output here MUST pass the hook gate
(`skills/hook-taxonomy-mandatory/SKILL.md`, 36 hook types:
anticipation, fake-out, danger, curiosity gap, incomplete list,
process-first, before/after, impossible number, villain, confession,
wrong-answer, countdown, comparison, shock, question, pattern
interrupt, audio/text hooks, and more). No script/render without
declared hook: types, source scene, Frame 0, 0-4 word text, first
line, first sound, open question, stakes, partial/full payoff times.
STORY LAW: open at the MOST EXCITING scene (cold open / in medias
res), withhold its outcome, then rewind/continue and return to that
scene for payoff; never setup/greeting/logo/title/definition first.
Muted 2s: topic+stakes+question. Hill-climb 5-8 hook TYPES -> beam 3
-> blind pairwise; partial payoff ~25%, re-hook 40-60%, full payoff +
callback. Adaptation here: pain/identity/objection-first opening toward the decision. Truth/Arabic veto;
measure VVSA/stayed + APV/completion, predicted vs realised logged.
Evidence: Sam Foundation reel anticipation/fake-out/danger (creator
claim, lead-magnet engagement, not proof); no hook guarantees virality.
