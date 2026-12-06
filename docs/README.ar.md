<div dir="rtl">

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img src="assets/banner-light.svg" alt="Mem-Forever: يتذكر كل شيء، بلا تدهور في السياق، أمان سلس بلا تعقيد، والمالك لا يُحبس خارج نظامه أبداً." width="100%">
</picture>

# Mem-Forever · ذاكرة دائمة لوكلاء الذكاء الاصطناعي

### *يتذكر كل شيء. لا يفقد ذكاءه مهما تراكمت الذكريات. أمان سلس بلا عناء. والأهم من ذلك كله: المالك لا يُغلق عليه الباب من الخارج أبداً.*

[![Stars](https://img.shields.io/github/stars/ilang-ai/Mem-Forever?style=for-the-badge&color=d4a858&labelColor=0b0f1a)](https://github.com/ilang-ai/Mem-Forever/stargazers)
[![Release](https://img.shields.io/badge/release-v3.3.2-d4a858?style=for-the-badge&labelColor=0b0f1a)](https://github.com/ilang-ai/Mem-Forever/releases)
[![Tests](https://img.shields.io/github/actions/workflow/status/ilang-ai/Mem-Forever/tests.yml?branch=main&style=for-the-badge&label=Tests&labelColor=0b0f1a)](https://github.com/ilang-ai/Mem-Forever/actions)
[![Protocol](https://img.shields.io/badge/protocol-iLang_v5.0-1e3a8a?style=for-the-badge&labelColor=0b0f1a)](https://ilang.ai)
[![License](https://img.shields.io/badge/license-MIT-d4a858?style=for-the-badge&labelColor=0b0f1a)](../LICENSE)
[![X](https://img.shields.io/badge/X-@ilanginc-0b0f1a?style=for-the-badge&logo=x&logoColor=d4a858)](https://x.com/ilanginc)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.22865160.svg)](https://doi.org/10.5281/zenodo.22865160)

**[الصفحة الرسمية](https://ilang-ai.github.io/Mem-Forever/)** · **[استخدم هذا القالب (مستودع خاص)](https://github.com/new?template_name=Mem-Forever&template_owner=ilang-ai)** · **[الكتاب الهندسي الكامل (English)](../README.md)**

[English](../README.md) | [中文](README.zh.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Español](README.es.md) | [Français](README.fr.md) | [Deutsch](README.de.md) | [Português](README.pt.md) | [Русский](README.ru.md) | **العربية** | [हिन्दी](README.hi.md)

</div>

---

> **كل أداة ذكاء اصطناعي تنساك فور إغلاق النافذة. معظم إضافات "ذاكرة الذكاء الاصطناعي" تحاول حل ذلك فتخلق ثلاث مشكلات أخطر: تحشو السياق بسجلات قديمة حتى يتبلد النموذج، أو ترفع مفاتيحك السرية إلى سحابات خارجية، أو تحبس بياناتك داخل خزائن مشفرة تنتهي بحجب المالك نفسه عن أجهزته.**
>
> **Mem-Forever (v3.3)** هو محرك ذاكرة دائمة مبني مباشرة على Git ووفق بروتوكول [iLang v5.0](https://ilang.ai). مستودع Git خاص واحد يعمل كعقل متنقل لوكيلك عبر **Claude Code و Codex و Google Antigravity و Cursor و Gemini CLI و GitHub Copilot و Windsurf و Hermes Agent**، وحتى داخل **محادثات الويب الخالية تماماً من الأدوات**.

---

## لماذا Mem-Forever؟ أربعة ابتكارات خوارزمية حاسمة

### 1. يتذكر كل شيء بصورة دائمة (الاشتقاق التوليدي لكولموغوروف `K -> T -> C`)
بدلاً من تكديس سجلات الدردشة الخام أو التضمينات المتجهة القابلة للفقد، يحفظ Mem-Forever **أقصر برنامج قادر على إعادة بناء بيئة عملك بالكامل**:
- **سجل الأبواب والمفاتيح (`K`, `env/ledger.env`)**: كل خادم وواجهة API ومستودع ومفتاح يمثله سطر واحد يتضمن أمر تحقق تنفيذي (`verify`) ومسار استرداد واضح.
- **تسليم المهام عند كل محطة (`H`, `handoff/CURRENT.md`)**: أربعة حقول حتمية (`date | done | next | unverified`) تُحفظ فوراً عند إنجاز كل محطة عمل دون انتظار نهاية الجلسة. عند انهيار الطرفية أو تبديل النموذج أو الانتقال إلى حاسوب جديد، يكمل الوكيل التالي من نفس الخطوة بدقة.
- **الاستدلال غير القابل للاختزال والإقصاء الحتمي (`R`, `soul/` + `memory/` + `log/`)**: يحفظ عباراتك الحرفية (`log/` مع دعم استيراد أرشيف DeepSeek)، وسمات أسلوبك المؤكدة (`::GENE`)، وأسباب قراراتك (`::DECIDE`)، والحدود الصارمة (`::BOUNDARY`). وعند غياب معلومة ما، يغلق `::EXCLUDE` الفجوة عبر **الإقصاء الحتمي** بالاعتماد على الثوابت الموثقة بدلاً من التخمين.

### 2. لا يفقد ذكاءه أبداً مهما كثرت الذكريات (بدء ثابت عند `~400 رمز` + صفر نسخ قديمة ملوثة)
لماذا تتراجع دقة أنظمة RAG وقواعد المتجهات مع مرور الوقت؟ لأنها تحقن آلاف الرموز القديمة في كل طلب وتحتفظ بأوصاف متقادمة لشيفرات تغيرت بالفعل.
- **الفصل الصارم عن الحالة الحية ($M \cap \operatorname{live}(S) = \varnothing$)**: لا ينسخ Mem-Forever أبداً مسارات الملفات أو سلوك الدوال أو حالة الخوادم الحية داخل الذاكرة. الحالة الحية تُقرأ مباشرة من `HEAD` أو عبر فحص مباشر، بينما تحتفظ الذاكرة فقط بما لا يستطيع `HEAD` إخبارك به (لماذا رُفض خيار معين، ومن اعتمد القرار، وأي مفتاح يفتح الباب). بلا نسخ مكررة، لا تتلوث الشيفرة الجديدة بذكريات قديمة.
- **تكلفة بدء ثابتة O(1) وتحميل كسول عند الطلب**: تبدأ كل جلسة بقراءة `BRAIN.md` (**نحو 400 رمز** وفق قياس فعلي على عشرة مجزئات) وفهرس من سطر واحد لكل ملف (`memory/MEMORY.md`). لا تدخل ملفات المواضيع أو المفاتيح (`brain.py unlock`) إلى السياق **إلا عندما تسميها مهمة نشطة في `next`**. تتلاشى الاستنتاجات المؤقتة خلال 30 إلى 90 يوماً، وتظل تكلفة التشغيل بعد عشر سنوات مطابقة لليوم الأول.

### 3. أمان كامل بلا تعقيد (ثلاث حالات للأسرار + تصاريح محلية خارج المستودع)
بلا خوادم سحابية، وبلا قواعد متجهات خارجية، وبلا حزم Python إضافية، وصفر تتبع عن بعد.
- **ثلاث حالات لكل قيمة سرية (`plain` / `encoded` / `sealed`)**: لا يكون المفتاح نصاً صريحاً (`plain`) إلا داخل العملية الجارية؛ وفي وضع السكون (`env/keys.env`) يُرمَّز بتدفق SHA-256 مع ملف `env/pepper` الخاص بالمستودع (`enc1:`) لمنع التسرب عبر `grep` أو لقطات الشاشة أو السجلات؛ ولا يُشفَّر بأداة `age` (`sealed`) إلا عند الإقران الخارجي (`brain.py pair`). وإذا لُصق مفتاح بالخطأ في الملاحظات، تجمعه أداة `brain.py ledger harvest` تلقائياً وتستبدله بمرجع آمن `{{DOOR}}`.
- **تصاريح الأجهزة الفيزيائية خارج المستودع (Out-of-Band Machine Grants)**: لا تسلّم `brain.py unlock` أي مفتاح للوكيل إلا إذا طلبته مهمة نشطة في `next` ضمن النطاق المعلن، **واحتوى ملف `.git/config` المحلي لهذا الجهاز الفيزيائي تحديداً على تصريح `brain.grant.<DOOR>`**. ولأن التصريح محفوظ خارج ملفات المستودع، لا يستطيع أي استنساخ أو حقن أوامر تزويره أو نقله. أما الأبواب الحساسة (`root`، الدفع، DNS، مسجل النطاقات) فتتطلب دائماً رمزاً لمرة واحدة (`otp`) من المالك.
- **توثيق المصدر وعزل الخطافات**: يحمل كل مقطع مصدره (`by: owner_verbatim | owner_confirmed | agent_inferred | imported`)، فلا يستطيع أي وكيل أو ملف مستورد تعديل أو حذف حد `::BOUNDARY`. كما يمنع خطاف `pre-push` الدفع بالخطأ إلى مستودع عام عبر واجهات GitHub و Gitee، ويعمل ملحق Hermes بمحرك مثبت ومسار خطافات فارغ (`core.hooksPath = engine/no-hooks`).

### 4. المبدأ الأهم: المالك لا يُغلق عليه الباب من الخارج أبداً (السيادة المطلقة للمالك)
وفق قاعدة روس أندرسون الأمنية، **الباب الذي يعجز صاحبه الشرعي عن فتحه هو عيب تصميمي وليس أماناً**. الخزائن المشفرة التقليدية وحواجز الذكاء الاصطناعي الصارمة كثيراً ما تحبس صاحبها نفسه عند نسيان عبارة مرور أو تعطل مفتاح مادي.
- **كل البوابات تقيّد الوكيل وحده، ولا تقيّد المالك أبداً**: النطاقات وتصاريح الأجهزة ورموز OTP ومراجعات الكتابة تضبط الذكاء الاصطناعي وحده دون إعاقتك.
- **استرداد فوري في ثانية واحدة بلا كلمة مرور**: بمجرد امتلاكك لمستودع Git الخاص بك والمكتبة القياسية للغة Python 3.10+، يطبع الأمر `python -X utf8 tools/brain.py ledger decode` جميع مفاتيحك الصريحة فوراً، دون كلمات مرور للحفظ أو أدوات خارجية أو أجهزة ثانية، **ودون أي تدخل من نماذج اللغة في مسار الاسترداد**.
- **تضمين إلزامي لمفتاح المالك ومسارات إنقاذ موثقة**: تشفّر كل حزمة `brain.py pair` تلقائياً لمفتاح المالك العام (`vault/recipients.txt`) إلى جانب المستلم، ويوثق كل سطر مسار استعادة بديل (`recover:`).
- **التعرف على بصمة الأسلوب ليس قفلاً**: تتعرف `brain.py recognize` على المالك من مفرداته الأصيلة في `log/` (`r >= 0.30`، نجاح 12/12 جلسة في الاختبارات) بلا كلمات سر، ولا تحجب أبداً وصول المالك المباشر إلى ملفات Markdown النصية.

---

## مقارنة معمارية

| المعيار | Mem-Forever (v3.3) | ذاكرة سحابية / متجهة (Mem0, Zep) | إضافات SQLite / السجلات المحلية |
|---|---|---|---|
| **آلية التذكر** | اشتقاق كولموغوروف (`K -> T -> C`) + محطات + إقصاء `::EXCLUDE` | تقطيع متجهي فاقد + بحث تشابه | تكديس محادثات خام / بحث نصي |
| **تكلفة السياق بعد 1000 جلسة** | **ثابتة عند ~400 رمز** عند البدء؛ تحميل عند الطلب | تضخم المقاطع المحقونة وتشويش الاستدلال | تنمو خطياً وتُضعف دقة النموذج |
| **التلوث بالشيفرات القديمة** | **صفر** ($M \cap \operatorname{live}(S) = \varnothing$؛ الشيفرة من `HEAD`) | متكرر (مقاطع قديمة تناقض `HEAD`) | متكرر (بقاء مسارات وإعدادات ملغاة) |
| **ذاكرة الخوادم والمفاتيح** | سجل `env/ledger.env` ثلاثي الحالات + تصريح محلي للجهاز | مخاطرة عالية عند رفع الأسرار للسحابة | غائبة أو ملفات `.env` يدوية |
| **الحماية من حقن الأوامر** | توثيق `by:owner_verbatim` + بوابة قراءة وكتابة مزدوجة | منعدمة (النص المحقون يطمس الحقائق) | ضعيفة أو غائبة |
| **خطر حجب المالك نفسه** | **صفر** (`ledger decode` يحتاج المستودع + Python القياسية فقط) | انقطاع الخدمة أو إيقاف مفتاح الواجهة | تلف القاعدة أو ضياع عبارة التشفير |
| **الانتقال بين الأدوات** | أي بيئة تقرأ الملفات أو موصلات أو رسالة واحدة ملصقة | تتطلب حزمة SDK ومفتاح API لكل أداة | محصورة في تطبيق واحد أو خدمة خلفية |
| **البنية والتكلفة** | **مجاني للأبد** (مستودع GitHub خاص واحد + ملف `.py` واحد، MIT) | اشتراك شهري + فواتير التضمين والمتجهات | خدمة خلفية دائمة وصيانة قاعدة محلية |

---

## البدء السريع

يتطلب Git و Python 3.10 أو أحدث فقط:

<div dir="ltr">

```powershell
# PowerShell (Windows)
git clone --depth 1 https://github.com/ilang-ai/Mem-Forever.git brain
Set-Location brain
Remove-Item -Recurse -Force .git
git init -q -b main
python -X utf8 tools/brain.py init .
python -X utf8 tools/brain.py check
git add -A
git commit -q -m "init: brain from the Mem-Forever template"
```

```bash
# bash (macOS / Linux)
git clone --depth 1 https://github.com/ilang-ai/Mem-Forever.git brain \
 && cd brain && rm -rf .git && git init -q -b main \
 && python3 -X utf8 tools/brain.py init . && python3 -X utf8 tools/brain.py check \
 && git add -A && git commit -q -m "init: brain from the Mem-Forever template"
```

```text
python -X utf8 tools/brain.py check               # Check OKF frontmatter and unharvested secrets
python -X utf8 tools/brain.py ledger verify all   # Verify every registered door still opens
python -X utf8 tools/brain.py grant --all         # Grant standing doors on this physical machine
python -X utf8 tools/brain.py unlock HK           # Unlock door only when named in active next item
python -X utf8 tools/brain.py ledger decode       # Owner instant recovery: print all plain keys from repo alone
python -X utf8 tools/brain.py paste               # Build single-message bundle for tool-less web chats
```

</div>

**بدون طرفية؟** اضغط على **"Use this template"** ثم **Create a new repository** واختر **Private** على GitHub.

---

## أمثلة تصريحات iLang

<div dir="ltr">

```ilang
::STATE{@OWNER, kind:person, role:fullstack_dev, alias:the I in this chat}
::GENE{style|conf:confirmed|scope:global}
T:conclusions_first
T:minimal_output|when:simple
A:verbose_without_signal⇒waste
::FACT{key:preferred_stack|value:react, node|conf:confirmed}
```

```ilang
::STATE{@TASK, name:ship v1.2, repo:my-app, branch:main, owner:@OWNER}
::PROGRESS{date:2026-11-05|done:§1 tests green|next:tag and release|unverified:docs build}
::BOUNDARY{never:force-push main|scope:project}
```

</div>

يدعم تلقائياً **Claude Code** (`CLAUDE.md`)، و**Google Antigravity** (`GEMINI.md` / `AGENTS.md`)، و**Codex** (`AGENTS.md`)، و**Cursor / Windsurf** (`.cursorrules`)، و**GitHub Copilot** (`.github/copilot-instructions.md`)، و**Gemini CLI** (`GEMINI.md`)، و**Hermes Agent**، وجميع محادثات الويب. للاطلاع على المواصفات الكاملة والبراهين الرياضية ونتائج 45 اختباراً أساسياً و49 اختباراً لملحق Hermes، راجع الكتاب الهندسي باللغة الإنجليزية [README.md](../README.md).

---

## الاستشهاد والترخيص

- الاستشهاد العلمي: [CITATION.cff](../CITATION.cff) · معرف Zenodo الدائم: [10.5281/zenodo.22865160](https://doi.org/10.5281/zenodo.22865160)
- الترخيص: MIT

---

<sub>طُوِّر بواسطة <a href="https://ilang.ai">iLang Protocol</a> (<a href="https://x.com/ilanginc">@ilanginc</a>) · اللغة الأصلية للذكاء الاصطناعي</sub>

</div>
