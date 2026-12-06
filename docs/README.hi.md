<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img src="assets/banner-light.svg" alt="Mem-Forever: सब कुछ याद रखता है। शून्य कॉन्टेक्स्ट क्षरण। बिना झंझट सुरक्षा। और मालिक कभी बाहर लॉक नहीं होता।" width="100%">
</picture>

# Mem-Forever · एआई एजेंट्स के लिए स्थायी मेमोरी इंजन

### *सब कुछ याद रखता है। ज़्यादा याद रखने से कभी धीमा या भ्रमित नहीं होता। बिना किसी बोझ के पुख़्ता सुरक्षा। और सबसे अहम बात: मालिक कभी बाहर लॉक नहीं होता।*

[![Stars](https://img.shields.io/github/stars/ilang-ai/Mem-Forever?style=for-the-badge&color=d4a858&labelColor=0b0f1a)](https://github.com/ilang-ai/Mem-Forever/stargazers)
[![Release](https://img.shields.io/badge/release-v3.3.2-d4a858?style=for-the-badge&labelColor=0b0f1a)](https://github.com/ilang-ai/Mem-Forever/releases)
[![Tests](https://img.shields.io/github/actions/workflow/status/ilang-ai/Mem-Forever/tests.yml?branch=main&style=for-the-badge&label=Tests&labelColor=0b0f1a)](https://github.com/ilang-ai/Mem-Forever/actions)
[![Protocol](https://img.shields.io/badge/protocol-iLang_v5.0-1e3a8a?style=for-the-badge&labelColor=0b0f1a)](https://ilang.ai)
[![License](https://img.shields.io/badge/license-MIT-d4a858?style=for-the-badge&labelColor=0b0f1a)](../LICENSE)
[![X](https://img.shields.io/badge/X-@ilanginc-0b0f1a?style=for-the-badge&logo=x&logoColor=d4a858)](https://x.com/ilanginc)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.22865160.svg)](https://doi.org/10.5281/zenodo.22865160)

**[लैंडिंग पेज](https://ilang-ai.github.io/Mem-Forever/)** · **[इस टेम्पलेट से प्राइवेट रिपॉज़िटरी बनाएँ](https://github.com/new?template_name=Mem-Forever&template_owner=ilang-ai)** · **[संपूर्ण इंजीनियरिंग बुक (English)](../README.md)**

[English](../README.md) | [中文](README.zh.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Español](README.es.md) | [Français](README.fr.md) | [Deutsch](README.de.md) | [Português](README.pt.md) | [Русский](README.ru.md) | [العربية](README.ar.md) | **हिन्दी**

</div>

---

> **जैसे ही आप विंडो बंद करते हैं, हर एआई टूल आपको भूल जाता है। बाज़ार के ज़्यादातर "एआई मेमोरी प्लगइन्स" इसे सुधारने के चक्कर में तीन और बड़ी समस्याएँ खड़ी कर देते हैं: पुरानी चैट भर-भर कर मॉडल की समझ गिरा देते हैं, आपकी गोपनीय कुंजियाँ बाहरी क्लाउड पर भेज देते हैं, या एन्क्रिप्शन तिजोरी में डेटा ऐसा बंद करते हैं कि अंत में मालिक खुद ही बाहर लॉक हो जाता है।**
>
> **Mem-Forever (v3.3)** [iLang v5.0](https://ilang.ai) प्रोटोकॉल पर बना Git-नेटिव स्थायी मेमोरी इंजन है। आपकी अपनी एक प्राइवेट Git रिपॉज़िटरी ही आपके एजेंट का पोर्टेबल मस्तिष्क बन जाती है, जो **Claude Code, Codex, Google Antigravity, Cursor, Gemini CLI, GitHub Copilot, Windsurf, Hermes Agent** और यहाँ तक कि **बिना टूल्स वाले साधारण वेब चैट** में भी निर्बाध काम करती है।

---

## Mem-Forever ही क्यों? चार विशिष्ट एल्गोरिदमिक उपलब्धियाँ

### 1. सब कुछ स्थायी रूप से याद रखता है (`K -> T -> C` कोलमोगोरोव जनरेटिव व्युत्पत्ति)
कच्चे चैट लॉग या अधूरे वेक्टर टुकड़े जमा करने के बजाय, Mem-Forever वह **सबसे छोटा प्रोग्राम** सहेजता है जो आपके पूरे कार्य-परिवेश को दोबारा खड़ा कर सकता है:
- **दरवाज़ों और कुंजियों का खाता (`K`, `env/ledger.env`)**: हर सर्वर, API, रिपॉज़िटरी और क्रेडेंशियल एक पंक्ति में दर्ज होता है, साथ में उसकी जाँच कमांड (`verify`) और रिकवरी रास्ता भी रहता है।
- **माइलस्टोन हैंडऑफ़ (`H`, `handoff/CURRENT.md`)**: सेशन ख़त्म होने का इंतज़ार किए बिना हर पड़ाव पूरा होते ही चार स्पष्ट फ़ील्ड (`date | done | next | unverified`) कमिट हो जाते हैं। टर्मिनल क्रैश हो, मॉडल बदले या नया लैपटॉप हो, अगला एजेंट ठीक उसी कदम से काम आगे बढ़ाता है।
- **मूल तर्क और विलोपन विधि (`R`, `soul/` + `memory/` + `log/`)**: आपके मूल शब्द (`log/`, DeepSeek एक्सपोर्ट सहित), पुष्ट कार्यशैली (`::GENE`), निर्णयों के कारण (`::DECIDE`) और सख़्त सीमाएँ (`::BOUNDARY`) सुरक्षित रहती हैं। कोई तथ्य अधूरा होने पर `::EXCLUDE` अटकल लगाने के बजाय प्रमाणित स्थिरांकों से गलत विकल्पों को काटकर सटीक निष्कर्ष निकालता है।

### 2. कितना भी याद रखे, एआई कभी धीमा या भ्रमित नहीं होता (`~400 टोकन` स्थिर शुरुआत + शून्य बासी कॉपी)
वेक्टर मेमोरी और RAG वाले एजेंट समय के साथ कमज़ोर क्यों पड़ जाते हैं? क्योंकि वे हर प्रॉम्प्ट में हज़ारों पुराने टोकन ठूँसते हैं और बदल चुके कोड का पुराना विवरण आज के कोड में मिला देते हैं।
- **लाइव स्थिति की कोई दूसरी कॉपी नहीं ($M \cap \operatorname{live}(S) = \varnothing$)**: Mem-Forever फ़ाइल पथ, फ़ंक्शन व्यवहार या लाइव सर्वर स्थिति को मेमोरी में **कभी कॉपी नहीं करता**। ताज़ा स्थिति सीधे `HEAD` या लाइव जाँच से पढ़ी जाती है; मेमोरी में केवल वही तर्क रहता है जो `HEAD` नहीं बता सकता (कौन सा रास्ता क्यों छोड़ा गया, किसने अनुमति दी, कौन सी चाबी किस सर्वर को खोलती है)। दूसरी कॉपी न होने से पुरानी यादें कभी नए कोड को दूषित नहीं करतीं।
- **O(1) स्टार्टअप और ज़रूरत पड़ने पर लेज़ी लोडिंग**: हर नया सेशन केवल `BRAIN.md` (दस टोकनाइज़र पर वास्तविक माप **लगभग 400 टोकन**) और एक-पंक्ति इंडेक्स (`memory/MEMORY.md`) पढ़कर शुरू होता है। विस्तृत मेमोरी फ़ाइलें (`<= 200` पंक्तियाँ, स्वतः संक्षेपण) और कुंजियाँ (`brain.py unlock`) **तभी लोड होती हैं जब कोई सक्रिय `next` कार्य उनका नाम लेता है**। अपुष्ट अनुमान 30 से 90 दिनों में स्वतः हट जाते हैं। दस साल पुरानी मेमोरी का शुरुआती भार भी पहले दिन जितना ही ~400 टोकन रहता है।

### 3. बिना तनाव के मज़बूत सुरक्षा (तीन-स्तरीय कुंजी सुरक्षा + रिपॉज़िटरी के बाहर मशीन अनुमति)
कोई बाहरी क्लाउड सर्वर नहीं, कोई थर्ड-पार्टी वेक्टर डेटाबेस नहीं, कोई बाहरी Python पैकेज नहीं और शून्य टेलीमेट्री।
- **कुंजियों की तीन अवस्थाएँ (`plain` / `encoded` / `sealed`)**: कुंजी केवल चलते हुए प्रोसेस के भीतर सादे रूप (`plain`) में रहती है; डिस्क पर (`env/keys.env`) यह रिपॉज़िटरी के अपने `env/pepper` से SHA-256 कीस्ट्रीम द्वारा कोडित (`enc1:`) रहती है ताकि `grep`, स्क्रीनशॉट या लॉग पेस्ट में कभी लीक न हो; और बाहरी साझेदारी (`brain.py pair`) के समय ही `age` से सील (`sealed`) होती है। नोट्स में गलती से पेस्ट हुई कुंजी कमिट नहीं रोकती, बल्कि `brain.py ledger harvest` उसे स्वतः खाते में ले जाकर `{{DOOR}}` संदर्भ लगा देता है।
- **रिपॉज़िटरी के बाहर भौतिक मशीन अनुमति (Out-of-Band Machine Grants)**: `brain.py unlock` एजेंट को कुंजी तभी देता है जब सक्रिय `next` कार्य उस दरवाज़े को घोषित दायरे (`scope`) में माँगे **और** इस भौतिक मशीन के लोकल `.git/config` में `brain.grant.<DOOR>` मौजूद हो। चूँकि यह अनुमति रिपॉज़िटरी के बाहर रहती है, इसलिए कोई क्लोन या प्रॉम्प्ट इंजेक्शन इसे चुरा या बदल नहीं सकता। संवेदनशील दरवाज़े (`root`, भुगतान, DNS, डोमेन रजिस्ट्रार) हमेशा मालिक के वन-टाइम कोड (`otp`) की माँग करते हैं।
- **स्रोत प्रमाण और हुक अलगाव**: हर ब्लॉक पर स्रोत (`by: owner_verbatim | owner_confirmed | agent_inferred | imported`) अंकित होता है, जिससे कोई भी एजेंट या बाहरी आयात `::BOUNDARY` को हटाया या कमज़ोर नहीं कर सकता। `pre-push` हुक GitHub और Gitee API से जाँच कर पब्लिक रिपॉज़िटरी पर गलती से पुश होने से रोकता है, और Hermes प्लगइन खाली हुक डायरेक्टरी (`core.hooksPath = engine/no-hooks`) के साथ सुरक्षित इंजन चलाता है।

### 4. सबसे महत्वपूर्ण सिद्धांत: मालिक कभी बाहर लॉक नहीं होता (पूर्ण मालिक संप्रभुता)
रॉस एंडरसन के सुरक्षा नियम के अनुसार, **जो दरवाज़ा अपने असली मालिक के लिए ही न खुले वह सुरक्षा नहीं बल्कि डिज़ाइन की विफलता है**। पारंपरिक एन्क्रिप्टेड तिजोरियाँ और कठोर एआई नियम अक्सर पासफ़्रेज़ भूलने या हार्डवेयर कुंजी खोने पर खुद निर्माता को ही बाहर कर देते हैं।
- **सारे ताले एआई एजेंट के लिए हैं, मालिक के लिए नहीं**: दायरा, मशीन अनुमति, OTP और समीक्षा गेट केवल एजेंट को नियंत्रित करते हैं, आपको कभी नहीं रोकते।
- **बिना पासवर्ड एक सेकंड में सीधी रिकवरी**: केवल अपनी प्राइवेट Git रिपॉज़िटरी और Python 3.10+ की स्टैंडर्ड लाइब्रेरी के साथ `python -X utf8 tools/brain.py ledger decode` चलाते ही आपकी सारी कुंजियाँ तुरंत सादे रूप में मिल जाती हैं। न कोई मास्टर पासवर्ड याद रखना, न बाहरी टूल, न दूसरा डिवाइस, और **रिकवरी पथ में किसी LLM तर्क की रत्ती भर आवश्यकता नहीं**।
- **हर सील पैकेज में मालिक की कुंजी अनिवार्य**: `brain.py pair` से बना हर पैकेज प्राप्तकर्ता के साथ मालिक की पब्लिक कुंजी (`vault/recipients.txt`) को भी स्वतः शामिल करता है, और हर दरवाज़े में बैकअप रास्ता (`recover:`) दर्ज रहता है।
- **शैली पहचान कोई ताला नहीं है**: `brain.py recognize` आपके `log/` के स्वाभाविक शब्दों से आपको बिना पासवर्ड पहचान लेता है (परीक्षण में 12/12 सेशन सफल), पर यह कभी आपकी फ़ाइलों या कुंजियों तक सीधी पहुँच नहीं रोकता।

---

## आर्किटेक्चर तुलना

| मानदंड | Mem-Forever (v3.3) | क्लाउड / वेक्टर मेमोरी (Mem0, Zep) | लोकल SQLite / लॉग प्लगइन्स |
|---|---|---|---|
| **याद रखने की विधि** | कोलमोगोरोव व्युत्पत्ति (`K -> T -> C`) + माइलस्टोन + `::EXCLUDE` विलोपन | अपूर्ण वेक्टर टुकड़े + समानता खोज | कच्चे चैट लॉग / शब्द खोज |
| **1,000 सेशन बाद कॉन्टेक्स्ट भार** | **शुरुआत में स्थिर ~400 टोकन**; ज़रूरत अनुसार लोडिंग | ढेरों पुराने टुकड़े और शोर मॉडल को धीमा करते हैं | इतिहास के साथ बढ़ता बोझ और भ्रम |
| **पुराने कोड से प्रदूषण** | **शून्य** ($M \cap \operatorname{live}(S) = \varnothing$; कोड हमेशा `HEAD` से) | बार-बार (पुराने अंश `HEAD` से टकराते हैं) | बार-बार (पुराने पथ और सेटिंग्स लौटते हैं) |
| **सर्वर और API कुंजी स्मृति** | 3-स्तरीय `env/ledger.env` + मशीन स्तर अनुमति | क्लाउड पर कुंजी रखना बेहद जोखिमपूर्ण | अनुपस्थित या मैनुअल `.env` फ़ाइलें |
| **प्रॉम्प्ट इंजेक्शन से बचाव** | `by:owner_verbatim` प्रमाण + पढ़ने/लिखने का दोहरा गेट | नहीं (इंजेक्टेड टेक्स्ट तथ्य बदल सकता है) | कमज़ोर या अनुपस्थित |
| **मालिक के लॉकआउट का ख़तरा** | **शून्य** (`ledger decode` को केवल रिपो + स्टैंडर्ड Python चाहिए) | सर्वर डाउन होने या API बंद होने पर संपर्क टूटता है | डेटाबेस ख़राब होने या पासफ़्रेज़ भूलने पर स्थायी लॉक |
| **टूल्स के बीच पोर्टेबिलिटी** | फ़ाइल पढ़ने वाला हर IDE/CLI, कनेक्टर या 1 पेस्ट संदेश | हर टूल के लिए अलग SDK और API कुंजी आवश्यक | एक ऐप या बैकग्राउंड डेमन में बँधा |
| **इन्फ्रास्ट्रक्चर और लागत** | **हमेशा निःशुल्क** (1 प्राइवेट GitHub रिपो + 1 `.py` फ़ाइल, MIT) | मासिक शुल्क + एम्बेडिंग व वेक्टर डेटाबेस बिल | बैकग्राउंड प्रोसेस और लोकल DB रखरखाव |

---

## त्वरित शुरुआत

केवल Git और Python 3.10 या उससे नया संस्करण आवश्यक है:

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

**बिना टर्मिनल?** GitHub पर **"Use this template"** -> **Create a new repository** -> **Private** चुनें।

### प्रमुख कमांड्स

```text
python -X utf8 tools/brain.py check               # OKF frontmatter और असुरक्षित कुंजियों की जाँच
python -X utf8 tools/brain.py ledger verify all   # हर दर्ज दरवाज़े के खुलने की लाइव पुष्टि
python -X utf8 tools/brain.py grant --all         # इस मशीन पर सामान्य दरवाज़ों की अनुमति दें (git config)
python -X utf8 tools/brain.py unlock HK           # केवल सक्रिय next कार्य द्वारा माँगे जाने पर कुंजी खोलें
python -X utf8 tools/brain.py ledger decode       # मालिक की सीधी रिकवरी: केवल रिपो से सभी सादी कुंजियाँ दिखाएँ
python -X utf8 tools/brain.py paste               # बिना टूल वाले वेब चैट के लिए एकल संदेश तैयार करें
```

---

## समर्थित टूल्स और iLang उदाहरण

| टूल | स्वतः पढ़ी जाने वाली फ़ाइल | उपयोग विधि |
|---|---|---|
| Claude Code | `CLAUDE.md` | रिपॉज़िटरी खोलें और काम शुरू करें। `brain.py install` ऑटो-मेमोरी जोड़ता है |
| Google Antigravity | `GEMINI.md` / `AGENTS.md` / skill | रिपॉज़िटरी खोलें या `skills/mem-forever/SKILL.md` जोड़ें |
| Codex | `AGENTS.md` | रिपॉज़िटरी खोलें और काम शुरू करें |
| Cursor / Windsurf | `.cursorrules` / `AGENTS.md` | रिपॉज़िटरी खोलें और काम शुरू करें |
| GitHub Copilot | `.github/copilot-instructions.md` | रिपॉज़िटरी खोलें और काम शुरू करें |
| Gemini CLI | `GEMINI.md` | रिपॉज़िटरी खोलें और काम शुरू करें |
| Hermes Agent | मेमोरी प्रोवाइडर प्लगइन | `hermes plugins install mem-forever` और फिर `hermes memory setup` ([hermes/](../hermes/README.md)) |
| वेब चैट्स (ChatGPT / Claude / Gemini) | `BRAIN.md` या `brain.py paste` | कनेक्टर जोड़ें या एक संदेश पेस्ट करें |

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

पूरे प्रोटोकॉल विनिर्देश, गणितीय प्रमाण, दस टोकनाइज़र के माप और 45 कोर परीक्षणों + 49 Hermes प्लगइन जाँचों के लिए अंग्रेज़ी इंजीनियरिंग बुक [README.md](../README.md) देखें।

---

## उद्धरण और लाइसेंस

- उद्धरण: [CITATION.cff](../CITATION.cff) · Zenodo Concept DOI: [10.5281/zenodo.22865160](https://doi.org/10.5281/zenodo.22865160)
- लाइसेंस: MIT

---

<sub>निर्माता: <a href="https://ilang.ai">iLang Protocol</a> (<a href="https://x.com/ilanginc">@ilanginc</a>) · कृत्रिम बुद्धिमत्ता की मूल भाषा</sub>
