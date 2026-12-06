<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img src="assets/banner-light.svg" alt="Mem-Forever: Помнит всё. Нулевая деградация контекста. Безопасность без трения. Владелец никогда не останется за запертой дверью." width="100%">
</picture>

# Mem-Forever · Постоянная Память для ИИ-Агентов

### *Помнит всё. Не тупеет от объёма накопленных знаний. Безопасность без лишних усилий. И главное: владелец никогда не окажется заблокирован снаружи.*

[![Stars](https://img.shields.io/github/stars/ilang-ai/Mem-Forever?style=for-the-badge&color=d4a858&labelColor=0b0f1a)](https://github.com/ilang-ai/Mem-Forever/stargazers)
[![Release](https://img.shields.io/badge/release-v3.3.2-d4a858?style=for-the-badge&labelColor=0b0f1a)](https://github.com/ilang-ai/Mem-Forever/releases)
[![Tests](https://img.shields.io/github/actions/workflow/status/ilang-ai/Mem-Forever/tests.yml?branch=main&style=for-the-badge&label=Tests&labelColor=0b0f1a)](https://github.com/ilang-ai/Mem-Forever/actions)
[![Protocol](https://img.shields.io/badge/protocol-iLang_v5.0-1e3a8a?style=for-the-badge&labelColor=0b0f1a)](https://ilang.ai)
[![License](https://img.shields.io/badge/license-MIT-d4a858?style=for-the-badge&labelColor=0b0f1a)](../LICENSE)
[![X](https://img.shields.io/badge/X-@ilanginc-0b0f1a?style=for-the-badge&logo=x&logoColor=d4a858)](https://x.com/ilanginc)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.22865160.svg)](https://doi.org/10.5281/zenodo.22865160)

**[Официальная страница](https://ilang-ai.github.io/Mem-Forever/)** · **[Создать приватный репозиторий по шаблону](https://github.com/new?template_name=Mem-Forever&template_owner=ilang-ai)** · **[Полная инженерная книга (English)](../README.md)**

[English](../README.md) | [中文](README.zh.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Español](README.es.md) | [Français](README.fr.md) | [Deutsch](README.de.md) | [Português](README.pt.md) | **Русский** | [العربية](README.ar.md) | [हिन्दी](README.hi.md)

</div>

---

> **Любой ИИ-инструмент забывает вас в ту же секунду, когда закрывается окно. Большинство плагинов «памяти для ИИ» пытаются решить эту проблему ценой трёх ещё более тяжёлых последствий: забивают контекст старыми логами до потери сообразительности модели, отправляют ваши ключи в чужие облака или запирают секреты в шифрованных хранилищах так, что в итоге доступ теряет сам владелец.**
>
> **Mem-Forever (v3.3)** это Git-нативный движок постоянной памяти на базе протокола [iLang v5.0](https://ilang.ai). Один ваш приватный Git-репозиторий работает переносимым мозгом агента в **Claude Code, Codex, Google Antigravity, Cursor, Gemini CLI, GitHub Copilot, Windsurf, Hermes Agent** и даже в **обычных веб-чатах без единого инструмента**.

---

## Почему Mem-Forever? Четыре Алгоритмических Прорыва

### 1. Помнит всё навсегда (Генеративный вывод по Колмогорову `K -> T -> C`)
Вместо накопления сырых переписок или неточных векторных эмбеддингов Mem-Forever хранит **минимальную программу, способную заново вырастить ваше рабочее окружение**:
- **Реестр дверей и ключей (`K`, `env/ledger.env`)**: Каждый сервер, API, репозиторий и ключ занимает одну строку с исполняемой командой проверки (`verify`) и маршрутом восстановления.
- **Передача смены по вехам (`H`, `handoff/CURRENT.md`)**: Четыре детерминированных поля (`date | done | next | unverified`) фиксируются сразу после каждого завершённого шага, не дожидаясь конца сессии. При падении терминала, смене модели или переезде на новый ноутбук следующий агент продолжает работу с точной позиции.
- **Несводимая логика и метод исключения (`R`, `soul/` + `memory/` + `log/`)**: Сохраняет ваши дословные реплики (`log/`, включая импорт архива DeepSeek), подтверждённые привычки (`::GENE`), причины решений (`::DECIDE`) и жёсткие границы (`::BOUNDARY`). Пробелы в фактах закрываются через блок `::EXCLUDE` методом **детерминированного исключения** по проверенным константам, без домыслов и галлюцинаций.

### 2. Никогда не тупеет от избытка памяти (Старт за `~400 токенов` + Ноль устаревших копий)
Почему агенты на базе RAG и векторных баз со временем начинают путаться? Потому что в каждый запрос подмешиваются тысячи старых токенов, а устаревшие описания кода вступают в конфликт с реальным репозиторием.
- **Никаких вторых копий живого состояния ($M \cap \operatorname{live}(S) = \varnothing$)**: Mem-Forever **никогда** не сохраняет в память пути к файлам, логику функций или текущее состояние серверов. Живое состояние читается напрямую из `HEAD` или живых проб; в памяти остаётся только то, чего нет в `HEAD` (почему отвергли вариант, кто утвердил решение, какой ключ открывает узел). Нет дубликатов, значит старая память никогда не отравляет свежий код.
- **Вход за O(1) и ленивая подгрузка по требованию**: Каждая сессия начинается с чтения `BRAIN.md` (**около 400 токенов** по замерам на десяти токенизаторах) и однострочного индекса `memory/MEMORY.md`. Отдельные файлы памяти (до 200 строк с автосвёрткой) и ключи (`brain.py unlock`) загружаются в контекст **только тогда, когда активный пункт `next` прямо называет их**. Неподтверждённые гипотезы затухают через 30 или 90 дней, а осиротевшие константы находит `brain.py verify`. Даже через десять лет работы старт сессии стоит те же ~400 токенов, что и в первый день.

### 3. Безопасность без нагрузки и риска (Три состояния секретов + Локальные разрешения вне репозитория)
Никаких сторонних облаков, внешних векторных СУБД, сторонних Python-пакетов и нулевая телеметрия.
- **Три состояния значения (`plain` / `encoded` / `sealed`)**: В открытом виде (`plain`) ключ существует только внутри рабочего процесса; на диске (`env/keys.env`) он закодирован потоком SHA-256 с уникальным `env/pepper` репозитория (`enc1:`), защищая от утечек через `grep`, скриншоты, логи и вставки; шифрование `age` (`sealed`) применяется только при внешней передаче (`brain.py pair`). Случайно вставленный в заметку ключ не ломает коммит: `brain.py ledger harvest` автоматически переносит его в реестр и ставит ссылку `{{DOOR}}`.
- **Физические разрешения машины вне репозитория (Out-of-Band Machine Grants)**: `brain.py unlock` выдаёт ключ агенту **только** если активная задача в `next` указывает эту дверь в рамках заявленного `scope` **и** локальный `.git/config` именно этой физической машины содержит `brain.grant.<DOOR>`. Поскольку разрешение хранится вне файлов репозитория, ни клон, ни prompt-инъекция не могут его подделать или унести. Критические двери (`root`, платежи, DNS, регистратор доменов) всегда требуют одноразовый код (`otp`) от владельца.
- **Контроль происхождения и изоляция хуков**: Каждый блок хранит метку автора (`by: owner_verbatim | owner_confirmed | agent_inferred | imported`). Ни один агент или импорт не способен ослабить или удалить `::BOUNDARY`. Хук `pre-push` проверяет приватность удалённого репозитория через API GitHub и Gitee, а плагин Hermes запускает зафиксированный движок с пустым каталогом хуков (`core.hooksPath = engine/no-hooks`).

### 4. Самое главное: владелец НИКОГДА не останется за запертой дверью (Абсолютный Суверенитет Владельца)
По эксплуатационному закону Росса Андерсона, **дверь, которую не может открыть её законный хозяин, это ошибка проектирования, а не защита**. Классические шифрохранилища и жёсткие ИИ-фильтры регулярно блокируют собственного создателя из-за забытой парольной фразы, сломанного токена или отказа модели.
- **Все замки ограничивают агента, но никогда не ограничивают владельца**: Области видимости, разрешения машин, OTP и ревью записи сдерживают ИИ, а не вас.
- **Мгновенное восстановление без мастер-пароля**: Имея на руках только свой приватный Git-репозиторий и стандартную библиотеку Python 3.10+, команда `python -X utf8 tools/brain.py ledger decode` за секунду выводит все ключи в открытом виде. Ноль паролей для запоминания, ноль внешних утилит, ноль вторых устройств и **ноль участия LLM в цепочке восстановления**.
- **Обязательный ключ владельца и проверенные пути спасения**: Каждый пакет `brain.py pair` автоматически шифруется также на публичный ключ владельца (`vault/recipients.txt`), а каждая строка реестра хранит проверенный маршрут резервного входа (`recover:`).
- **Узнавание по речевому почерку не является замком**: `brain.py recognize` узнаёт владельца по характерным словесным якорям в `log/` (`r >= 0.30`, 12 из 12 сессий в тестах) без паролей и никогда не ограничивает прямой доступ к обычным Markdown-файлам на диске.

---

## Сравнение Архитектур

| Параметр | Mem-Forever (v3.3) | Облачная / Векторная память (Mem0, Zep) | Локальные SQLite / Лог-плагины |
|---|---|---|---|
| **Принцип хранения** | Вывод по Колмогорову (`K -> T -> C`) + вехи + исключение `::EXCLUDE` | Векторная нарезка с потерями + поиск близости | Сырые логи сессий / поиск по словам |
| **Расход контекста после 1 000 сессий** | **Стабильно ~400 токенов** на старте; ленивая подгрузка | Лавина чанков и поисковый шум снижают точность | Линейный рост и деградация контекста |
| **Загрязнение старым кодом** | **Ноль** ($M \cap \operatorname{live}(S) = \varnothing$; код берётся из `HEAD`) | Часто (старые фрагменты спорят с `HEAD`) | Часто (устаревшие пути всплывают снова) |
| **Память о серверах и ключах** | Встроенный 3-фазный `env/ledger.env` + локальный допуск машины | Высокий риск хранения секретов в облаке | Отсутствует или ручные `.env`-файлы |
| **Защита от prompt-инъекций** | Метка `by:owner_verbatim` + двойной шлюз чтения и записи | Нет (инъекция способна перезаписать факты) | Слабая или отсутствует |
| **Риск самоблокировки владельца** | **Ноль** (`ledger decode` требует только репо + стандартный Python) | Сбой провайдера или отзыв API-ключа | Повреждение БД или потеря пароля |
| **Переносимость между инструментами** | Любая IDE/CLI с чтением файлов, коннекторы или 1 сообщение | Отдельный SDK и API-ключ под каждый клиент | Привязка к одному приложению или демону |
| **Инфраструктура и цена** | **Бесплатно навсегда** (1 приватный GitHub-репо + 1 `.py`, MIT) | Ежемесячная подписка + счета за эмбеддинги | Фоновый демон + обслуживание локальной БД |

---

## Быстрый Старт

### Вариант A: Инициализация через терминал (рекомендуется)

Требуются только Git и Python 3.10 или новее.

**PowerShell (Windows):**

```powershell
git clone --depth 1 https://github.com/ilang-ai/Mem-Forever.git brain
Set-Location brain
Remove-Item -Recurse -Force .git
git init -q -b main
python -X utf8 tools/brain.py init .
python -X utf8 tools/brain.py check
git add -A
git commit -q -m "init: brain from the Mem-Forever template"
# Создайте пустой ПРИВАТНЫЙ репозиторий на GitHub и выполните:
#   git remote add origin https://github.com/YOU/brain.git
#   git push -u origin main
```

**bash (macOS / Linux):**

```bash
git clone --depth 1 https://github.com/ilang-ai/Mem-Forever.git brain \
 && cd brain && rm -rf .git && git init -q -b main \
 && python3 -X utf8 tools/brain.py init . && python3 -X utf8 tools/brain.py check \
 && git add -A && git commit -q -m "init: brain from the Mem-Forever template"
# Создайте пустой ПРИВАТНЫЙ репозиторий на GitHub и выполните:
#   git remote add origin https://github.com/YOU/brain.git && git push -u origin main
```

**Без терминала?** Нажмите **"Use this template"** -> **Create a new repository** -> **Private** на GitHub.

### Вариант B: Основные команды

```text
python -X utf8 tools/brain.py check               # Проверка OKF-заголовков и отсутствия открытых секретов
python -X utf8 tools/brain.py ledger verify all   # Проверка доступности всех зарегистрированных дверей
python -X utf8 tools/brain.py grant --all         # Разрешение открывать обычные двери на этой машине (git config)
python -X utf8 tools/brain.py unlock HK           # Выдача ключа в контекст только по запросу активного пункта next
python -X utf8 tools/brain.py ledger decode       # Прямой доступ владельца: вывод всех ключей только из репозитория
python -X utf8 tools/brain.py paste               # Сборка единого сообщения для веб-чата без инструментов
python -X utf8 tools/brain.py handoff review returned.md --overlay --out candidate.md
```

---

## Поддерживаемые Инструменты

| Инструмент | Авточтение | Как подключить |
|---|---|---|
| Claude Code | `CLAUDE.md` | Откройте репозиторий и работайте. `brain.py install` связывает автопамять |
| Google Antigravity | `GEMINI.md` / `AGENTS.md` / skill | Откройте репозиторий или подключите `skills/mem-forever/SKILL.md` |
| Codex | `AGENTS.md` | Откройте репозиторий и работайте |
| Cursor / Windsurf | `.cursorrules` / `AGENTS.md` | Откройте репозиторий и работайте |
| GitHub Copilot | `.github/copilot-instructions.md` | Откройте репозиторий и работайте |
| Gemini CLI | `GEMINI.md` | Откройте репозиторий и работайте |
| Hermes Agent | Плагин провайдера памяти | `hermes plugins install mem-forever`, затем `hermes memory setup` ([hermes/](../hermes/README.md)) |
| ChatGPT / Claude.ai / Gemini Web | `BRAIN.md` + коннектор | Вставьте `BRAIN.md` в инструкции и подключите GitHub или Drive |
| Любой веб-чат без инструментов | Одно вставленное сообщение | Вставьте вывод `brain.py paste` и принимайте ответ блоками кода |

---

## Примеры Блоков iLang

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

Полная спецификация протокола, математические выкладки, замеры на десяти токенизаторах и описание всех 45 тестовых сценариев + 49 проверок плагина Hermes приведены в английской инженерной книге [README.md](../README.md).

---

## Цитирование и Лицензия

- Цитирование: [CITATION.cff](../CITATION.cff) · Zenodo Concept DOI: [10.5281/zenodo.22865160](https://doi.org/10.5281/zenodo.22865160)
- Лицензия: MIT

---

<sub>Создано проектом <a href="https://ilang.ai">iLang Protocol</a> (<a href="https://x.com/ilanginc">@ilanginc</a>) · Родной язык искусственного интеллекта</sub>
