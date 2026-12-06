<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img src="assets/banner-light.svg" alt="Mem-Forever: Merkt sich alles. Kein Kontextverfall. Mühelose Sicherheit. Der Eigentümer wird niemals ausgesperrt." width="100%">
</picture>

# Mem-Forever · Persistentes Gedächtnis für KI-Agenten

### *Merkt sich alles. Wird durch viel Wissen niemals träge. Sicherheit ohne Reibung. Und vor allem: Der Eigentümer wird niemals ausgesperrt.*

[![Stars](https://img.shields.io/github/stars/ilang-ai/Mem-Forever?style=for-the-badge&color=d4a858&labelColor=0b0f1a)](https://github.com/ilang-ai/Mem-Forever/stargazers)
[![Release](https://img.shields.io/badge/release-v3.3.2-d4a858?style=for-the-badge&labelColor=0b0f1a)](https://github.com/ilang-ai/Mem-Forever/releases)
[![Tests](https://img.shields.io/github/actions/workflow/status/ilang-ai/Mem-Forever/tests.yml?branch=main&style=for-the-badge&label=Tests&labelColor=0b0f1a)](https://github.com/ilang-ai/Mem-Forever/actions)
[![Protocol](https://img.shields.io/badge/protocol-iLang_v5.0-1e3a8a?style=for-the-badge&labelColor=0b0f1a)](https://ilang.ai)
[![License](https://img.shields.io/badge/license-MIT-d4a858?style=for-the-badge&labelColor=0b0f1a)](../LICENSE)
[![X](https://img.shields.io/badge/X-@ilanginc-0b0f1a?style=for-the-badge&logo=x&logoColor=d4a858)](https://x.com/ilanginc)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.22865160.svg)](https://doi.org/10.5281/zenodo.22865160)

**[Landingpage](https://ilang-ai.github.io/Mem-Forever/)** · **[Als Vorlage nutzen (Privates Repo)](https://github.com/new?template_name=Mem-Forever&template_owner=ilang-ai)** · **[Vollständiges Engineering-Handbuch (English)](../README.md)**

[English](../README.md) | [中文](README.zh.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Español](README.es.md) | [Français](README.fr.md) | **Deutsch** | [Português](README.pt.md) | [Русский](README.ru.md) | [العربية](README.ar.md) | [हिन्दी](README.hi.md)

</div>

---

> **Jedes KI-Werkzeug vergisst Sie, sobald sich das Fenster schließt. Die meisten „KI-Memory-Plugins“ lösen dieses Problem, indem sie drei schlimmere schaffen: Sie stopfen alte Gesprächsprotokolle in den Prompt, bis das Modell unpräzise wird, lagern Schlüssel in fremde Clouds aus oder sperren Zugangsdaten in Tresore, die am Ende den Eigentümer selbst aussperren.**
>
> **Mem-Forever (v3.3)** ist eine Git-native Gedächtnisschicht auf Basis des [iLang v5.0](https://ilang.ai)-Protokolls. Ein einziges privates Git-Repository dient als portables Gehirn Ihres Agenten über **Claude Code, Codex, Google Antigravity, Cursor, Gemini CLI, GitHub Copilot, Windsurf, Hermes Agent** und sogar **werkzeuglose Web-Chats** hinweg.

---

## Warum Mem-Forever? Vier Algorithmische Durchbrüche

### 1. Merkt sich dauerhaft alles (Generative Kolmogorow-Ableitung `K -> T -> C`)
Statt rohe Chatverläufe oder verlustbehaftete Vektor-Embeddings anzuhäufen, speichert Mem-Forever das **kürzeste Programm, das Ihre Arbeitsumgebung rekonstruiert**:
- **Türen-Hauptbuch (`K`, `env/ledger.env`)**: Jeder Server, jede API, jedes Repository und jeder Schlüssel belegt eine Zeile mit ausführbarem Prüfkommando (`verify`) und Wiederherstellungsweg.
- **Meilenstein-Übergabe (`H`, `handoff/CURRENT.md`)**: Vier deterministische Felder (`date | done | next | unverified`), die bei jedem erreichten Meilenstein sofort committet werden, nicht erst am Sitzungsende. Bei Terminalabsturz, Modellwechsel oder Rechnerwechsel setzt der nächste Agent exakt am letzten Schritt an.
- **Irreduzible Begründungen und Ausschlussverfahren (`R`, `soul/` + `memory/` + `log/`)**: Bewahrt Ihren Originalwortlaut (`log/`, inklusive DeepSeek-Export), bestätigte Arbeitsmuster (`::GENE`), Entscheidungen (`::DECIDE`) und harte Grenzen (`::BOUNDARY`). Fehlende Fakten werden über `::EXCLUDE` per **deterministischem Ausschluss** anhand geprüfter Konstanten geschlossen statt halluziniert.

### 2. Wird durch viel Erinnerung niemals dumm (`~400 Token` konstanter Start + Null veraltete Kopien)
Warum verlieren RAG- und Vektorspeicher-Agenten mit der Zeit an Schärfe? Weil sie bei jeder Anfrage tausende alte Token einspeisen und veraltete Codebeschreibungen mit aktuellem Code vermischen.
- **Strikte Trennung vom Live-Zustand ($M \cap \operatorname{live}(S) = \varnothing$)**: Mem-Forever speichert **niemals** Dateipfade, Funktionslogik oder Live-Serverzustände im Gedächtnis. Der Ist-Zustand wird direkt aus `HEAD` oder per Live-Probe gelesen; das Gedächtnis behält ausschließlich Wissen, das `HEAD` nicht liefern kann (warum ein Ansatz verworfen wurde, wer entschieden hat, welcher Schlüssel öffnet). Ohne Zweitkopie vergiftet niemals eine alte Notiz neuen Code.
- **O(1)-Bootloader und bedarfsgesteuertes Nachladen**: Jede Sitzung startet mit `BRAIN.md` (**gemessene ~400 Token** über zehn Tokenizer hinweg) sowie einem einzeiligen Index (`memory/MEMORY.md`). Einzelne Themendateien (`<= 200` Zeilen, automatische Faltung) und Schlüssel (`brain.py unlock`) gelangen **nur dann** in den Kontext, wenn ein aktiver `next`-Punkt sie benennt. Unbestätigte Annahmen verfallen nach 30 bis 90 Tagen, verwaiste Konstanten erkennt `brain.py verify`. Zehn Jahre Projektwissen kosten beim Start dieselben ~400 Token wie Tag eins.

### 3. Reibungslose Sicherheit ohne Aufwand (Drei-Zustands-Geheimnisse + Lokale Maschinenfreigaben außerhalb des Repos)
Keine Cloud-Server, keine externen Vektordatenbanken, keine fremden Python-Pakete und null Telemetrie.
- **Drei Zustände pro Geheimnis (`plain` / `encoded` / `sealed`)**: Schlüssel liegen nur innerhalb des laufenden Prozesses im Klartext (`plain`) vor; ruhend (`env/keys.env`) sind sie mit dem Repository-eigenen `env/pepper` per SHA-256-Keystream codiert (`enc1:`), geschützt vor `grep`, Screenshots, Logs und versehentlichem Einfügen; mit `age` versiegelt (`sealed`) werden sie nur beim externen Pairing (`brain.py pair`). Versehentlich in Notizen eingefügte Schlüssel blockieren keinen Commit: `brain.py ledger harvest` überführt sie automatisch ins Hauptbuch und setzt `{{DOOR}}`-Platzhalter.
- **Physische Maschinenfreigaben außerhalb des Repositorys (Out-of-Band Machine Grants)**: `brain.py unlock` übergibt einen Schlüssel **nur**, wenn eine aktive `next`-Aufgabe diese Tür im deklarierten `scope` nennt **und** die lokale `.git/config` genau dieser Maschine `brain.grant.<DOOR>` enthält. Da die Freigabe außerhalb des Repositorys liegt, kann weder ein Klon noch eine Prompt-Injection sie fälschen oder mitnehmen. Kritische Türen (`root`, Zahlung, DNS, Registrar) verlangen stets einen Einmalcode (`otp`) des Eigentümers.
- **Herkunftsnachweis und Hook-Isolierung**: Jeder Block trägt seine Quelle (`by: owner_verbatim | owner_confirmed | agent_inferred | imported`). Agenten und Importe können ein `::BOUNDARY` weder löschen noch aufweichen. Der `pre-push`-Hook prüft per GitHub-/Gitee-API, ob das Ziel privat ist, und das Hermes-Plugin nutzt eine fixierte Engine mit leerem Hook-Verzeichnis (`core.hooksPath = engine/no-hooks`).

### 4. Das Wichtigste: Der Eigentümer wird NIEMALS ausgesperrt (Absolute Eigentümer-Souveränität)
Nach Ross Andersons Sicherheitsprinzip gilt: **Eine Tür, die sich für ihren Eigentümer nicht öffnet, ist ein Konstruktionsfehler, keine Sicherheit**. Klassische Tresore und starre KI-Sperren schließen regelmäßig ihren eigenen Schöpfer aus, sobald eine Passphrase fehlt oder ein Modell blockiert.
- **Alle Schranken gelten für den Agenten, niemals für den Eigentümer**: Scopes, Maschinenfreigaben, OTP und Schreibprüfungen zähmen die KI, niemals Sie.
- **Sofortige Wiederherstellung ohne Passphrase**: Mit nichts weiter als Ihrem privaten Git-Repository und der Standardbibliothek von Python 3.10+ gibt `python -X utf8 tools/brain.py ledger decode` sämtliche Schlüssel sofort im Klartext aus. Null Master-Passwörter, null Drittanbieter-Tools, null Zweitgeräte und **null LLM-Beteiligung im Rettungsweg**.
- **Garantierter Eigentümer-Empfänger und geprüfte Notfallwege**: Jedes `brain.py pair`-Paket verschlüsselt automatisch auch für den öffentlichen Schlüssel des Eigentümers (`vault/recipients.txt`), und jede Zeile im Hauptbuch nennt einen geprüften `recover:`-Weg.
- **Sprachspur-Erkennung ist niemals ein Schloss**: `brain.py recognize` erkennt den Eigentümer anhand eigener Wortanker in `log/` (`r >= 0.30`, 12/12 Sitzungen im Test erkannt) ganz ohne Passwort und sperrt niemals den direkten Dateizugriff.

---

## Architekturvergleich

| Merkmal | Mem-Forever (v3.3) | Cloud- / Vektorspeicher (Mem0, Zep) | Lokale SQLite- / Log-Plugins |
|---|---|---|---|
| **Gedächtnisprinzip** | Kolmogorow-Ableitung (`K -> T -> C`) + Meilensteine + `::EXCLUDE` | Verlustbehaftete Vektor-Chunks + Ähnlichkeit | Rohe Sitzungslogs / Stichwortsuche |
| **Kontextlast nach 1.000 Sitzungen** | **Konstant ~400 Token** beim Start; Lazy Loading | Wachsende Chunk-Flut und Suchrauschen | Wächst linear; Kontextverfall |
| **Vergiftung durch alten Code** | **Null** ($M \cap \operatorname{live}(S) = \varnothing$; Code bleibt in `HEAD`) | Häufig (alte Code-Snippets überlagern `HEAD`) | Häufig (veraltete Pfade bleiben hängen) |
| **Server- und Schlüsselgedächtnis** | Integriertes 3-Zustands-`env/ledger.env` + lokale Maschinenfreigabe | Hohes Risiko bei Schlüsseln in der Cloud | Fehlt oder manuelle `.env`-Dateien |
| **Schutz gegen Prompt-Injection** | `by:owner_verbatim`-Nachweis + Lese-/Schreib-Gate | Keiner (Injektionen überschreiben Fakten) | Schwach oder nicht vorhanden |
| **Aussperrrisiko für Eigentümer** | **Null** (`ledger decode` braucht nur Repo + Python-Stdlib) | Ausfall des Cloud-Anbieters / API-Sperre | Defekte DB oder verlorene Passphrase |
| **Werkzeugübergreifend** | Jede dateilesende IDE/CLI, Konnektoren oder 1 eingefügte Nachricht | Eigenes SDK + API-Schlüssel je Tool nötig | An einzelne App oder Daemon gebunden |
| **Infrastruktur & Kosten** | **Dauerhaft kostenlos** (1 privates GitHub-Repo + 1 `.py`-Datei, MIT) | Monatsabo + Embedding-/Vektorkosten | Hintergrunddienst + lokale DB-Pflege |

---

## Schnellstart

### Weg A: Einrichtung per Terminal (empfohlen)

Voraussetzung sind lediglich Git und Python 3.10 oder neuer.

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
# Erstellen Sie anschließend ein leeres PRIVATES Repository auf GitHub:
#   git remote add origin https://github.com/YOU/brain.git
#   git push -u origin main
```

**bash (macOS / Linux):**

```bash
git clone --depth 1 https://github.com/ilang-ai/Mem-Forever.git brain \
 && cd brain && rm -rf .git && git init -q -b main \
 && python3 -X utf8 tools/brain.py init . && python3 -X utf8 tools/brain.py check \
 && git add -A && git commit -q -m "init: brain from the Mem-Forever template"
# Erstellen Sie anschließend ein leeres PRIVATES Repository auf GitHub:
#   git remote add origin https://github.com/YOU/brain.git && git push -u origin main
```

**Ohne Terminal?** Klicken Sie auf GitHub oben rechts auf **"Use this template"** -> **Create a new repository** -> **Private**.

### Weg B: Wichtige Befehle

```text
python -X utf8 tools/brain.py check               # Prüft OKF-Frontmatter und lose Geheimnisse
python -X utf8 tools/brain.py ledger verify all   # Prüft für jede Tür, ob der Zugang weiterhin funktioniert
python -X utf8 tools/brain.py grant --all         # Erteilt Freigabe für Standardtüren auf dieser Maschine (git config)
python -X utf8 tools/brain.py unlock HK           # Lädt Schlüssel nur bei aktiver Nennung unter next
python -X utf8 tools/brain.py ledger decode       # Direktzugriff des Eigentümers: alle Schlüssel im Klartext ausgeben
python -X utf8 tools/brain.py paste               # Erzeugt eine kompakte Nachricht für werkzeuglose Web-Chats
python -X utf8 tools/brain.py handoff review returned.md --overlay --out candidate.md
```

---

## Unterstützte Werkzeuge

| Werkzeug | Liest automatisch | Start |
|---|---|---|
| Claude Code | `CLAUDE.md` | Repository öffnen und loslegen. `brain.py install` verknüpft den Auto-Speicher |
| Google Antigravity | `GEMINI.md` / `AGENTS.md` / Skill | Repository öffnen oder `skills/mem-forever/SKILL.md` einbinden |
| Codex | `AGENTS.md` | Repository öffnen und loslegen |
| Cursor / Windsurf | `.cursorrules` / `AGENTS.md` | Repository öffnen und loslegen |
| GitHub Copilot | `.github/copilot-instructions.md` | Repository öffnen und loslegen |
| Gemini CLI | `GEMINI.md` | Repository öffnen und loslegen |
| Hermes Agent | Memory-Provider-Plugin | `hermes plugins install mem-forever`, danach `hermes memory setup` ([hermes/](../hermes/README.md)) |
| ChatGPT / Claude.ai / Gemini Web | `BRAIN.md` + Konnektor | `BRAIN.md` in die Anweisungen einfügen und GitHub oder Drive verbinden |
| Jeder Web-Chat ohne Werkzeuge | Eine eingefügte Nachricht | Ausgabe von `brain.py paste` einfügen und Codeblock zurückerhalten |

---

## Beispiel für iLang-Blöcke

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

Die vollständige Protokollspezifikation, mathematische Grundlagen, Messwerte auf zehn Tokenizern sowie alle 45 Testszenarien und 49 Hermes-Plugin-Prüfungen finden Sie im englischen Engineering-Handbuch [README.md](../README.md).

---

## Zitierung und Lizenz

- Zitierung: [CITATION.cff](../CITATION.cff) · Zenodo Concept DOI: [10.5281/zenodo.22865160](https://doi.org/10.5281/zenodo.22865160)
- Lizenz: MIT

---

<sub>Entwickelt von <a href="https://ilang.ai">iLang Protocol</a> (<a href="https://x.com/ilanginc">@ilanginc</a>) · Die Muttersprache künstlicher Intelligenz</sub>
