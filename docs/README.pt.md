<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img src="assets/banner-light.svg" alt="Mem-Forever: Lembra de tudo. Zero degradação de contexto. Segurança sem atrito. O proprietário nunca fica trancado para fora." width="100%">
</picture>

# Mem-Forever · Memória Persistente para Agentes de IA

### *Lembra de tudo. Nunca perde inteligência por lembrar demais. Segurança sem esforço. E o principal: o dono jamais fica trancado para fora.*

[![Stars](https://img.shields.io/github/stars/ilang-ai/Mem-Forever?style=for-the-badge&color=d4a858&labelColor=0b0f1a)](https://github.com/ilang-ai/Mem-Forever/stargazers)
[![Release](https://img.shields.io/badge/release-v3.3.2-d4a858?style=for-the-badge&labelColor=0b0f1a)](https://github.com/ilang-ai/Mem-Forever/releases)
[![Tests](https://img.shields.io/github/actions/workflow/status/ilang-ai/Mem-Forever/tests.yml?branch=main&style=for-the-badge&label=Tests&labelColor=0b0f1a)](https://github.com/ilang-ai/Mem-Forever/actions)
[![Protocol](https://img.shields.io/badge/protocol-iLang_v5.0-1e3a8a?style=for-the-badge&labelColor=0b0f1a)](https://ilang.ai)
[![License](https://img.shields.io/badge/license-MIT-d4a858?style=for-the-badge&labelColor=0b0f1a)](../LICENSE)
[![X](https://img.shields.io/badge/X-@ilanginc-0b0f1a?style=for-the-badge&logo=x&logoColor=d4a858)](https://x.com/ilanginc)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.22865160.svg)](https://doi.org/10.5281/zenodo.22865160)

**[Página Oficial](https://ilang-ai.github.io/Mem-Forever/)** · **[Usar Este Modelo (Repositório Privado)](https://github.com/new?template_name=Mem-Forever&template_owner=ilang-ai)** · **[Livro de Engenharia Completo (English)](../README.md)**

[English](../README.md) | [中文](README.zh.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Español](README.es.md) | [Français](README.fr.md) | [Deutsch](README.de.md) | **Português** | [Русский](README.ru.md) | [العربية](README.ar.md) | [हिन्दी](README.hi.md)

</div>

---

> **Toda ferramenta de IA esquece você assim que a janela se fecha. A maioria dos plugins de "memória de IA" tenta resolver isso criando três problemas piores: entopem o contexto com históricos antigos até deixar o modelo confuso, enviam chaves sensíveis para nuvens de terceiros ou trancam credenciais em cofres criptografados que acabam bloqueando o próprio dono.**
>
> **Mem-Forever (v3.3)** é um motor de memória persistente nativo em Git construído sobre o protocolo [iLang v5.0](https://ilang.ai). Um único repositório Git privado funciona como o cérebro portátil do seu agente no **Claude Code, Codex, Google Antigravity, Cursor, Gemini CLI, GitHub Copilot, Windsurf, Hermes Agent** e até em **chats web sem ferramentas**.

---

## Por que Mem-Forever? Quatro Avanços Algorítmicos

### 1. Lembra de tudo permanentemente (Derivação Gerativa de Kolmogorov `K -> T -> C`)
Em vez de acumular transcrições brutas ou vetores com perda, o Mem-Forever armazena o **menor programa capaz de reconstruir seu ambiente de trabalho**:
- **Livro-Razão de Portas (`K`, `env/ledger.env`)**: Cada servidor, API, repositório e chave que seu agente pode acessar ocupa uma linha com comando executável de verificação (`verify`) e rota de recuperação.
- **Passagem de Bastão por Marcos (`H`, `handoff/CURRENT.md`)**: Quatro campos determinísticos (`date | done | next | unverified`) gravados a cada marco concluído, sem esperar o fim da sessão. Em caso de queda do terminal, troca de modelo ou mudança de computador, o próximo agente retoma exatamente de onde parou.
- **Raciocínio Irredutível e Eliminação (`R`, `soul/` + `memory/` + `log/`)**: Preserva suas palavras exatas (`log/`, incluindo exportação do DeepSeek), padrões confirmados (`::GENE`), decisões (`::DECIDE`) e limites rígidos (`::BOUNDARY`). Quando falta um fato, `::EXCLUDE` fecha a lacuna por **eliminação determinística** contra constantes verificadas, nunca por suposição.

### 2. Nunca fica confuso por lembrar demais (Inicialização fixa em `~400 tokens` + Zero cópias obsoletas)
Por que agentes baseados em RAG e bancos vetoriais perdem precisão ao longo dos meses? Porque injetam milhares de tokens antigos em cada prompt e guardam descrições vencidas de código que já mudou.
- **Separação estrita do estado vivo ($M \cap \operatorname{live}(S) = \varnothing$)**: O Mem-Forever **jamais** copia caminhos de arquivos, comportamento de funções ou estado atual de servidores na memória. O estado vivo é lido diretamente do `HEAD` ou de sondas ativas; a memória guarda apenas o que o `HEAD` não informa (por que um caminho foi descartado, quem aprovou, qual chave abre o host). Sem segunda cópia, memórias antigas nunca contaminam o código novo.
- **Entrada O(1) e carregamento sob demanda**: Toda sessão inicia lendo apenas `BRAIN.md` (**medido em ~400 tokens** em dez tokenizadores) e um índice de uma linha por arquivo (`memory/MEMORY.md`). Arquivos específicos (`<= 200` linhas, dobrados automaticamente) e chaves (`brain.py unlock`) entram no contexto **somente quando uma tarefa ativa em `next` os menciona**. Inferências provisórias expiram em 30 a 90 dias e `brain.py verify` limpa constantes órfãs. Dez anos de histórico custam os mesmos ~400 tokens do primeiro dia.

### 3. Segurança sem atrito nem dor de cabeça (Segredos em três estados + Permissões físicas fora do repositório)
Zero servidores em nuvem, zero bancos vetoriais externos, zero pacotes Python de terceiros e zero telemetria.
- **Três estados de valor (`plain` / `encoded` / `sealed`)**: As chaves ficam em texto puro (`plain`) apenas dentro do processo em execução; em repouso (`env/keys.env`) ficam codificadas (`enc1:` via fluxo SHA-256 com `env/pepper` do próprio repositório) contra vazamentos em `grep`, capturas de tela, logs e colagens; e só recebem criptografia `age` (`sealed`) ao parear com receptores externos (`brain.py pair`). Se colar uma chave por engano em uma nota, `brain.py ledger harvest` a recolhe automaticamente para o livro-razão e insere `{{DOOR}}`.
- **Permissões por máquina fora do repositório (Out-of-Band Machine Grants)**: `brain.py unlock` só libera uma chave ao agente quando uma tarefa ativa em `next` aponta para aquela porta dentro do `scope` declarado **e** o `.git/config` local daquela máquina física possui `brain.grant.<DOOR>`. Como a permissão mora fora do repositório, nem clones nem injeções de prompt conseguem falsificá-la ou levá-la embora. Portas críticas (`root`, pagamento, DNS, registro de domínio) exigem sempre um código descartável (`otp`) emitido pelo proprietário.
- **Rastreabilidade de origem e isolamento de hooks**: Todo bloco declara sua autoria (`by: owner_verbatim | owner_confirmed | agent_inferred | imported`). Nenhum agente ou importação pode apagar ou enfraquecer um `::BOUNDARY`. O hook `pre-push` consulta as APIs do GitHub e Gitee para impedir envio acidental a repositórios públicos, e o plugin Hermes roda um motor fixo com hooks do repositório desativados (`core.hooksPath = engine/no-hooks`).

### 4. O mais importante: o proprietário NUNCA fica trancado para fora (Soberania Absoluta do Proprietário)
Seguindo a lei operacional de Ross Anderson, **uma porta que não abre para o seu dono é uma falha de projeto, não segurança**. Cofres tradicionais e travas rígidas de IA frequentemente deixam o próprio criador trancado para fora quando uma senha é esquecida ou o modelo se recusa a ajudar.
- **Todas as travas controlam a IA, nunca o humano**: Escopos, permissões locais, OTP e revisões de escrita limitam o agente, jamais você.
- **Recuperação em um segundo sem senha mestra**: Tendo apenas seu repositório Git privado e a biblioteca padrão do Python 3.10+, executar `python -X utf8 tools/brain.py ledger decode` exibe todas as chaves em texto claro imediatamente. Zero senhas para decorar, zero binários externos, zero segundo dispositivo e **zero dependência de raciocínio LLM no resgate**.
- **Chave do dono sempre incluída e rotas de resgate verificadas**: Todo pacote `brain.py pair` inclui automaticamente a chave pública do proprietário (`vault/recipients.txt`), e cada porta registra um caminho alternativo (`recover:`) testado por `ledger verify all`.
- **Reconhecimento por trajetória nunca funciona como cadeado**: `brain.py recognize` identifica o dono pelas âncoras naturais de escrita em `log/` (`r >= 0.30`, 12/12 sessões reconhecidas nos testes) sem senhas, sem jamais restringir seu acesso direto aos arquivos Markdown.

---

## Comparativo de Arquitetura

| Dimensão | Mem-Forever (v3.3) | Memória em Nuvem / Vetorial (Mem0, Zep) | Plugins SQLite / Logs Locais |
|---|---|---|---|
| **Algoritmo de memória** | Derivação de Kolmogorov (`K -> T -> C`) + marcos + eliminação `::EXCLUDE` | Fragmentos vetoriais com perda + similaridade | Acúmulo de logs / busca textual |
| **Custo após 1.000 sessões** | **Fixo em ~400 tokens** na abertura; carga sob demanda | Injeção crescente de trechos e ruído | Cresce com o histórico; degrada o modelo |
| **Poluição por código antigo** | **Zero** ($M \cap \operatorname{live}(S) = \varnothing$; código vem do `HEAD`) | Frequente (trechos velhos conflitam com `HEAD`) | Frequente (caminhos antigos persistem) |
| **Memória de servidores e chaves** | `env/ledger.env` em 3 estados + permissão local por máquina | Alto risco ao subir chaves para a nuvem | Inexistente ou `.env` manual |
| **Defesa contra prompt injection** | Origem `by:owner_verbatim` + dupla barreira leitura/escrita | Nenhuma (texto injetado sobrescreve fatos) | Fraca ou inexistente |
| **Risco de bloqueio do dono** | **Zero** (`ledger decode` exige só o repo + Python padrão) | Queda do provedor ou bloqueio de conta | Banco corrompido ou senha perdida |
| **Portabilidade entre ferramentas** | Qualquer IDE/CLI que leia arquivos, conectores ou 1 mensagem colada | Exige SDK e API key em cada ferramenta | Preso a um único app ou daemon |
| **Infraestrutura e custo** | **Gratuito para sempre** (1 repo GitHub privado + 1 `.py`, MIT) | Assinatura mensal + custos de embeddings | Processo em segundo plano + banco local |

---

## Início Rápido

### Opção A: Inicialização via terminal (recomendado)

Requer apenas Git e Python 3.10 ou superior.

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
# Crie um repositório PRIVADO vazio no GitHub e execute:
#   git remote add origin https://github.com/YOU/brain.git
#   git push -u origin main
```

**bash (macOS / Linux):**

```bash
git clone --depth 1 https://github.com/ilang-ai/Mem-Forever.git brain \
 && cd brain && rm -rf .git && git init -q -b main \
 && python3 -X utf8 tools/brain.py init . && python3 -X utf8 tools/brain.py check \
 && git add -A && git commit -q -m "init: brain from the Mem-Forever template"
# Crie um repositório PRIVADO vazio no GitHub e execute:
#   git remote add origin https://github.com/YOU/brain.git && git push -u origin main
```

**Sem terminal?** Clique em **"Use this template"** -> **Create a new repository** -> **Private** no GitHub.

### Opção B: Comandos principais

```text
python -X utf8 tools/brain.py check               # Valida frontmatter OKF e ausência de segredos expostos
python -X utf8 tools/brain.py ledger verify all   # Testa se todas as portas registradas continuam abrindo
python -X utf8 tools/brain.py grant --all         # Autoriza portas padrão nesta máquina física (git config)
python -X utf8 tools/brain.py unlock HK           # Revela a chave apenas quando um item ativo em next a solicita
python -X utf8 tools/brain.py ledger decode       # Resgate direto do dono: imprime todas as chaves usando só o repo
python -X utf8 tools/brain.py paste               # Gera uma mensagem única para chats web sem ferramentas
python -X utf8 tools/brain.py handoff review returned.md --overlay --out candidate.md
```

---

## Ferramentas Compatíveis

| Ferramenta | Leitura automática | Como usar |
|---|---|---|
| Claude Code | `CLAUDE.md` | Abra o repositório e comece. `brain.py install` integra sua memória automática |
| Google Antigravity | `GEMINI.md` / `AGENTS.md` / skill | Abra o repositório ou monte `skills/mem-forever/SKILL.md` |
| Codex | `AGENTS.md` | Abra o repositório e comece |
| Cursor / Windsurf | `.cursorrules` / `AGENTS.md` | Abra o repositório e comece |
| GitHub Copilot | `.github/copilot-instructions.md` | Abra o repositório e comece |
| Gemini CLI | `GEMINI.md` | Abra o repositório e comece |
| Hermes Agent | Plugin provedor de memória | `hermes plugins install mem-forever` e depois `hermes memory setup` ([hermes/](../hermes/README.md)) |
| ChatGPT / Claude.ai / Gemini Web | `BRAIN.md` + conector | Cole `BRAIN.md` nas instruções e conecte o GitHub ou Drive |
| Qualquer chat web sem ferramentas | Uma mensagem colada | Cole a saída de `brain.py paste` e receba os blocos atualizados |

---

## Exemplos de Blocos iLang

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

Para a especificação completa do protocolo, provas matemáticas, medições em dez tokenizadores e os 45 cenários de teste + 49 verificações Hermes, consulte o livro de engenharia em inglês [README.md](../README.md).

---

## Citação e Licença

- Citação: [CITATION.cff](../CITATION.cff) · Zenodo Concept DOI: [10.5281/zenodo.22865160](https://doi.org/10.5281/zenodo.22865160)
- Licença: MIT

---

<sub>Construído por <a href="https://ilang.ai">iLang Protocol</a> (<a href="https://x.com/ilanginc">@ilanginc</a>) · A linguagem nativa da inteligência artificial</sub>
