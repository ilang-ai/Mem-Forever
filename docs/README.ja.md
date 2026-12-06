<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img src="assets/banner-light.svg" alt="Mem-Forever: すべてを記憶し、コンテキスト劣化ゼロ、負担ゼロのセキュリティ、そしてオーナーは決して締め出されない。" width="100%">
</picture>

# Mem-Forever · 永続記憶エンジン

### *すべてを記憶する。どれだけ覚えても賢さを失わない。セキュリティ負担ゼロ。そして何より、オーナーは決して締め出されない。*

[![Stars](https://img.shields.io/github/stars/ilang-ai/Mem-Forever?style=for-the-badge&color=d4a858&labelColor=0b0f1a)](https://github.com/ilang-ai/Mem-Forever/stargazers)
[![Release](https://img.shields.io/badge/release-v3.3.2-d4a858?style=for-the-badge&labelColor=0b0f1a)](https://github.com/ilang-ai/Mem-Forever/releases)
[![Tests](https://img.shields.io/github/actions/workflow/status/ilang-ai/Mem-Forever/tests.yml?branch=main&style=for-the-badge&label=Tests&labelColor=0b0f1a)](https://github.com/ilang-ai/Mem-Forever/actions)
[![Protocol](https://img.shields.io/badge/protocol-iLang_v5.0-1e3a8a?style=for-the-badge&labelColor=0b0f1a)](https://ilang.ai)
[![License](https://img.shields.io/badge/license-MIT-d4a858?style=for-the-badge&labelColor=0b0f1a)](../LICENSE)
[![X](https://img.shields.io/badge/X-@ilanginc-0b0f1a?style=for-the-badge&logo=x&logoColor=d4a858)](https://x.com/ilanginc)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.22865160.svg)](https://doi.org/10.5281/zenodo.22865160)

**[ランディングページ](https://ilang-ai.github.io/Mem-Forever/)** · **[このテンプレートから非公開リポジトリを作成](https://github.com/new?template_name=Mem-Forever&template_owner=ilang-ai)** · **[完全版エンジニアリングブック (English)](../README.md)**

[English](../README.md) | [中文](README.zh.md) | **日本語** | [한국어](README.ko.md) | [Español](README.es.md) | [Français](README.fr.md) | [Deutsch](README.de.md) | [Português](README.pt.md) | [Русский](README.ru.md) | [العربية](README.ar.md) | [हिन्दी](README.hi.md)

</div>

---

> **あらゆる AI ツールは、ウィンドウを閉じた瞬間にあなたを忘れます。既存の多くの「AI メモリプラグイン」は、過去ログを詰め込みすぎてモデルを鈍化させたり、機密情報を外部クラウドに預けたり、過剰な暗号化で最終的にオーナー自身をロックアウトしたりという新たな問題を引き起こします。**
>
> **Mem-Forever (v3.3)** は、[iLang v5.0](https://ilang.ai) プロトコル上に構築された Git ネイティブの永続記憶レイヤーです。あなた自身のプライベート Git リポジトリひとつがポータブルなエージェントの頭脳となり、**Claude Code、Codex、Google Antigravity、Cursor、Gemini CLI、GitHub Copilot、Windsurf、Hermes Agent**、さらには**ツールを持たない通常の Web チャット**まで横断して機能します。

---

## なぜ Mem-Forever なのか：4つの独自アルゴリズム

### 1. すべてを永続的に記憶する（`K -> T -> C` コルモゴロフ生成的導出）
会話ログの丸暗記や劣化しやすいベクトル埋め込みではなく、作業世界を再構築する**最短の生成プログラム**（コルモゴロフ複雑性）を保存します。
- **扉と鍵の台帳（`K`, `env/ledger.env`）**：サーバー、API、リポジトリごとの接続先、実行可能な検証コマンド（`verify`）、復旧経路を1行1扉で管理します。
- **マイルストーン引き継ぎ票（`H`, `handoff/CURRENT.md`）**：セッション終了時ではなく、マイルストーン達成ごとに `date | done | next | unverified` の4項目を即座にコミットします。ターミナルの強制終了、モデルの切り替え、新しい PC への移行でも、次のエージェントが寸分の狂いなく続きから再開します。
- **還元不能な推論と消去法補完（`R`, `soul/` + `memory/` + `log/`）**：オーナーの発言原文（`log/`、DeepSeek エクスポート対応）、確認済みの行動特性（`::GENE`）、意思決定理由（`::DECIDE`）、絶対境界（`::BOUNDARY`）を保持します。未知の事実は推測で補わず、`::EXCLUDE` ブロックにより既知の定数で候補を消去して確定させます。

### 2. 記憶が増えても AI が決して鈍くならない（約 400 トークンの定数起動 + 陳腐化コピーの完全排除）
RAG やベクトル記憶を長く使うほど AI の精度が落ちる原因は、大量の古いチャンク注入によるコンテキスト肥大化と、書き換え済みの古いコード記述が現在のコードと衝突することにあります。
- **単一真実の原則（$M \cap \operatorname{live}(S) = \varnothing$）**：`HEAD` やライブプローブから即座に取得できるコード構造、ファイルパス、サーバーの現在状態は一切メモリに複製しません。`HEAD` からは読み取れない「なぜその案を却下したか」「誰が承認したか」「どの鍵で開くか」だけを保持するため、古い記憶が新しいコードを汚染しません。
- **O(1) ブートローダーと遅延読み込み**：毎回のセッション開始時に読むのは `BRAIN.md`（主要10モデルのトークナイザー実測で**約 400 トークン**）と1行1件の索引（`memory/MEMORY.md`）のみです。個別の記憶ファイル（最大200行で自動要約）や鍵（`brain.py unlock`）は、`next` タスクが名指しした瞬間にだけ読み込まれます。未確認の推測は30日から90日で自動減衰し、参照元を失った定数は `brain.py verify` で検出されます。10年分の記憶を蓄積しても、起動コストは初日と同じ約400トークンのままです。

### 3. ストレスゼロのセキュリティ（3状態の鍵管理 + リポジトリ外マシン認可 + 来歴ゲート）
外部クラウド不要、サードパーティ DB 不要、外部 Python パッケージ不要、テレメトリ送信ゼロです。
- **3状態の値管理（`plain` / `encoded` / `sealed`）**：鍵が平文（`plain`）になるのは実行中のプロセス内のみです。保存時（`env/keys.env`）はリポジトリ固有の `env/pepper` を用いた SHA-256 キーストリームで符号化（`enc1:`）され、`grep`、スクリーンショット、ログ貼り付けによる誤露出を防ぎます。メモ内に誤って貼られた鍵文字列はコミットを止めず、`brain.py ledger harvest` が自動的に台帳へ回収して `{{DOOR}}` 参照へ置換します。外部受け渡し時（`brain.py pair`）のみ `age` で暗号化（`sealed`）されます。
- **リポジトリ外の物理マシン認可（Out-of-Band Machine Grants）**：エージェントが `brain.py unlock` で鍵を開くには、`handoff/CURRENT.md` の `next` 項目がその扉を指定していることに加え、**その物理マシンのローカル `.git/config` に `brain.grant.<DOOR>` が記録されていること**が必要です。認可情報はリポジトリ内に存在しないため、クローンやプロンプトインジェクションでは持ち出しも偽装も不可能です。最重要扉（`root`、決済、DNS、ドメイン登録）は常にオーナー発行のワンタイムコード（`otp`）を要求します。
- **来歴検証とフック隔離**：全ブロックに出典（`by: owner_verbatim | owner_confirmed | agent_inferred | imported`）を記録し、AI や外部インポートによる `::BOUNDARY` の削除や弱体化を読み書き両面で拒否します。`pre-push` フックは GitHub / Gitee API で公開設定を確認し、パブリックリポジトリへの誤プッシュを遮断します。Hermes プラグインは固定エンジンと空のフックディレクトリ（`core.hooksPath = engine/no-hooks`）で動作します。

### 4. 最重要：オーナー自身は絶対に締め出されない（オーナー主権の絶対保証）
Ross Anderson の運用セキュリティ原則の通り、**正当なオーナーが開けられない扉は安全ではなく設計上の欠陥です**。パスフレーズ紛失、ハードウェアキー故障、あるいは AI の過剰な拒否反応によってオーナー自身が締め出される事態を構造的に排除しています。
- **すべてのゲートは AI を律し、オーナーは縛らない**：スコープ制限、マシン認可、OTP、書き込み審査はすべてエージェントに対する制約であり、オーナー自身を妨げません。
- **パスフレーズ不要・単一リポジトリからの1秒復旧**：プライベート Git リポジトリと Python 3.10 以上の標準ライブラリさえ手元にあれば、`python -X utf8 tools/brain.py ledger decode` の1コマンドですべての平文キーを即座に復元できます。暗記すべきマスターパスワードも、外部バイナリも、別端末も、**復旧経路における LLM の推論も一切不要**です。
- **ペアリング時のオーナー鍵自動同梱と復旧経路の定期検証**：`brain.py pair` で外部向けに封印する際も常にオーナーの公開鍵（`vault/recipients.txt`）が受信者に含まれ、各扉には代替復旧手順（`recover:`）が明記されます。
- **発話軌跡による本人認識はロックではない**：`brain.py recognize` は `log/` 内のオーナー固有の語彙アンカーから本人を自然認識（実測 12/12 セッション成功）しますが、これは対話相手を識別するためであり、オーナーのファイル操作や復号を制限することは決してありません。

---

## アーキテクチャ比較

| 比較項目 | Mem-Forever (v3.3) | クラウド / ベクトル記憶 (Mem0, Zep 等) | ローカル SQLite / ログ保存型 |
|---|---|---|---|
| **記憶の原理** | コルモゴロフ導出 (`K -> T -> C`) + マイルストーン引き継ぎ + `::EXCLUDE` 消去法 | 非可逆なベクトル分割 + 類似度検索 | 生ログ蓄積 / キーワード検索 |
| **1,000回利用後の起動コスト** | **常に約 400 トークンで一定**（ファイルと鍵は遅延読み込み） | 注入チャンクが増大し推論精度が低下 | 履歴に比例して肥大化しコンテキスト劣化 |
| **古いコード記憶による汚染** | **ゼロ**（$M \cap \operatorname{live}(S) = \varnothing$、コードは常に `HEAD` を参照） | 頻発（古いコード断片が事実として混入） | 頻発（過去のパスや設定が残存） |
| **サーバー・API 鍵の安全な継承** | 3状態 `env/ledger.env` + リポジトリ外マシン認可を標準搭載 | クラウドへの秘密鍵保存は高リスク | 非対応、または手動 `.env` 管理 |
| **プロンプトインジェクション耐性** | `by:owner_verbatim` 来歴証明 + 読み書き二重ゲート | なし（注入テキストが記憶を上書き可能） | 弱い、またはなし |
| **オーナーのロックアウトリスク** | **ゼロ**（リポジトリと Python 標準ライブラリだけで `ledger decode` 可能） | サービス停止・API 停止でアクセス喪失 | DB 破損やマスターパスワード紛失で永久喪失 |
| **ツール横断の互換性** | ファイルを読める全 IDE/CLI、コネクタ、または1メッセージ貼り付け | ツールごとの SDK・API キー導入が必要 | 単一アプリまたは常駐デーモンに依存 |
| **インフラ・ランニングコスト** | **完全無料**（非公開 GitHub リポジトリ1つ + 単一 `.py` ファイル、MIT） | 月額課金 + Embedding / ベクトル DB 費用 | 常駐プロセスとローカル DB 保守が必要 |

---

## クイックスタート

### 方法 A：シェルから数秒で初期化（推奨）

必要環境は Git と Python 3.10 以上のみです。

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
# GitHub 上で空の Private リポジトリを作成し、プッシュします:
#   git remote add origin https://github.com/YOU/brain.git
#   git push -u origin main
```

**bash (macOS / Linux):**

```bash
git clone --depth 1 https://github.com/ilang-ai/Mem-Forever.git brain \
 && cd brain && rm -rf .git && git init -q -b main \
 && python3 -X utf8 tools/brain.py init . && python3 -X utf8 tools/brain.py check \
 && git add -A && git commit -q -m "init: brain from the Mem-Forever template"
# GitHub 上で空の Private リポジトリを作成し、プッシュします:
#   git remote add origin https://github.com/YOU/brain.git && git push -u origin main
```

**シェルを使わない場合：** GitHub 右上の **"Use this template"** -> **Create a new repository** -> **Private** を選択するだけで完了します。

### 方法 B：主要コマンド一覧

```text
python -X utf8 tools/brain.py check               # OKF frontmatter と秘密文字列の検査
python -X utf8 tools/brain.py ledger verify all   # すべての扉の疎通確認を実行
python -X utf8 tools/brain.py grant --all         # この物理マシンでの通常扉アンロックを許可（git config に記録）
python -X utf8 tools/brain.py unlock HK           # next タスクが指定した扉の鍵のみコンテキストへ展開
python -X utf8 tools/brain.py ledger decode       # オーナー直接復旧：このリポジトリのみで全キーを平文表示
python -X utf8 tools/brain.py paste               # ツールなし Web チャット用の単一メッセージを生成
python -X utf8 tools/brain.py handoff review returned.md --overlay --out candidate.md
```

---

## 対応ツール一覧

| ツール | 自動読み込み対象 | 使い方 |
|---|---|---|
| Claude Code | `CLAUDE.md` | リポジトリを開いて作業開始。`brain.py install` で自動メモリも統合 |
| Google Antigravity | `GEMINI.md` / `AGENTS.md` / skill | リポジトリを開くか `skills/mem-forever/SKILL.md` をマウント |
| Codex | `AGENTS.md` | リポジトリを開いて作業開始 |
| Cursor / Windsurf | `.cursorrules` / `AGENTS.md` | リポジトリを開いて作業開始 |
| GitHub Copilot | `.github/copilot-instructions.md` | リポジトリを開いて作業開始 |
| Gemini CLI | `GEMINI.md` | リポジトリを開いて作業開始 |
| Hermes Agent | メモリプロバイダプラグイン | `hermes plugins install mem-forever` 後、`hermes memory setup`（[hermes/](../hermes/README.md)） |
| ChatGPT / Claude.ai / Gemini Web | `BRAIN.md` + コネクタ | `BRAIN.md` を指示欄に貼り、GitHub または Drive 連携を接続 |
| ツールなし Web チャット | 1メッセージ貼り付け | `brain.py paste` の出力を貼り付け、コードブロックで返却を受ける |

---

## リポジトリ構造と iLang 記法例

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

詳細なプロトコル仕様、数理証明（Lamport、Kolmogorov、Shannon、Anderson、Saltzer & Schroeder、Zadeh）、10モデルのトークナイザー計測値、および45件の自動テスト＋49件の Hermes プラグイン検証については、英語版エンジニアリングブック [README.md](../README.md) を参照してください。

---

## 引用とライセンス

- 引用定義：[CITATION.cff](../CITATION.cff) · Zenodo Concept DOI: [10.5281/zenodo.22865160](https://doi.org/10.5281/zenodo.22865160)
- ライセンス：MIT

---

<sub>Built by <a href="https://ilang.ai">iLang Protocol</a> (<a href="https://x.com/ilanginc">@ilanginc</a>) · 人工知能のネイティブ言語</sub>
