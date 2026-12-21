# AI Infrastructure Suite

<p align="center">
  <a href="README.md">English</a> ·
  <a href="README.zh-CN.md">简体中文</a> ·
  <a href="README.ja.md">日本語</a> ·
  <a href="README.ko.md">한국어</a> ·
  <a href="README.es.md">Español</a> ·
  <a href="README.pt-BR.md">Português (Brasil)</a> ·
  <a href="README.fr.md">Français</a> ·
  <a href="README.de.md">Deutsch</a> ·
  <strong>العربية</strong>
</p>

<div dir="rtl">

**المُثبِّت الموحّد وطبقة التوافق لبنية ذكاء اصطناعي قابلة للنقل ومحكومة وقابلة للقياس ومحايدة تجاه المزوّدين.**

> هذا المستند ملخص مترجم لملف [README](README.md) الإنجليزي، والنسخة الإنجليزية هي المرجع عند أي اختلاف. آخر مزامنة: 2026-12-21. نرحب بتحسينات المتحدثين الأصليين.

إصدار تجريبي (Beta) · Apache-2.0 · Python 3.11–3.13 · أحدث إصدار: [![ai-infrastructure-suite](https://img.shields.io/pypi/v/ai-infrastructure-suite.svg?label=ai-infrastructure-suite)](https://pypi.org/project/ai-infrastructure-suite/)

## نظرة عامة

`ai-infrastructure-suite` حزمة جامعة خفيفة لمنظومة Linux of AI: أمر واحد يثبّت سبعة مكوّنات مستقلة، وطبقة تشخيص صغيرة تخبرك بما هو مثبّت، وهل الإصدارات متوافقة، وما الذي يحتاج إلى معالجة. **لا تحتوي على أي منطق أعمال للمشاريع السبعة**؛ فهي تثبّتها وتصفها وتشخّصها فقط، ويبقى كل مكوّن قابلًا للتثبيت والاستخدام وحده. وتوفّر أيضًا تقرير الخروج من المزوّد عبر `ai-suite exit-report`.

هذا المشروع جزء من منظومة [Linux of AI](https://github.com/sekacorn/Linux-of-Ai) ويمكن استخدامه وحده. Linux of AI مشروع مستقل مفتوح المصدر، وليس تابعًا لمؤسسة Linux Foundation ولا معتمدًا أو مدعومًا منها.

## الميزات

- نقطة تثبيت واحدة مع حزم إضافية متدرجة (`benchmarking` و`local` و`governance` و`observability` و`full`) ليبقى التثبيت الافتراضي خفيفًا
- نطاقات إصدارات معايَرة على ما هو منشور فعلًا
- `ai-suite doctor` يصنّف كل مكوّن إلى `ok` أو `missing` أو `incompatible` أو `import_error` أو `optional` أو `not_checked` أو `unknown`
- تقرير توافق متدرج: التثبيت والاستيراد وواجهة الأوامر والعقود غير المتصلة والتشغيل الحي تُعرض منفصلة، ولا تُختزل أبدًا في علامة خضراء واحدة
- تقرير الخروج من المزوّد: يقيّم عبر 12 محورًا صعوبة مغادرة مزوّد ما (0 = الأكثر قابلية للنقل، 100 = الأكثر ارتباطًا أو بلا أدلة)، ويوضّح كل صف الفحوص التي أعاد الماسح تشغيلها بنفسه وما بقي مجرد إفادة مُصرَّح بها (attested)
- المجموعة للتشخيص فقط: لا تشغّل نموذجًا أبدًا؛ عمليات الاستعادة يُتحقَّق منها مقابل ملفات تعريف محاكاة حتمية غير متصلة، وليست استعادة حقيقية لدى مزوّد؛ وجودة إعادة التضمين تُقاس بـ **توافق الجوار** (neighborhood agreement) لا بجودة البحث

## التثبيت

</div>

```bash
pip install ai-infrastructure-suite
pip install "ai-infrastructure-suite[full]"
```

<div dir="rtl">

## بدء سريع

</div>

```bash
ai-suite info
ai-suite doctor
ai-suite compatibility
ai-suite exit-report MANIFEST --json
```

<div dir="rtl">

## القيود والحدود

- التكامل الحي بين المكوّنات السبعة لا تختبره هذه الحزمة ولا تدّعيه (`live_runtime` دائمًا `not_checked`).
- التثبيت لا يعني أن المكوّن يعمل؛ طبقة واجهة الأوامر تقرأ البيانات الوصفية فقط ولا تنفّذ شيئًا.
- فحوص الاستيراد تنفّذ شيفرة الاستيراد في حزم خارجية؛ استخدم `--no-imports` إن لم يكن ذلك مقبولًا.
- لا تحقق من السلامة يتجاوز ما يفعله pip (لا توقيعات ولا بصمات مثبّتة)، ولا تدقّق المجموعة أمان المكوّنات.
- `ai-suite` يشخّص ولا يصلح. تقرير الخروج ليس استشارة قانونية.

## الأمان

لم يُنشر أي تنبيه أمني حتى الآن.

للإبلاغ عن ثغرة، استخدم **Report a vulnerability** في تبويب Security (الإبلاغ الخاص عن الثغرات في GitHub)، ولا تفتح issue علنيًا. راجع [SECURITY.md](SECURITY.md).

## التوثيق الكامل (بالإنجليزية)

تجد الأوامر والإعدادات وواجهة البرمجة والقائمة الكاملة للقيود في ملف [README](README.md) الإنجليزي.

## الترخيص

يُوزَّع المشروع بموجب [Apache License 2.0](LICENSE).

</div>
