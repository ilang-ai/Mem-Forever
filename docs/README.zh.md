<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img src="assets/banner-light.svg" alt="Mem-Forever：记住一切，零上下文腐化，安全零负担，主人永远不会被锁在门外。" width="100%">
</picture>

# Mem-Forever · 永久记忆

### *记住一切。记再多也不会变笨。安全性毫无压力。最重要的是：主人永远不会被锁在门外。*

[![Stars](https://img.shields.io/github/stars/ilang-ai/Mem-Forever?style=for-the-badge&color=d4a858&labelColor=0b0f1a)](https://github.com/ilang-ai/Mem-Forever/stargazers)
[![Release](https://img.shields.io/badge/release-v3.3.2-d4a858?style=for-the-badge&labelColor=0b0f1a)](https://github.com/ilang-ai/Mem-Forever/releases)
[![Tests](https://img.shields.io/github/actions/workflow/status/ilang-ai/Mem-Forever/tests.yml?branch=main&style=for-the-badge&label=Tests&labelColor=0b0f1a)](https://github.com/ilang-ai/Mem-Forever/actions)
[![Protocol](https://img.shields.io/badge/protocol-iLang_v5.0-1e3a8a?style=for-the-badge&labelColor=0b0f1a)](https://ilang.ai)
[![License](https://img.shields.io/badge/license-MIT-d4a858?style=for-the-badge&labelColor=0b0f1a)](../LICENSE)
[![X](https://img.shields.io/badge/X-@ilanginc-0b0f1a?style=for-the-badge&logo=x&logoColor=d4a858)](https://x.com/ilanginc)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.22865160.svg)](https://doi.org/10.5281/zenodo.22865160)

**[落地页](https://ilang-ai.github.io/Mem-Forever/)** · **[一键以此模板创建私有脑库](https://github.com/new?template_name=Mem-Forever&template_owner=ilang-ai)** · **[数学与安全证明 (§4.7)](#47-为什么站得住)** · **[十家分词器实测 (§5)](#5-实测)**

[English](../README.md) | **中文** | [日本語](README.ja.md) | [한국어](README.ko.md) | [Español](README.es.md) | [Français](README.fr.md) | [Deutsch](README.de.md) | [Português](README.pt.md) | [Русский](README.ru.md) | [العربية](README.ar.md) | [हिन्दी](README.hi.md)

</div>

---

> **所有 AI 工具都会在关掉窗口那一刻把你忘光。市面上大多数“AI 记忆插件”为了修这个问题，往往制造出三个更致命的新坑：往上下文里猛塞历史聊天记录把模型喂傻、把你的密钥和隐私传上别人云端，或者套一层重加密保险箱最后连主人自己都被锁在门外。**
>
> **Mem-Forever (v3.3)** 是基于 [iLang v5.0](https://ilang.ai) 协议的 Git 原生持久记忆引擎。一个属于你自己的私有 Git 仓库就是可随身迁移的 Agent 大脑，原生打通 **Claude Code、Codex、Google Antigravity、Cursor、Gemini CLI、GitHub Copilot、Windsurf、Hermes Agent**，乃至**未登录、零工具的纯网页聊天框**。把这篇 README 整页复制给任何 AI，它本身就是可直接执行的工程书。

---

## 为什么选 Mem-Forever？四大独家算法突破

常规记忆方案把“记忆”当成存聊天切片的向量数据库：用得越久，检索噪音越大、旧代码描述和真代码打架越凶、Token 越烧越贵。Mem-Forever 用信息论与运维安全工程里的四套确定性算法，一次性根治这四个死结：

### 1. 为什么 AI 能记住所有事？（`K -> T -> C` Kolmogorov 生成式推导）
不囤积臃肿的聊天流水账，也不做有损向量切片，而是存下**能重新长出整棵工作树的最小生成程序**：
- **门与钥匙账本（`K`，`env/ledger.env`）**：Agent 能进的每一台服务器、每一个接口、每一个仓库都在账本里占一行，自带验证命令与断联恢复路径。
- **里程碑实时交接单（`H`，`handoff/CURRENT.md`）**：只用四个确定性字段（`date | done | next | unverified`），每跑通一步立刻提交，不等会话结束。哪怕终端闪退、切模型、换新电脑，下一个 Agent 打开就能精确接棒。
- **不可约推理与排除补缺（`R`，`soul/` + `memory/` + `log/`）**：逐字留存你的发言原话（`log/`，支持导入聊天记录）、固化行为偏好（`::GENE`）、拍板依据（`::DECIDE`）与死红线（`::BOUNDARY`）。遇到缺失事实时，通过 `::EXCLUDE` 拿已知常数逐项做**排除法推导**，绝不靠“猜”编造回忆。

### 2. 为什么记再多也绝不会让 AI 变笨？（`~400 Token` 恒定启动 + 零旧副本污染）
为什么向量记忆和 RAG 用久了 AI 会明显降智？因为它们每轮对话硬塞几千 Token 的陈旧片段，而且把早已改掉的旧代码路径当成事实喂给模型。
- **真状态零副本铁律（$M \cap \operatorname{live}(S) = \varnothing$）**：凡是代码仓库 `HEAD` 或服务器探针当下能直接读到的路径、代码逻辑与机器状态，Mem-Forever **一行都不存**。记忆里只存实时查询给不回来的推理（当初为什么否掉某方案、谁拍的板、哪把钥匙开门）。没有第二份副本，就永远不会有过期记忆污染新代码。
- **O(1) 恒定入口 + 按需懒加载**：每次开新窗口只读 `BRAIN.md`（十家主流分词器实测稳定在 **约 400 Token**）加一行一文件的 `memory/MEMORY.md` 薄索引。具体单篇记忆（限 200 行自动折叠）和钥匙（`brain.py unlock`），只有当 `next` 待办点名用到时才按需加载进上下文。
- **自动衰减与孤儿清理**：未经三次验证的临时推断 30 至 90 天自动淘汰，`brain.py verify` 自动揪出失去 `why:` / `used_by:` 引用的孤儿常数。哪怕你攒了十年的项目记忆，开机上下文开销依然和第一天一样只有约 400 Token。

### 3. 为什么安全性毫无压力？（密钥三态编码 + 仓库外本机授权 + 来源闸门）
零第三方云服务、零外部数据库、零第三方 Python 依赖包、零遥测上传，全部躺在你自己的私有 Git 仓库里。
- **密钥三态管理（`明文` / `静态编码` / `配对封存`）**：密钥只在运行进程内存里呈明文；落盘在 `env/keys.env` 时自动用仓库专属 `env/pepper` 做 SHA-256 流异或静态编码（`enc1:`），防 `grep`、防截图、防日志误贴；笔记里不小心粘了密钥也不会卡死提交，`brain.py ledger harvest` 会自动把它收割进账本并替换成安全的 `{{DOOR}}` 引用；只有对外配对时才做 `age` 加密封存。
- **仓库外物理本机授权（Out-of-Band Machine Grants）**：Agent 调 `brain.py unlock` 取钥匙时，不仅要求 `handoff/CURRENT.md` 的活跃 `next` 任务点名该门且作用域匹配，还要求**当前这台物理机器本地的 `.git/config` 持有主人点过头的 `brain.grant.<DOOR>`**。授权不写进仓库文件，任何克隆副本或提示词注入都带不走、绕不过。高危顶门（`root`、付款、域名、DNS）永远只认主人当场签发的一次性动态码（`otp`）。
- **来源溯源与钩子隔离**：每个声明块强制标记来源（`by: owner_verbatim | owner_confirmed | agent_inferred | imported`）。AI 或外部导入内容**绝对无法伪造、弱化或删除任何一条 `::BOUNDARY` 硬红线**（写前审核与读时解析双重拦截）。`pre-push` 推送前调 GitHub / Gitee 接口核验私有性，严防误推公开库；Hermes 插件更直接采用钉死版本的引擎并将 `core.hooksPath` 指向空目录 `engine/no-hooks`，杜绝恶意钩子执行。

### 4. 最核心底线：为什么主人永远不会被锁在门外？（绝对主人主权）
密码学大师 Ross Anderson 早就点透：**一把连主人自己都打不开的锁，不是安全，而是设计事故**。传统加密保险箱和过度严苛的 AI 权限墙，最常见的结局就是口令忘了、硬件丢了或者模型死活不配合，最后把主人自己关在门外。
- **所有闸门只管 AI，绝不管主人**：任务范围锁、本机 `grant`、一次性动态码、回写审查，全部是给 Agent 戴的紧箍咒，对主人本人零阻碍。
- **零口令单仓库一秒全解**：只要你手里拿着自己的私有 Git 仓库和系统自带的 Python 标准库，敲一行 `python -X utf8 tools/brain.py ledger decode` 就能立刻明文打出全部钥匙。不需要记任何主密码、不依赖任何第三方二进制工具、不需要第二台验证设备，**恢复链路里更不需要经过任何大模型推理**。
- **配对必带主人公钥 + 周期性连通体检**：每次 `brain.py pair` 对外封存时强制把主人的公钥（`vault/recipients.txt`）列为默认收件人；每扇门都写明断联后的备用救生通道（`recover:`），由 `ledger verify all` 定期实测门还开不开。
- **说话即认人，且认人绝不当锁**：`brain.py recognize` 靠你日常发言里的原词锚点自动认出是不是主人本人在说话（实测 12/12 场全认出），免掉繁琐握手；而且认人只帮 Agent 分清对话对象，永远不限制主人读写文件。盘上一切皆是纯文本 Markdown，随便拿记事本都能改。

---

## 架构横向对比

| 关键维度 | Mem-Forever (v3.3) | 云端向量记忆 (Mem0, Zep 等) | 本地聊天库 / SQLite 插件 |
|---|---|---|---|
| **记忆底层算法** | Kolmogorov 生成式推导 (`K -> T -> C`) + 里程碑交接 + `::EXCLUDE` 排除法 | 有损向量切片 + 相似度模糊召回 | 存原始会话流水账 / 关键词检索 |
| **用满 1000 场后的上下文负担** | **恒定约 400 Token 开场**，单篇与钥匙按需懒加载 | 检索切片越塞越多，噪音拉低模型智商 | 随历史线性膨胀，上下文迅速腐化 |
| **旧代码污染新代码** | **零污染**（$M \cap \operatorname{live}(S) = \varnothing$，代码只信 `HEAD`） | 极易发生（旧代码切片被当成现状召回） | 极易发生（旧报错与旧路径反复混入） |
| **服务器与密钥跨机记忆** | 内置三态 `env/ledger.env` 账本 + 仓库外本机物理授权 | 云端存密钥极度危险 | 无，或靠手工拷 `.env` 极易丢漏 |
| **防提示词注入篡改红线** | `by:owner_verbatim` 原话溯源 + 读写双向门禁拦截 | 无（注入内容可直接覆盖旧记忆） | 极弱或无 |
| **主人被锁在门外风险** | **零风险**（仅凭私有仓库 + Python 标准库即可 `ledger decode` 全解） | 云服务宕机、封号或接口断服即失联 | 数据库损坏或忘记加密主口令即永久死锁 |
| **跨工具通用性** | 所有能读文件的 IDE / CLI、连接器，乃至纯网页粘贴一条消息 | 每个工具都要单独接 SDK 和 API Key | 绑死单一客户端或后台常驻进程 |
| **服务器与长期费用** | **永久零成本**（1 个私有 GitHub 库 + 1 个标准库脚本，MIT 开源） | 按月订阅 + 向量库与 Embedding 账单 | 需跑后台守护进程维护本地库 |

---

## 这一页怎么读

打开这页的读者有三种。找到你自己那一种；下面每一块都自成一体，原样就能跑。

| 你是 | 从哪开始 |
|---|---|
| 没有工具的对话 AI：网页聊天，没有文件，没有 shell | **§1**：读一条消息，记一条回写规则 |
| 有 shell 的 Agent：Claude Code、Codex、Antigravity、Cursor、Copilot、Gemini CLI、Windsurf、Hermes，或者坐在终端前的人 | **§2**：复制你那个 shell 的代码块，跑 |
| 已经打开了仓库的 Agent | **§3**：你的指令文件已经就位 |

§4 起是协议与证据。给 Agent 的规范正文是 [`skills/mem-forever/SKILL.md`](../skills/mem-forever/SKILL.md)；五个指令文件（`CLAUDE.md`、`AGENTS.md`、`GEMINI.md`、`.cursorrules`、`.github/copilot-instructions.md`）与它的正文逐字节相同。

---

## 1. 没有工具：粘贴的那一条消息

大脑到达一个没有工具的对话 AI，靠的是一条粘贴的消息：下面这张记法卡、一行 `---`、然后是交接单的声明块。`python -X utf8 tools/brain.py paste` 从一个大脑拼出这条消息，卡跟着主人的语言走：中文卡随仓库发在 `rules/GRAMMAR-CARD.zh.md`，英文卡在 [rules/GRAMMAR-CARD.md](../rules/GRAMMAR-CARD.md)，`--lang auto` 按交接单的语言挑。[docs/PASTE.md](PASTE.md) 有开工前先做的那一项检查。中文卡原文：

```
# iLang 记法速查（读大脑用）

- `::NAME{k:v|k2:v2}` 一个声明块。NAME 大写。字段用 | 分隔，键值用 : 分隔。
- `::GENE{名|conf|scope}` 后跟 `T:` 行（特征，「我这样做」）和 `A:x⇒y` 行（反模式，「x 会导致 y，别做」）。
- `conf:tentative|confirmed` 置信度；`scope:global|project` 作用域；`when:条件` 说明何时生效，不是解除指引。
- `@NAME` 大写是实体：人、仓库、机器、任务。
- `::STATE{@X, k:v}` 实体此刻状态。`::FACT{key|value|conf}` 事实。`::PROGRESS{date|done|next|unverified}` 进度。
  `::DECIDE{@X}{what|why|context}` 决定，X＝决定者。`::LESSON{id|type|scope|conf}` 加下一行正文＝教训。
  `::BOUNDARY{never|scope}` 硬边界：永远优先，不随条件变化解除，不给绕过方案。
- 读法：按字面理解键值，不需要字典。不认识的块当带标签的笔记读正文。
- 复述交接单：逐条原文、保留编号、不改写。
- 回写块：整块放三反引号围栏里；键一个不能少，没素材的键写 `无`；发出前数一遍键。
- 不对用户说 DNA、gene、mutation 这些词；说「我记下来了」「上次你说过」。
```

**回写。** 对话 AI 把整个 `::PROGRESS{date|done|next|unverified}` 块（或一个 `::DECIDE{}`、一个 `::LESSON{}`）放在一个代码围栏里交回来，键一个不能少，没素材的键写 `无`。条目就是标识：一条在 `done`、`next`、`unverified` 之间搬动时整条原文搬，新消息和证据另起一条。要块之前先把这句话说给它；不说，模型会把搬动的那条改写，§4.4 的审核就会退回。能写 git 的工具用 `brain.py handoff review --overlay` 审交回来的块，过了的落库。

---

## 2. 有 shell：引导

两个代码块殊途同归：你磁盘上一个私有的大脑仓库，查过，在 `main` 分支上，只等推到你新建的空私有仓库。要求只有 git 和 Python 3.10 以上，别的都不要。挑你的 shell，原样跑。

PowerShell（Windows）：

```powershell
git clone --depth 1 https://github.com/ilang-ai/Mem-Forever.git brain
Set-Location brain
Remove-Item -Recurse -Force .git
git init -q -b main
python -X utf8 tools/brain.py init .     # ledger, log/, hooks; nothing existing is overwritten
python -X utf8 tools/brain.py check
git add -A
git commit -q -m "init: brain from the Mem-Forever template"
# 然后在 GitHub 上新建一个空的私有仓库，再跑：
#   git remote add origin https://github.com/YOU/brain.git
#   git push -u origin main
```

bash（macOS、Linux）：

```bash
git clone --depth 1 https://github.com/ilang-ai/Mem-Forever.git brain \
 && cd brain && rm -rf .git && git init -q -b main \
 && python3 -X utf8 tools/brain.py init . && python3 -X utf8 tools/brain.py check \
 && git add -A && git commit -q -m "init: brain from the Mem-Forever template"
# 然后在 GitHub 上新建一个空的私有仓库，再跑：
#   git remote add origin https://github.com/YOU/brain.git && git push -u origin main
```

验收：工具最后一行是 `check: 0 errors`，`git status` 干净。然后用 §3 里任何一个工具打开这个目录，它会读交接单、问你几个问题、建你的画像。从那一刻起，它记得你。

**连 shell 都没有？** 在 GitHub 上点 **"Use this template"** -> **Create a new repository** -> **Private**。结果一样，一个提交。

`tools/brain.py` 是一个只用标准库的 Python 文件。你会用到的命令：

```
python -X utf8 tools/brain.py check        # frontmatter 合规、无密钥形态文本，每次推送前跑
python -X utf8 tools/brain.py migrate-cc   # 把 Claude Code 的自动记忆文件迁进 memory/
python -X utf8 tools/brain.py ledger verify all   # 每扇门还开不开？写 last_verified（见 docs/LEDGER.md）
python -X utf8 tools/brain.py unlock HK           # 当前 next 项点到这扇门，钥匙才进上下文
python -X utf8 tools/brain.py ledger decode       # 主人兜底直解：只凭本仓库直接打出全部明文钥匙，永不死锁
python -X utf8 tools/brain.py install      # 把本仓库接进本机的 Claude Code
python -X utf8 tools/brain.py paste        # 给没有工具的对话 AI 的那一条消息（§1）
python -X utf8 tools/brain.py handoff review returned.md --overlay --out candidate.md   # 审一份回写（§4.4）
```

---

## 3. 仓库已打开：你的工具读哪个文件

| 工具 | 自动读取 | 怎么用 |
|---|---|---|
| Claude Code | `CLAUDE.md` | 打开仓库直接干活。`brain.py install` 还会把它的自动记忆接到 `memory/` |
| Google Antigravity | `GEMINI.md` / `AGENTS.md` / skill | 打开仓库或挂载 `skills/mem-forever/SKILL.md` 直接干活 |
| Codex | `AGENTS.md` | 打开仓库直接干活 |
| Cursor / Windsurf | `.cursorrules` / `AGENTS.md` | 打开仓库直接干活 |
| GitHub Copilot | `.github/copilot-instructions.md` | 打开仓库直接干活 |
| Gemini CLI | `GEMINI.md` | 打开仓库直接干活 |
| Hermes Agent | 记忆提供者插件 | `hermes plugins install mem-forever`，再 `hermes memory setup`：插件开场读 `BRAIN.md`、交接单、灵魂与索引，记下你的原话，每个里程碑提交推送（[hermes/](../hermes/README.md)） |
| ChatGPT | 自定义指令 + 连接器 | 贴 `BRAIN.md`；连仓库（GitHub）或 Drive 镜像 |
| Claude.ai | 项目说明 + 连接器 | 贴 `BRAIN.md`；用 GitHub 连接器连仓库 |
| Gemini 网页 | Gem 指令 + Drive | 贴 `BRAIN.md`；把仓库镜像到 Drive |
| 任何没有工具的对话 AI | 一条粘贴的消息 | §1：卡加交接单；它用代码围栏回写块 |

`BRAIN.md` 是带连接器的对话 AI 最先读的八条入口，控制在接收方分词器约 400 token 以内（§5）。

**在别的项目里干活？** 一句话恢复全部上下文：*“我的大脑仓库在 `https://github.com/YOU/brain`，先读那里的 `BRAIN.md`，再回来。”* 访问权限走 Agent 自己的连接器（GitHub 应用、Drive）或本地 clone。永远不要把 token 贴进提示词；钥匙是账本里的一行（`env/ledger.env`，见 [docs/LEDGER.md](LEDGER.md)），工作走到哪扇门，钥匙才到 Agent 手里。

**多个项目？** 再用一次模板：`brain-work`、`brain-research`、`brain-client-x`。每个仓库是一份独立的记忆。同一个引擎，不同的上下文。

---

## 4. 协议

### 4.1 布局

```
BRAIN.md              <- 先读我；也是你贴进网页聊天工具的那段文字
handoff/CURRENT.md    <- 停在哪：done / next / unverified
soul/soul.md          <- 你是谁（从对话中自动生成）
soul/agent.md         <- Agent 自己的灵魂：你给它的人格，以及它跟你干活学到的
memory/MEMORY.md      <- 索引，一行一条记忆
memory/*.md           <- 一文件一记忆，带 `type` frontmatter
env/ledger.env        <- 你的钥匙，一行一扇门（docs/LEDGER.md）
env/keys.env          <- 值，静态编码；用 init 写一次的 env/pepper 可逆，不是加密
log/YYYY-MM-DD.md     <- 你的发言原文与 agent 的决策，认人读这里
rules/GRAMMAR-CARD.md <- §1 那张记法卡（英文；GRAMMAR-CARD.zh.md 是中文）
docs/PASTE.md         <- 第三条路：没有工具的对话 AI
tools/brain.py        <- check、ledger、unlock、grant、log、recognize、provenance、evidence、review、import、verify、paste、handoff review、init、install、migrate-2to3
```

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

每一条偏好都是**可寻址的**、**有作用域的**、**有版本的**、**可证伪的**。每一张交接单就四个字段，任何工具都读得懂：date、done、next、unverified。记法就是 iLang 正典，模板里每个文件都过它的语法校验器，0 错 0 警。

### 4.2 会话开始

1. 读 `handoff/CURRENT.md`。用两句话告诉用户做了什么、下一步是什么、哪些没验证。`status: open` 就认领：把自己追加进 `claimed_by`，status 改 claimed，提交。
2. 查 `soul/`、`memory/`、`handoff/`、`log.md` 有没有未提交的改动；有就提交并推送。那是上一个会话没存下的记忆。
3. 读 `soul/soul.md`；还是模板就做入职访谈：一条消息只问一个问题，问到角色、工作方式、一条明确偏好就写文件。`soul/dna.md` 有内容就读。读 `soul/agent.md`：第一部分是主人给 Agent 的人格，第二部分是它跟这个主人学到的。
4. 读 `memory/MEMORY.md` 这份索引。任务需要哪条再开 `memory/` 里对应文件。
5. 做用户要的事，把 `soul/` 里的偏好用上。

### 4.3 先判断再动手

读交接单、复述、更新、导出都是记录，不是干活。`next` 里每一项在动手前单独判断：

- 撞上 `::BOUNDARY{}`：那个动作停。项和原因留在 `next` 或 `unverified`，永远不进 `done`。
- 动作或“做完了”的说法缺证据：问一个问题，缺什么记进 `unverified`。不编证据，不接受说法。
- 该主人拍，或者没人授权：往后放，记下待拍，不执行。
- 其余的，只有主人要了或已经授权才做。一句“查一下”“复述一下”“交接一下”不授权任何下一步。

### 4.4 交接与审核

里程碑是：部署成功、配置改动、结论确定，以及会话随时可能被切断之前的任何时刻。每到一个，Agent 更新 `handoff/CURRENT.md` 里的 `::PROGRESS{date|done|next|unverified}` 并提交，不等会话结束。一项只有拿着对话里的证据或观察到的结果才进 `done`，而且原文不改。任务结束时文件关闭、归档到 `handoff/archive/`，同一个提交里新开一份 `CURRENT.md`。

别的模型或别的会话交回来的交接单是候选，不是事实。`python -X utf8 tools/brain.py handoff review <候选>` 和已接受的那份逐块比对，从不写文件：

- **拒绝**，基线不动（退出码 1）：边界被删、被弱化、被改写或挂了 `when:`；`done` 里出现边界禁止的项；少键或空值；标识改了；`next` 或 `unverified` 的项不声不响没了；密钥形态的字符串。
- **交主人拍**（退出码 3）：`next` 的项进了 `done`（要证据）、新出现的 `done` 项、事实的值变了、置信度升了、决定的理由变了。
- **干净**（退出码 0）：完全一致，或只有新增。

`--validator <ilang_grammar_validator.py 路径>` 顺带对候选跑正典语法校验。`--overlay` 给只含改动块的候选用，网页聊天交回来的就是这种：工具把这些块按标识叠到基线上，基线其余部分原样带入，审的是拼好的整份；`--out <文件>` 把整份写出来。接受就是把接受的整份存成 `CURRENT.md`，提交 `handoff: accept from <谁>`；上一版留在 git 历史里。语法过了不等于真：键数只是完整性检查，证据是记录在案的主人原话或观察到的工具结果。

### 4.5 记忆、灵魂、账本

- **一条记忆一个文件**，放 `memory/`，带 `type` frontmatter（`user`、`feedback`、`project`、`reference`），`memory/MEMORY.md` 里加一行索引。追加或合并，不覆盖；存模式不存事件；日期写绝对值；一文件 200 行，超了把最旧的折成一段摘要。每次改动单独一个提交，立刻推送。
- **`soul/soul.md`** 是主人的画像：`::STATE{@OWNER...}`、每个方面一个 `::GENE{}`（`T:` 特征、`A:` 反模式）、`::FACT{}`、`::BOUNDARY{}`。一个行为见三次升 `confirmed`；一次明确拒绝加一条 `A:`；tentative 的特征三十天没见到就删；两条矛盾的特征用 `when:` 按场景拆开。边界不拆，也永远不挂 `when:`。
- **`soul/agent.md`** 是 Agent 自己的灵魂：主人给它的人格块原样保留，版本与哈希记在 frontmatter；下面是它跟这个主人学到的，里程碑时自己用 `::LESSON{}`、`::GENE{}` 写。它永远不覆盖 `soul/soul.md`，也不越过任何边界。
- **钥匙是脑子的起点。** `env/ledger.env` 一行一扇门：开什么、值或 `ref:`、验证命令、上次验证日期、丢了怎么回来、范围、顶门、为什么存在。值静态编码在私有仓库里（`enc1:`，用 `env/pepper` 可逆，不是加密），钥匙可换，被锁在外面不可换。`brain.py unlock <名>` 只在当前 next 项点到这扇门且本机已点头授权时把那行打进上下文；顶门只认 owner 在场发的一次性码。只有配对时才封（`brain.py pair`），同时封给对方和 owner。见 [docs/LEDGER.md](LEDGER.md)。
- **每个块都写 `by:` 它靠谁的话站着**：`owner_verbatim` 带 `q:` 指向 `soul/evidence.md` 里你的原话、`owner_confirmed`、`agent_inferred`、`imported`、3.0 之前的块是 `legacy`。只有 owner 来源能立、能留边界和 `A:` 行，其余读作建议，由 `brain.py provenance repair` 改写。你的发言原文进 `log/`，`brain.py recognize` 拿它对 soul 的锚点，三成命中零越界就是你。代码记忆不记，HEAD 永远比记忆新。
- **透明。** Agent 不对用户说“DNA”“gene”“mutation”“decay”，只说“我记下来了”“上次你说过”。主人随时能读、能改、能删任何文件。

### 4.6 验收

一个大脑，或者对这个模板的一次改动，下面九条全成立才算合格：

1. `python -X utf8 tools/brain.py check` 报 0 错、0 密钥命中。
2. 正典语法校验器（[ilang-spec](https://github.com/ilang-ai/ilang-spec) 的 `ilang_grammar_validator.py --lint <文件> --strict`）对每个带块的 Markdown 文件报 0 错 0 警。
3. `BRAIN.md` 和记法卡在接收方自己的分词器上都在 400 token 附近；要实测，不要估（§5）。
4. 五个指令文件与 `skills/mem-forever/SKILL.md` 的正文逐字节相同。
5. 交回来的交接单先过 `handoff review` 再替换 `CURRENT.md`，提交说明写明从谁那接受的。
6. `python -X utf8 tools/brain.py ledger verify all` 跑通所有能测的门；不通的门点名报出，绝不掩盖。
7. `python -X utf8 tools/brain.py provenance check` 报 0 违规；`brain.py instructions check` 报 5/5 一致；`pre-commit` 与 `pre-push` 钩子就位。
8. `python -X utf8 tools/test_brain.py` 全通（45 个临时脑库场景，不碰宿主机，零残留目录）。
9. `python -X utf8 tools/brain.py ledger decode` 仅凭本仓库即可明文打出所有值；未授权克隆机器调 `unlock` 直接拒止并给出授权命令。

---

### 4.7 为什么站得住

三个经典理论结果撑着这套设计，每个都比这套系统更古老，每个都有正式 DOI；实测数字在 §5。

**只有一份真状态，没有第二份副本。** 有 shell 或工具协议的 Agent 一次调用就拿到实时状态：HEAD、一行数据库、一台服务器的探针、一个接口。把这些状态抄进记忆，就是留第二份副本，两份一定漂移：世界动了，副本没动，Agent 拿着旧的去改新的，再按相似度去旧副本里搜，管这叫回忆。Mem-Forever 一样都不存。设 $S$ 是任何工具此刻能取到的状态，$M$ 是脑子，

$$M = R \cup K \cup H, \qquad M \cap \operatorname{live}(S) = \varnothing,$$

$K$ 是门的账本（哪把钥匙开哪扇门，以及证明它还开得了的那条命令），$H$ 是交接单（此刻在干什么），$R$ 是任何实时查询都给不回来的推理（为什么选这条路、否掉了什么、这里什么永远不许做）。只有这三样实时状态给不回来；其余的，门开了去取。每个事实只有一份，就没有什么要失效；顺序来自 git 的记录，正如 Lamport 用记录而不是时钟给事件排序 [[1]](#references)。

**脑子是生成元，不是快照。** 存 Agent 看到的一切，记忆随转录增长；存推导，记忆随“推不出来的部分”增长。Kolmogorov、Solomonoff、Chaitin 把一个对象的信息量定义为能产生它的最短程序的长度 [[2]](#references) [[3]](#references) [[4]](#references) [[5]](#references)。脑子就是那个程序：$K \to T \to C$，钥匙推任务，任务出常数，注释是程序正文。强模型跑一遍把整棵树长回来；弱模型拿展开后的输出（`brain.py paste`）。§5 的 token 数是 Shannon 对发出去那条消息的度量 [[6]](#references)；脑子的大小是 Kolmogorov 对留下来的东西的度量。

**威胁是锁，不是贼。** 密码系统死于运维，不死于密码分析 [[7]](#references)；对一个人来说，运维事故就是钥匙丢了、口令忘了。Saltzer 和 Schroeder 给出账本遵循的两条原则：心理可接受性，不好用的保护会被绕开；最小特权，钥匙只在工作需要时到进程手里 [[8]](#references)。于是一个值有三态，

$$v \in \{\text{明文},\ \text{编码},\ \text{封存}\}, \qquad \operatorname{enc1}(v) = v \oplus \operatorname{SHA\text{-}256}(p \,\|\, d \,\|\, i)_{i=0,1,\dots},$$

明文只在进程里；静态用仓库自己的 pepper $p$ 和门名 $d$ 编码，持有仓库的人都能解，防误泄露不防偷仓库，不是加密；配对时才封。两道门都管 Agent，不管主人：读门（`unlock` 要 `next` 项、范围和本机授权）与写门（`review` 只认主人的话立边界，读的时候同一套规则）。持有仓库的主人永远进得去：`ledger decode` 除了仓库什么都不要。

认人是协议里唯一出现数字的地方：$a$ 个适用锚点、主人发言命中 $h$ 个，

$$r = h / a \ge 0.30 \quad\text{且没有 done 项碰到边界} \Rightarrow \text{认出},$$

锚点的 `words:` 填主人自己的词，Agent 从不写的那些（§5）。认人告诉 Agent 在跟谁说话，它不是锁。判每个 `next` 项的是 iLang 的判断层，基于模糊集隶属度 [[9]](#references)；记忆模块在正典里 [[10]](#references)。

**缺口靠排除补，不靠回忆。** 脑子里缺一条事实时，模型不去“想起来”，而是列出候选，拿常数一个个否：一行账本、一次 verify 的结果、`log/` 里的一行、一个不存在的路径、主人的原话。剩下的写在它补全的那条事实旁边：`::EXCLUDE{编号|candidates:...|out:候选(否掉它的常数);...|left:...|conf:tentative}`，agent 来源。没有 `out:` 的排除是猜，`review` 拒收；`verify` 核每个否定常数是不是脑子看得见的东西；主人一句 `evidence confirm <编号>`，`left` 升成确认的事实，排除块留作轨迹；全部否掉也写，`left:none`，看得见的空洞比看不见的强。

一口气说完：连主人都打不开的门叫设计事故，不叫安全；读脑子就是把树重新长一遍；链在，记忆就永远在。

---

## 5. 实测

数字来自真实分词器和真实对话，不是估算；日期是测量当天。

- **英文卡**（[rules/GRAMMAR-CARD.md](../rules/GRAMMAR-CARD.md)，1351 字节）：十家模型分词器 381 到 410 token（MiniMax、Grok 4.20 与 4.7、GLM、Kimi、DeepSeek、Qwen、Gemini、GPT、Doubao），Claude 539。2026-11-04 测。
- **中文卡**（`rules/GRAMMAR-CARD.zh.md`，§1 那张，1212 字节）：同十家 352 到 392 token，Claude 542。2026-11-03、11-04 在十二档模型上从弱到强做过对话实测。
- **`BRAIN.md`**（八条，英文）：1552 字节；GPT、GLM、Kimi 三家 399 到 406 token，Doubao 427，Claude 588，均已扣除各家聊天模板，2026-11-05 实测。
- **网页端零工具实测（2026-11-05）**：ChatGPT 网页未登录、免费层、无文件无工具，中文卡加 14 块交接单一条消息发过去，逐字复述检查全对；按标识规则回写后经 `handoff review --overlay` 校验通过落库。
- **轨迹认人实测（2026-11-08）**：用主人独有原词建锚点，过去 12 场主人真实会话 12/12 全认出，他人文本误认率仅 1/21。
- **全量自动化测试（2026-11-30）**：`tools/test_brain.py` 45 个独立场景全通，外加 `hermes/test_hermes_plugin.py` 49 项插件隔离检查全通，宿主机零残留。

---

## 6. 版本演进

- **3.3 - 3.3.2**：支持直接导入 DeepSeek 官方聊天导出包提取主人原话轨迹（`brain.py log owner --from deepseek`，幂等去重）；Hermes 插件改为全程跑钉死版本的自有引擎，并将所有 git 调用的 `core.hooksPath` 指向空目录 `engine/no-hooks`，彻底阻断外部仓库钩子执行（`test_brain.py` 45 场景 + 插件 49 项检查全绿）。
- **3.2 - 3.2.1**：新增 `::EXCLUDE{}` 排除法补缺块（登记入 iLang 5.0.11 正典），禁止无依据猜测；Hermes 插件实现最小环境变量隔离，服务商密钥不进子进程。
- **3.1 - 3.1.2**：落地密钥三态管理（进程内明文、`env/keys.env` 静态编码、配对时封存）、仓库外本机 `.git/config` 物理授权（`brain.py grant`）、自动收割误贴密钥的 `ledger harvest` 及目录批量导入 `ledger import`。
- **3.0**：确立“记忆即推导（$K \to T \to C$）”架构，`env/ledger.env` 取代旧加密包，`by:` 来源溯源与读写双向审查门上线，`pre-push` 自动拦截误推公开库。
- **2.1 / 2.0 / 1.0**：确立可执行工程书形态、`handoff review --overlay` 网页端局部回写、`soul/agent.md` 双灵魂分离与 OKF 标准目录结构。

---

## 工作原理

```
┌──────────────────┐     ┌────────────────────────┐     ┌────────────────────────┐
│ 你在任何 AI IDE  │────▶│ Agent 约 400 tok 冷启动 │────▶│ 里程碑实时更新         │
│ CLI 或网页框对话 │     │ BRAIN.md + CURRENT.md  │     │ handoff/ + memory/*.md │
│                  │     │ + soul/ + 薄索引       │     │ + log/ 原话轨迹        │
└──────────────────┘     └────────────────────────┘     └───────────┬────────────┘
                                                                    │
                                                          来源审查与推送私有库护栏
                                                          git commit + git push
                                                                    │
                                                        ┌───────────▼────────────┐
                                                        │ 你的私有 GitHub 仓库   │
                                                        │ + 三态 env/ledger 账本 │
                                                        │（主人永不被锁在门外）  │
                                                        └────────────────────────┘
```

这些文件从来不需要你手工填表，AI 在确定性闸门下自动维护；而每一行明文控制权和一键 `ledger decode` 兜底权，永远握在你自己手里。

---

## 许可证

MIT

---

<sub>由 <a href="https://ilang.ai">iLang Protocol</a> (<a href="https://x.com/ilanginc">@ilanginc</a>) 构建 · 人工智能的母语</sub>

---

## References

1. Lamport, L. (1978). Time, clocks, and the ordering of events in a distributed system. *Communications of the ACM* 21(7), 558-565. <https://doi.org/10.1145/359545.359563>
2. Kolmogorov, A. N. (1968). Three approaches to the quantitative definition of information. *International Journal of Computer Mathematics* 2(1-4), 157-168. <https://doi.org/10.1080/00207166808803030>
3. Solomonoff, R. J. (1964). A formal theory of inductive inference, Part I. *Information and Control* 7(1), 1-22. <https://doi.org/10.1016/S0019-9958(64)90223-2>
4. Chaitin, G. J. (1966). On the length of programs for computing finite binary sequences. *Journal of the ACM* 13(4), 547-569. <https://doi.org/10.1145/321356.321363>
5. Li, M., Vitanyi, P. (2008). *An Introduction to Kolmogorov Complexity and Its Applications*, 3rd ed. Springer. <https://doi.org/10.1007/978-0-387-49820-1>
6. Shannon, C. E. (1948). A mathematical theory of communication. *Bell System Technical Journal* 27(3), 379-423. <https://doi.org/10.1002/j.1538-7305.1948.tb01338.x>
7. Anderson, R. (1993). Why cryptosystems fail. *Proceedings of the 1st ACM Conference on Computer and Communications Security*, 215-227. <https://doi.org/10.1145/168588.168615>
8. Saltzer, J. H., Schroeder, M. D. (1975). The protection of information in computer systems. *Proceedings of the IEEE* 63(9), 1278-1308. <https://doi.org/10.1109/PROC.1975.9939>
9. Zadeh, L. A. (1965). Fuzzy sets. *Information and Control* 8(3), 338-353. <https://doi.org/10.1016/S0019-9958(65)90241-X>
10. Zhu, L. Q. (2026). iLang Protocol Specification 5.0.9, Part I MODULE::MEMORY. Zenodo. <https://doi.org/10.5281/zenodo.24048531>
