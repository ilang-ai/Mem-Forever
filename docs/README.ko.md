<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img src="assets/banner-light.svg" alt="Mem-Forever: 모든 것을 기억하고, 컨텍스트 열화 없으며, 보안 부담 제로, 그리고 소유자는 절대 잠기지 않습니다." width="100%">
</picture>

# Mem-Forever · 영구 기억 엔진

### *모든 것을 기억한다. 아무리 많이 기억해도 멍해지지 않는다. 보안 부담은 제로. 그리고 무엇보다, 주인은 절대 문밖에 잠기지 않는다.*

[![Stars](https://img.shields.io/github/stars/ilang-ai/Mem-Forever?style=for-the-badge&color=d4a858&labelColor=0b0f1a)](https://github.com/ilang-ai/Mem-Forever/stargazers)
[![Release](https://img.shields.io/badge/release-v3.3.2-d4a858?style=for-the-badge&labelColor=0b0f1a)](https://github.com/ilang-ai/Mem-Forever/releases)
[![Tests](https://img.shields.io/github/actions/workflow/status/ilang-ai/Mem-Forever/tests.yml?branch=main&style=for-the-badge&label=Tests&labelColor=0b0f1a)](https://github.com/ilang-ai/Mem-Forever/actions)
[![Protocol](https://img.shields.io/badge/protocol-iLang_v5.0-1e3a8a?style=for-the-badge&labelColor=0b0f1a)](https://ilang.ai)
[![License](https://img.shields.io/badge/license-MIT-d4a858?style=for-the-badge&labelColor=0b0f1a)](../LICENSE)
[![X](https://img.shields.io/badge/X-@ilanginc-0b0f1a?style=for-the-badge&logo=x&logoColor=d4a858)](https://x.com/ilanginc)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.22865160.svg)](https://doi.org/10.5281/zenodo.22865160)

**[랜딩 페이지](https://ilang-ai.github.io/Mem-Forever/)** · **[이 템플릿으로 비공개 저장소 만들기](https://github.com/new?template_name=Mem-Forever&template_owner=ilang-ai)** · **[전체 엔지니어링 북 (English)](../README.md)**

[English](../README.md) | [中文](README.zh.md) | [日本語](README.ja.md) | **한국어** | [Español](README.es.md) | [Français](README.fr.md) | [Deutsch](README.de.md) | [Português](README.pt.md) | [Русский](README.ru.md) | [العربية](README.ar.md) | [हिन्दी](README.hi.md)

</div>

---

> **모든 AI 도구는 창을 닫는 순간 당신을 잊어버립니다. 시중의 수많은 "AI 메모리 플러그인"은 과거 대화록을 무작정 밀어 넣어 모델을 둔하게 만들거나, 민감한 키를 외부 클라우드에 넘기거나, 복잡한 암호화 금고로 결국 주인 자신까지 잠가버리는 더 큰 문제를 일으킵니다.**
>
> **Mem-Forever (v3.3)** 는 [iLang v5.0](https://ilang.ai) 프로토콜 기반의 Git 네이티브 영구 기억 엔진입니다. 당신 소유의 비공개 Git 저장소 하나가 휴대 가능한 에이전트 두뇌가 되어 **Claude Code, Codex, Google Antigravity, Cursor, Gemini CLI, GitHub Copilot, Windsurf, Hermes Agent**, 그리고 **도구가 전혀 없는 일반 웹 채팅창**까지 완벽하게 이어줍니다.

---

## 왜 Mem-Forever인가: 4가지 독자 알고리즘 돌파구

### 1. 모든 것을 영구적으로 기억한다 (`K -> T -> C` 콜모고로프 생성적 도출)
대화 로그를 통째로 쌓아두거나 손실이 심한 벡터 임베딩에 의존하는 대신, 작업 환경을 다시 생성해내는 **최단 생성 프로그램**(콜모고로프 복잡도)을 저장합니다.
- **문과 열쇠 원장 (`K`, `env/ledger.env`)**: 에이전트가 접근할 수 있는 모든 서버, API, 저장소를 한 줄에 문 하나로 기록하며 실행 가능한 검증 명령(`verify`)과 복구 경로를 함께 보관합니다.
- **마일스톤 실시간 인계장 (`H`, `handoff/CURRENT.md`)**: 세션이 끝날 때가 아니라 마일스톤을 통과할 때마다 `date | done | next | unverified` 네 필드를 즉시 커밋합니다. 터미널이 강제 종료되거나 모델을 바꾸거나 새 노트북으로 옮겨도 다음 에이전트가 정확한 지점에서 이어받습니다.
- **환원 불가능한 추론과 소거법 보완 (`R`, `soul/` + `memory/` + `log/`)**: 소유자의 실제 발화 원문(`log/`, DeepSeek 내보내기 가져오기 지원), 검증된 작업 성향(`::GENE`), 의사결정 근거(`::DECIDE`), 절대 경계선(`::BOUNDARY`)을 보존합니다. 빈 사실은 추측으로 메우지 않고 `::EXCLUDE` 블록을 통해 검증된 상수로 후보를 소거하여 확정합니다.

### 2. 아무리 많이 기억해도 절대 멍해지지 않는다 (`~400 토큰` 고정 부팅 + 구버전 복사본 오염 제로)
벡터 메모리나 RAG를 오래 쓸수록 AI가 느려지고 엉뚱한 답을 내놓는 이유는 수천 토큰의 낡은 조각을 매번 프롬프트에 주입하고 이미 바뀐 예전 코드 설명을 사실처럼 불러오기 때문입니다.
- **실시간 상태 중복 금지 원칙 ($M \cap \operatorname{live}(S) = \varnothing$)**: `HEAD`나 실시간 프로브로 즉시 읽을 수 있는 코드 경로, 함수 동작, 서버 상태는 메모리에 단 한 줄도 복제하지 않습니다. 메모리에는 오직 실시간 조회로 알 수 없는 추론(왜 그 방식을 버렸는지, 누가 승인했는지, 어떤 열쇠로 여는지)만 남기므로 낡은 기억이 새 코드를 오염시키지 않습니다.
- **O(1) 고정 진입 비용과 지연 로딩**: 모든 세션은 `BRAIN.md`(10개 주요 토크나이저 실측 **약 400 토큰**)와 한 줄짜리 색인(`memory/MEMORY.md`)만 읽고 시작합니다. 개별 기억 파일(200줄 제한 및 자동 요약)과 자격 증명(`brain.py unlock`)은 활성 `next` 항목이 지목할 때만 컨텍스트에 로드됩니다. 미확인 추론은 30일에서 90일 뒤 자동 감쇠하며 고아 상수는 `brain.py verify`가 걸러냅니다. 10년 치 기억이 쌓여도 시작 비용은 첫날과 똑같은 약 400 토큰입니다.

### 3. 스트레스 없는 완벽한 보안 (3단계 키 상태 + 저장소 외부 기기 승인 + 출처 게이트)
외부 클라우드 서버 제로, 서드파티 벡터 DB 제로, 외부 Python 패키지 의존성 제로, 원격 수집 제로입니다.
- **값의 3가지 상태 (`plain` / `encoded` / `sealed`)**: 키는 실행 중인 프로세스 안에서만 평문(`plain`)이며, 디스크(`env/keys.env`)에서는 저장소 고유 `env/pepper`를 이용한 SHA-256 키스트림으로 인코딩(`enc1:`)되어 `grep`, 스크린샷, 로그 붙여넣기 노출을 막습니다. 노트에 실수로 키가 들어가도 커밋을 막지 않고 `brain.py ledger harvest`가 자동으로 원장에 수거한 뒤 `{{DOOR}}` 참조로 치환합니다. 외부 전달(`brain.py pair`) 시에만 `age`로 암호화(`sealed`)합니다.
- **저장소 외부 물리 기기 승인 (Out-of-Band Machine Grants)**: 에이전트가 `brain.py unlock`으로 열쇠를 꺼내려면 `handoff/CURRENT.md`의 활성 `next` 작업이 해당 문을 지목해야 할 뿐 아니라, **현재 물리 기기의 로컬 `.git/config`에 소유자가 승인한 `brain.grant.<DOOR>`가 기록되어 있어야 합니다**. 승인 정보가 저장소 파일 안에 없으므로 복제본이나 프롬프트 인젝션으로는 권한을 훔치거나 우회할 수 없습니다. 최상위 문(`root`, 결제, DNS, 도메인 등록기관)은 항상 소유자의 일회용 코드(`otp`)를 요구합니다.
- **출처 검증 및 훅 격리**: 모든 블록은 출처(`by: owner_verbatim | owner_confirmed | agent_inferred | imported`)를 명시하며, 에이전트나 외부 가져오기 파일은 절대 `::BOUNDARY`를 삭제하거나 약화시킬 수 없습니다. `pre-push` 훅은 GitHub / Gitee API로 저장소 공개 여부를 확인해 공개 저장소로의 실수를 차단하며, Hermes 플러그인은 고정 엔진과 빈 훅 디렉터리(`core.hooksPath = engine/no-hooks`)로 외부 훅 실행을 원천 차단합니다.

### 4. 가장 중요한 원칙: 주인은 절대 문밖에 잠기지 않는다 (절대적 소유자 주권)
보안 공학자 Ross Anderson이 밝혔듯, **정당한 주인이 열지 못하는 문은 보안이 아니라 설계 실패입니다**. 비밀번호 분실, 하드웨어 키 고장, 또는 AI 모델의 고집스러운 거부로 인해 정작 주인이 자기 시스템에서 잠기는 사고를 원천 배제했습니다.
- **모든 잠금장치는 AI만 통제하며 주인은 막지 않는다**: 작업 범위, 기기 승인, OTP, 인계 심사는 모두 에이전트를 제어하는 규칙일 뿐 소유자에게는 어떤 제약도 걸지 않습니다.
- **패스프레이즈 없는 단일 저장소 1초 복구**: 내 비공개 Git 저장소와 Python 3.10 이상 표준 라이브러리만 있으면 `python -X utf8 tools/brain.py ledger decode` 명령 한 줄로 모든 평문 키를 즉시 복원합니다. 외워야 할 마스터 비밀번호도, 외부 실행 파일도, 보조 인증 기기도, **복구 과정의 LLM 추론도 전혀 필요 없습니다**.
- **페어링 시 소유자 공개키 자동 포함 및 복구 경로 점검**: `brain.py pair`로 외부용 봉인을 만들 때도 항상 소유자의 공개키(`vault/recipients.txt`)가 수신자로 함께 지정되며, 모든 원장 행에는 비상 복구 수단(`recover:`)이 기록됩니다.
- **발화 궤적 인식은 잠금장치가 아니다**: `brain.py recognize`는 `log/`에 기록된 소유자 특유의 어휘 앵커만으로 본인 여부를 자연스럽게 식별(실측 12/12 세션 성공)하지만, 이는 대화 상대를 알아보는 기능일 뿐 소유자의 파일이나 키 접근을 절대 가로막지 않습니다.

---

## 아키텍처 비교

| 비교 항목 | Mem-Forever (v3.3) | 클라우드 / 벡터 메모리 (Mem0, Zep 등) | 로컬 SQLite / 대화 로그 플러그인 |
|---|---|---|---|
| **기억 알고리즘** | 콜모고로프 도출 (`K -> T -> C`) + 마일스톤 인계 + `::EXCLUDE` 소거법 | 손실 벡터 분할 + 유사도 검색 | 원본 로그 누적 / 키워드 검색 |
| **1,000세션 이후 부팅 비용** | **약 400 토큰 고정** (파일 및 열쇠 지연 로딩) | 주입 청크 폭증 및 검색 노이즈로 지능 저하 | 기록 비례 컨텍스트 비대화 및 열화 |
| **구버전 코드 오염** | **제로** ($M \cap \operatorname{live}(S) = \varnothing$, 코드는 항상 `HEAD` 참조) | 빈번함 (오래된 코드 조각이 현재 사실처럼 주입됨) | 빈번함 (과거 경로와 설정이 계속 섞임) |
| **서버 및 API 키 이관** | 3단계 `env/ledger.env` + 저장소 외부 기기 승인 내장 | 클라우드에 비밀키 저장 시 심각한 보안 위험 | 미지원 또는 수동 `.env` 복사 |
| **프롬프트 인젝션 방어** | `by:owner_verbatim` 출처 검증 + 읽기/쓰기 이중 게이트 | 없음 (주입된 문장이 기존 기억 덮어쓰기 가능) | 취약하거나 없음 |
| **소유자 잠김(Lockout) 위험** | **제로** (저장소 + Python 표준 라이브러리만으로 `ledger decode` 즉시 복구) | 서비스 장애 또는 계정 정지 시 접근 불가 | DB 손상 또는 마스터 암호 분실 시 영구 잠김 |
| **도구 간 호환성** | 파일을 읽는 모든 IDE/CLI, 커넥터, 또는 메시지 1회 붙여넣기 | 도구별 SDK 및 API 키 연동 필요 | 단일 앱 또는 상주 데몬에 종속 |
| **인프라 및 유지 비용** | **평생 무료** (비공개 GitHub 저장소 1개 + 단일 `.py` 파일, MIT) | 월 구독료 + 임베딩 / 벡터 DB 비용 | 백그라운드 데몬 및 로컬 DB 관리 필요 |

---

## 빠른 시작

### 방법 A: 셸에서 몇 초 만에 부트스트랩 (권장)

Git과 Python 3.10 이상만 있으면 됩니다.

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
# GitHub에서 비어 있는 Private 저장소를 만든 뒤 푸시합니다:
#   git remote add origin https://github.com/YOU/brain.git
#   git push -u origin main
```

**bash (macOS / Linux):**

```bash
git clone --depth 1 https://github.com/ilang-ai/Mem-Forever.git brain \
 && cd brain && rm -rf .git && git init -q -b main \
 && python3 -X utf8 tools/brain.py init . && python3 -X utf8 tools/brain.py check \
 && git add -A && git commit -q -m "init: brain from the Mem-Forever template"
# GitHub에서 비어 있는 Private 저장소를 만든 뒤 푸시합니다:
#   git remote add origin https://github.com/YOU/brain.git && git push -u origin main
```

**셸이 없다면?** GitHub 우측 상단 **"Use this template"** -> **Create a new repository** -> **Private**만 클릭하면 즉시 완성됩니다.

### 방법 B: 핵심 명령 모음

```text
python -X utf8 tools/brain.py check               # OKF frontmatter 및 비밀 문자열 검사
python -X utf8 tools/brain.py ledger verify all   # 모든 문의 연결 상태 검증
python -X utf8 tools/brain.py grant --all         # 현재 기기에서 일반 문 잠금 해제 승인 (git config에 기록)
python -X utf8 tools/brain.py unlock HK           # 활성 next 작업이 지목한 문의 열쇠만 컨텍스트로 출력
python -X utf8 tools/brain.py ledger decode       # 소유자 즉시 복구: 이 저장소만으로 모든 평문 키 출력
python -X utf8 tools/brain.py paste               # 도구 없는 웹 채팅용 단일 메시지 생성
python -X utf8 tools/brain.py handoff review returned.md --overlay --out candidate.md
```

---

## 지원 도구 매트릭스

| 도구 | 자동 읽기 파일 | 사용 방법 |
|---|---|---|
| Claude Code | `CLAUDE.md` | 저장소를 열고 바로 작업 시작. `brain.py install`로 자동 메모리 연동 |
| Google Antigravity | `GEMINI.md` / `AGENTS.md` / skill | 저장소를 열거나 `skills/mem-forever/SKILL.md` 마운트 |
| Codex | `AGENTS.md` | 저장소를 열고 바로 작업 시작 |
| Cursor / Windsurf | `.cursorrules` / `AGENTS.md` | 저장소를 열고 바로 작업 시작 |
| GitHub Copilot | `.github/copilot-instructions.md` | 저장소를 열고 바로 작업 시작 |
| Gemini CLI | `GEMINI.md` | 저장소를 열고 바로 작업 시작 |
| Hermes Agent | 메모리 프로바이더 플러그인 | `hermes plugins install mem-forever` 후 `hermes memory setup` ([hermes/](../hermes/README.md)) |
| ChatGPT / Claude.ai / Gemini Web | `BRAIN.md` + 커넥터 | `BRAIN.md`를 지침에 붙여넣고 GitHub 또는 Drive 연결 |
| 도구 없는 모든 웹 채팅 | 단일 메시지 붙여넣기 | `brain.py paste` 출력을 붙여넣고 코드 블록으로 반환받음 |

---

## iLang 선언 블록 예시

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

전체 프로토콜 명세, 수학적 증명, 10개 모델 토크나이저 실측치 및 45개 코어 시나리오 + 49개 Hermes 격리 테스트 상세 내역은 영문 엔지니어링 북 [README.md](../README.md)를 참조하세요.

---

## 인용 및 라이선스

- 인용 정보: [CITATION.cff](../CITATION.cff) · Zenodo Concept DOI: [10.5281/zenodo.22865160](https://doi.org/10.5281/zenodo.22865160)
- 라이선스: MIT

---

<sub>Built by <a href="https://ilang.ai">iLang Protocol</a> (<a href="https://x.com/ilanginc">@ilanginc</a>) · 인공지능의 모국어</sub>
