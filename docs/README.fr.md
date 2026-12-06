<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img src="assets/banner-light.svg" alt="Mem-Forever : Se souvient de tout. Zéro dégradation du contexte. Sécurité sans friction. Le propriétaire n'est jamais enfermé dehors." width="100%">
</picture>

# Mem-Forever · Mémoire Persistante pour Agents IA

### *Se souvient de tout. Ne devient jamais confus en accumulant des souvenirs. Sécurité sans effort. Et surtout : le propriétaire n'est jamais enfermé dehors.*

[![Stars](https://img.shields.io/github/stars/ilang-ai/Mem-Forever?style=for-the-badge&color=d4a858&labelColor=0b0f1a)](https://github.com/ilang-ai/Mem-Forever/stargazers)
[![Release](https://img.shields.io/badge/release-v3.3.2-d4a858?style=for-the-badge&labelColor=0b0f1a)](https://github.com/ilang-ai/Mem-Forever/releases)
[![Tests](https://img.shields.io/github/actions/workflow/status/ilang-ai/Mem-Forever/tests.yml?branch=main&style=for-the-badge&label=Tests&labelColor=0b0f1a)](https://github.com/ilang-ai/Mem-Forever/actions)
[![Protocol](https://img.shields.io/badge/protocol-iLang_v5.0-1e3a8a?style=for-the-badge&labelColor=0b0f1a)](https://ilang.ai)
[![License](https://img.shields.io/badge/license-MIT-d4a858?style=for-the-badge&labelColor=0b0f1a)](../LICENSE)
[![X](https://img.shields.io/badge/X-@ilanginc-0b0f1a?style=for-the-badge&logo=x&logoColor=d4a858)](https://x.com/ilanginc)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.22865160.svg)](https://doi.org/10.5281/zenodo.22865160)

**[Site Officiel](https://ilang-ai.github.io/Mem-Forever/)** · **[Utiliser ce Modèle (Dépôt Privé)](https://github.com/new?template_name=Mem-Forever&template_owner=ilang-ai)** · **[Livre d'Ingénierie Complet (English)](../README.md)**

[English](../README.md) | [中文](README.zh.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Español](README.es.md) | **Français** | [Deutsch](README.de.md) | [Português](README.pt.md) | [Русский](README.ru.md) | [العربية](README.ar.md) | [हिन्दी](README.hi.md)

</div>

---

> **Chaque outil d'IA vous oublie dès que vous fermez la fenêtre. La plupart des extensions de « mémoire IA » tentent d'y remédier en créant trois problèmes plus graves : elles saturent le contexte d'anciens journaux jusqu'à abêtir le modèle, exposent vos secrets sur des serveurs tiers, ou enferment vos clés dans des coffres chiffrés qui finissent par bloquer le propriétaire lui-même.**
>
> **Mem-Forever (v3.3)** est un moteur de mémoire persistante natif Git fondé sur le protocole [iLang v5.0](https://ilang.ai). Un seul dépôt Git privé devient le cerveau portable de votre agent à travers **Claude Code, Codex, Google Antigravity, Cursor, Gemini CLI, GitHub Copilot, Windsurf, Hermes Agent**, et même les **chats web sans aucun outil**.

---

## Pourquoi Mem-Forever ? Quatre Ruptures Algorithmiques

### 1. Mémorise tout de façon permanente (Dérivation Générative de Kolmogorov `K -> T -> C`)
Au lieu d'empiler des transcriptions brutes ou des vecteurs approximatifs, Mem-Forever conserve le **programme minimal capable de régénérer votre environnement de travail** :
- **Registre des Portes (`K`, `env/ledger.env`)** : Chaque serveur, API, dépôt et identifiant accessible par l'agent tient sur une ligne assortie d'une commande exécutable `verify` et d'une procédure de secours.
- **Passation par Jalons (`H`, `handoff/CURRENT.md`)** : Quatre champs déterministes (`date | done | next | unverified`) enregistrés à chaque jalon franchi, sans attendre la fin de session. Après un crash terminal, un changement de modèle ou sur un nouvel ordinateur, l'agent suivant reprend à l'étape exacte.
- **Raisonnement Irréductible et Élimination (`R`, `soul/` + `memory/` + `log/`)** : Archive vos formulations exactes (`log/`, import DeepSeek inclus), vos préférences confirmées (`::GENE`), vos décisions (`::DECIDE`) et vos limites strictes (`::BOUNDARY`). Lorsqu'une information manque, `::EXCLUDE` comble la lacune par **élimination déterministe** face aux constantes vérifiées plutôt que par rappel inventé.

### 2. Ne perd jamais en intelligence en accumulant des souvenirs (Démarrage fixe à `~400 tokens` + Zéro copie obsolète)
Pourquoi les systèmes RAG et bases vectorielles dégradent-ils la qualité de raisonnement au fil des mois ? Parce qu'ils injectent des milliers de tokens anciens à chaque requête et conservent des copies périmées d'un code qui a déjà évolué.
- **Disjonction stricte avec l'état vivant ($M \cap \operatorname{live}(S) = \varnothing$)** : Mem-Forever ne copie **jamais** les chemins de fichiers, le comportement des fonctions ou l'état courant des serveurs dans la mémoire. L'état réel est lu directement depuis `HEAD` ou par sonde active ; la mémoire ne garde que ce que `HEAD` ne peut pas dire (pourquoi une piste a été écartée, qui a tranché, quelle clé ouvre l'hôte). Sans double copie, aucun souvenir périmé ne pollue votre code actuel.
- **Coût d'entrée O(1) et chargement paresseux** : Chaque session démarre en lisant `BRAIN.md` (**mesuré autour de 400 tokens** sur dix tokenizers) et un index d'une ligne par fichier (`memory/MEMORY.md`). Les notes détaillées (`<= 200` lignes, repliées automatiquement) et les clés (`brain.py unlock`) n'entrent dans la fenêtre de contexte **que lorsqu'une tâche `next` active les désigne**. Les hypothèses non confirmées s'effacent après 30 à 90 jours et `brain.py verify` détecte les constantes orphelines. Dix ans d'historique coûtent les mêmes ~400 tokens au démarrage qu'au premier jour.

### 3. Sécurité sans friction ni charge mentale (Secrets à trois états + Autorisations physiques hors dépôt)
Aucun serveur cloud, aucune base vectorielle tierce, aucune dépendance Python externe et zéro télémétrie.
- **Trois états par secret (`plain` / `encoded` / `sealed`)** : Une clé n'est en clair (`plain`) qu'au sein du processus actif ; au repos (`env/keys.env`), elle est encodée (`enc1:` par flux SHA-256 avec `env/pepper` propre au dépôt) afin d'éviter toute fuite via `grep`, captures d'écran, journaux ou copier-coller ; elle n'est chiffrée via `age` (`sealed`) que lors d'un appairage externe (`brain.py pair`). Une clé collée par erreur dans une note ne bloque pas vos commits : `brain.py ledger harvest` l'extrait automatiquement vers le registre et la remplace par `{{DOOR}}`.
- **Autorisations machine hors dépôt (Out-of-Band Machine Grants)** : `brain.py unlock` ne délivre une clé à l'agent **que** si une tâche `next` active nomme cette porte dans le périmètre déclaré **et** que le fichier local `.git/config` de cette machine physique contient `brain.grant.<DOOR>`. Comme l'autorisation réside hors du dépôt, ni un clone ni une injection de prompt ne peuvent l'usurper ou l'emporter. Les portes critiques (`root`, paiement, DNS, bureau d'enregistrement) exigent toujours un code à usage unique (`otp`) émis par le propriétaire.
- **Traçabilité des sources et isolation des hooks** : Chaque bloc indique son origine (`by: owner_verbatim | owner_confirmed | agent_inferred | imported`). Aucun agent ni import externe ne peut créer, affaiblir ou supprimer un `::BOUNDARY`. Le hook `pre-push` interroge les API GitHub et Gitee pour bloquer tout envoi accidentel vers un dépôt public, et l'extension Hermes exécute un moteur figé avec les hooks du dépôt désactivés (`core.hooksPath = engine/no-hooks`).

### 4. Le point essentiel : le propriétaire n'est JAMAIS enfermé dehors (Souveraineté Absolue du Propriétaire)
Selon le principe opérationnel de Ross Anderson, **une porte qui refuse de s'ouvrir pour son propriétaire est un défaut de conception, pas une mesure de sécurité**. Les coffres chiffrés classiques et les garde-fous IA rigides finissent souvent par bloquer leur propre créateur suite à un mot de passe oublié, une clé matérielle perdue ou un refus obstiné du modèle.
- **Tous les verrous encadrent l'IA, jamais l'humain** : Les périmètres, autorisations machine, codes OTP et revues d'écriture brident uniquement l'agent, jamais vous.
- **Récupération instantanée sans phrase secrète** : En ne détenant que votre dépôt Git privé et la bibliothèque standard de Python 3.10+, la commande `python -X utf8 tools/brain.py ledger decode` affiche immédiatement toutes vos clés en clair. Zéro mot de passe maître à retenir, zéro binaire tiers, zéro second appareil et **zéro raisonnement LLM sur le chemin critique de récupération**.
- **Clé du propriétaire systématiquement incluse et voies de secours vérifiées** : Chaque archive `brain.py pair` chiffre automatiquement pour la clé publique du propriétaire (`vault/recipients.txt`) en plus du destinataire, et chaque ligne du registre documente une issue de secours (`recover:`) contrôlée par `ledger verify all`.
- **La reconnaissance vocale écrite n'est jamais un verrou** : `brain.py recognize` identifie naturellement le propriétaire grâce à ses tournures propres dans `log/` (`r >= 0.30`, 12/12 sessions reconnues lors des tests) sans mot de passe, sans jamais restreindre son accès direct aux fichiers Markdown.

---

## Comparaison Architecturale

| Critère | Mem-Forever (v3.3) | Mémoire Cloud / Vectorielle (Mem0, Zep) | Extensions SQLite / Journaux Locaux |
|---|---|---|---|
| **Principe de mémorisation** | Dérivation de Kolmogorov (`K -> T -> C`) + jalons + élimination `::EXCLUDE` | Découpage vectoriel avec perte + similarité | Empilement de logs / recherche lexicale |
| **Coût contexte après 1 000 sessions** | **Stable à ~400 tokens** au démarrage ; chargement à la demande | Injection massive de fragments et bruit | Croît avec l'historique ; érode le modèle |
| **Pollution par ancien code** | **Zéro** ($M \cap \operatorname{live}(S) = \varnothing$ ; le code reste dans `HEAD`) | Fréquente (anciens extraits rappelés à tort) | Fréquente (chemins et réglages obsolètes) |
| **Mémoire des serveurs et clés** | `env/ledger.env` à 3 états + autorisation locale par machine | Risque élevé de stocker des clés dans le cloud | Absente ou fichiers `.env` manuels |
| **Défense contre injection de prompt** | Origine `by:owner_verbatim` + double contrôle lecture/écriture | Aucune (un texte injecté écrase la mémoire) | Faible ou inexistante |
| **Risque d'auto-blocage du propriétaire** | **Zéro** (`ledger decode` ne requiert que le dépôt + Python standard) | Panne fournisseur ou révocation d'API | Base corrompue ou phrase secrète perdue |
| **Portabilité inter-outils** | Tout IDE/CLI lisant des fichiers, connecteurs ou 1 message collé | SDK et clé API requis pour chaque outil | Lié à une seule application ou démon |
| **Infrastructure et coût** | **Gratuit à vie** (1 dépôt GitHub privé + 1 fichier `.py`, MIT) | Abonnement mensuel + factures vectorielles | Démon résident + maintenance SQLite |

---

## Démarrage Rapide

### Option A : Initialisation via terminal (recommandé)

Seuls Git et Python 3.10 ou supérieur sont nécessaires.

**PowerShell (Windows) :**

```powershell
git clone --depth 1 https://github.com/ilang-ai/Mem-Forever.git brain
Set-Location brain
Remove-Item -Recurse -Force .git
git init -q -b main
python -X utf8 tools/brain.py init .
python -X utf8 tools/brain.py check
git add -A
git commit -q -m "init: brain from the Mem-Forever template"
# Créez ensuite un dépôt PRIVÉ vide sur GitHub puis exécutez :
#   git remote add origin https://github.com/YOU/brain.git
#   git push -u origin main
```

**bash (macOS / Linux) :**

```bash
git clone --depth 1 https://github.com/ilang-ai/Mem-Forever.git brain \
 && cd brain && rm -rf .git && git init -q -b main \
 && python3 -X utf8 tools/brain.py init . && python3 -X utf8 tools/brain.py check \
 && git add -A && git commit -q -m "init: brain from the Mem-Forever template"
# Créez ensuite un dépôt PRIVÉ vide sur GitHub puis exécutez :
#   git remote add origin https://github.com/YOU/brain.git && git push -u origin main
```

**Sans terminal ?** Cliquez sur **"Use this template"** -> **Create a new repository** -> **Private** sur GitHub.

### Option B : Commandes principales

```text
python -X utf8 tools/brain.py check               # Vérifie le frontmatter OKF et l'absence de secrets en clair
python -X utf8 tools/brain.py ledger verify all   # Teste l'ouverture effective de chaque porte enregistrée
python -X utf8 tools/brain.py grant --all         # Autorise les portes standard sur cette machine (git config)
python -X utf8 tools/brain.py unlock HK           # Dévoile la clé uniquement si une tâche next active la nomme
python -X utf8 tools/brain.py ledger decode       # Accès direct propriétaire : affiche toutes les clés avec le seul dépôt
python -X utf8 tools/brain.py paste               # Génère un message unique pour un chat web sans outils
python -X utf8 tools/brain.py handoff review returned.md --overlay --out candidate.md
```

---

## Outils Compatibles

| Outil | Fichier lu automatiquement | Mise en route |
|---|---|---|
| Claude Code | `CLAUDE.md` | Ouvrez le dépôt et travaillez. `brain.py install` relie aussi sa mémoire auto |
| Google Antigravity | `GEMINI.md` / `AGENTS.md` / skill | Ouvrez le dépôt ou montez `skills/mem-forever/SKILL.md` |
| Codex | `AGENTS.md` | Ouvrez le dépôt et travaillez |
| Cursor / Windsurf | `.cursorrules` / `AGENTS.md` | Ouvrez le dépôt et travaillez |
| GitHub Copilot | `.github/copilot-instructions.md` | Ouvrez le dépôt et travaillez |
| Gemini CLI | `GEMINI.md` | Ouvrez le dépôt et travaillez |
| Hermes Agent | Extension fournisseur de mémoire | `hermes plugins install mem-forever` puis `hermes memory setup` ([hermes/](../hermes/README.md)) |
| ChatGPT / Claude.ai / Gemini Web | `BRAIN.md` + connecteur | Collez `BRAIN.md` dans les instructions et connectez GitHub ou Drive |
| Tout chat web sans outils | Un message collé | Collez la sortie de `brain.py paste` et récupérez les blocs modifiés |

---

## Exemples de Déclarations iLang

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

Pour la spécification intégrale du protocole, les preuves mathématiques, les mesures sur dix tokenizers et le détail des 45 scénarios de test + 49 vérifications Hermes, consultez le livre d'ingénierie en anglais [README.md](../README.md).

---

## Citation et Licence

- Citation : [CITATION.cff](../CITATION.cff) · Zenodo Concept DOI : [10.5281/zenodo.22865160](https://doi.org/10.5281/zenodo.22865160)
- Licence : MIT

---

<sub>Conçu par <a href="https://ilang.ai">iLang Protocol</a> (<a href="https://x.com/ilanginc">@ilanginc</a>) · Le langage natif de l'intelligence artificielle</sub>
