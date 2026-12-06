<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img src="assets/banner-light.svg" alt="Mem-Forever: Recuerda todo. Cero degradación de contexto. Seguridad sin fricción. El propietario nunca queda bloqueado." width="100%">
</picture>

# Mem-Forever · Memoria Persistente para IA

### *Lo recuerda todo. Nunca pierde inteligencia por recordar demasiado. Seguridad sin fricción. Y lo más importante: el propietario jamás queda bloqueado fuera.*

[![Stars](https://img.shields.io/github/stars/ilang-ai/Mem-Forever?style=for-the-badge&color=d4a858&labelColor=0b0f1a)](https://github.com/ilang-ai/Mem-Forever/stargazers)
[![Release](https://img.shields.io/badge/release-v3.3.2-d4a858?style=for-the-badge&labelColor=0b0f1a)](https://github.com/ilang-ai/Mem-Forever/releases)
[![Tests](https://img.shields.io/github/actions/workflow/status/ilang-ai/Mem-Forever/tests.yml?branch=main&style=for-the-badge&label=Tests&labelColor=0b0f1a)](https://github.com/ilang-ai/Mem-Forever/actions)
[![Protocol](https://img.shields.io/badge/protocol-iLang_v5.0-1e3a8a?style=for-the-badge&labelColor=0b0f1a)](https://ilang.ai)
[![License](https://img.shields.io/badge/license-MIT-d4a858?style=for-the-badge&labelColor=0b0f1a)](../LICENSE)
[![X](https://img.shields.io/badge/X-@ilanginc-0b0f1a?style=for-the-badge&logo=x&logoColor=d4a858)](https://x.com/ilanginc)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.22865160.svg)](https://doi.org/10.5281/zenodo.22865160)

**[Página Principal](https://ilang-ai.github.io/Mem-Forever/)** · **[Usar Esta Plantilla (Repositorio Privado)](https://github.com/new?template_name=Mem-Forever&template_owner=ilang-ai)** · **[Libro de Ingeniería Completo (English)](../README.md)**

[English](../README.md) | [中文](README.zh.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | **Español** | [Français](README.fr.md) | [Deutsch](README.de.md) | [Português](README.pt.md) | [Русский](README.ru.md) | [العربية](README.ar.md) | [हिन्दी](README.hi.md)

</div>

---

> **Cada herramienta de IA te olvida en cuanto cierras la ventana. La mayoría de los complementos de "memoria para IA" intentan resolverlo creando tres problemas peores: saturan el contexto con transcripciones viejas hasta volver torpe al modelo, exponen tus claves en nubes de terceros, o encierran tus credenciales en bóvedas que terminan bloqueando al propio dueño.**
>
> **Mem-Forever (v3.3)** es un motor de memoria persistente nativo en Git construido sobre el protocolo [iLang v5.0](https://ilang.ai). Un único repositorio Git privado actúa como el cerebro portátil de tu agente en **Claude Code, Codex, Google Antigravity, Cursor, Gemini CLI, GitHub Copilot, Windsurf, Hermes Agent** e incluso en **chats web sin herramientas**.

---

## ¿Por qué Mem-Forever? Cuatro Avances Algorítmicos

### 1. Lo recuerda todo de forma permanente (Derivación Generativa de Kolmogórov `K -> T -> C`)
En lugar de acumular registros crudos de chat o fragmentos vectoriales con pérdida, Mem-Forever almacena el **programa mínimo capaz de reconstruir tu entorno de trabajo**:
- **Libro Mayor de Puertas (`K`, `env/ledger.env`)**: Cada servidor, API, repositorio y credencial que tu agente puede abrir ocupa una fila con comando ejecutable de verificación (`verify`) y ruta de recuperación.
- **Relevo por Hitos (`H`, `handoff/CURRENT.md`)**: Cuatro campos deterministas (`date | done | next | unverified`) confirmados en cada hito alcanzado, no al final de la sesión. Si se cierra la terminal, cambias de Claude a GPT o DeepSeek, o pasas a un ordenador nuevo, el siguiente agente retoma el trabajo en el paso exacto.
- **Razonamiento Irreductible y Eliminación (`R`, `soul/` + `memory/` + `log/`)**: Conserva tus palabras textuales (`log/`, compatible con exportación de DeepSeek), rasgos confirmados (`::GENE`), decisiones (`::DECIDE`) y límites estrictos (`::BOUNDARY`). Cuando falta un dato, `::EXCLUDE` cierra la brecha por **eliminación determinista** frente a constantes verificadas, sin inventar recuerdos.

### 2. Nunca se vuelve torpe por recordar demasiado (Arranque fijo de `~400 tokens` + Cero copias obsoletas)
¿Por qué los agentes con RAG o bases vectoriales pierden precisión con el tiempo? Porque inyectan miles de tokens antiguos en cada consulta y guardan descripciones caducadas de código que ya cambió.
- **Disyunción estricta frente al estado vivo ($M \cap \operatorname{live}(S) = \varnothing$)**: Mem-Forever **jamás** guarda rutas de archivos, comportamiento de funciones ni estado en vivo de servidores dentro de la memoria. El estado actual se lee directamente desde `HEAD` o sondas en tiempo real; la memoria conserva únicamente el razonamiento que `HEAD` no puede devolver (por qué se descartó una opción, quién autorizó un cambio, qué llave abre cada puerta). Sin segundas copias, la memoria antigua nunca contamina el código nuevo.
- **Arranque O(1) y carga diferida bajo demanda**: Cada sesión arranca leyendo `BRAIN.md` (**medido en ~400 tokens** en diez tokenizadores) más un índice de una línea por archivo (`memory/MEMORY.md`). Los archivos temáticos (`<= 200` líneas, plegado automático) y las llaves (`brain.py unlock`) entran en contexto **solo cuando una tarea activa en `next` los nombra**. Las inferencias provisionales caducan a los 30 o 90 días y `brain.py verify` limpia constantes huérfanas. Diez años de memoria cuestan los mismos ~400 tokens de arranque que el primer día.

### 3. Seguridad sin esfuerzo ni fricción (Secretos en tres estados + Permisos físicos fuera del repositorio)
Sin servidores en la nube, sin bases de datos externas, sin paquetes Python de terceros y con cero telemetría.
- **Tres estados por valor (`plain` / `encoded` / `sealed`)**: Las claves están en texto plano (`plain`) únicamente dentro del proceso en ejecución; en reposo (`env/keys.env`) permanecen codificadas (`enc1:` mediante flujo SHA-256 con `env/pepper` del repositorio) para evitar fugas en `grep`, capturas de pantalla, registros o textos pegados; y solo se cifran con `age` (`sealed`) al emparejar con terceros (`brain.py pair`). Si pegas una clave por accidente en tus notas, `brain.py ledger harvest` la recoge automáticamente hacia el libro mayor y deja una referencia `{{DOOR}}`.
- **Permisos por máquina fuera del repositorio (Out-of-Band Machine Grants)**: `brain.py unlock` entrega una clave al agente **solo** cuando un elemento `next` activo nombra esa puerta dentro del alcance declarado **y** la configuración local `.git/config` de esa máquina física contiene `brain.grant.<DOOR>`. Como el permiso vive fuera del repositorio, ni un clon ni una inyección de prompts pueden falsificarlo o llevárselo. Las puertas críticas (`root`, pagos, DNS, registrador) exigen siempre un código de un solo uso (`otp`) emitido por el propietario.
- **Procedencia verificable y aislamiento de hooks**: Cada bloque registra su autoría (`by: owner_verbatim | owner_confirmed | agent_inferred | imported`). Ningún agente ni archivo importado puede crear, debilitar ni borrar un `::BOUNDARY`. El hook `pre-push` consulta las APIs de GitHub y Gitee para impedir envíos accidentales a repositorios públicos, y el plugin de Hermes ejecuta un motor fijado con hooks del repositorio desactivados (`core.hooksPath = engine/no-hooks`).

### 4. Lo más importante: el propietario JAMÁS queda bloqueado fuera (Soberanía Absoluta del Propietario)
Siguiendo el modelo operativo de Ross Anderson, **una puerta que no se abre para su dueño es un fallo de diseño, no seguridad**. Las bóvedas cifradas tradicionales y los filtros rígidos suelen dejar fuera a su propio creador cuando se olvida una frase de paso, falla una llave física o el modelo se niega a responder.
- **Todas las barreras disciplinan al agente, nunca al dueño**: Los alcances, permisos por máquina, códigos OTP y revisiones de escritura restringen a la IA, jamás a ti.
- **Recuperación en un segundo sin contraseñas**: Con solo tener tu repositorio Git privado y la biblioteca estándar de Python 3.10+, ejecutar `python -X utf8 tools/brain.py ledger decode` imprime al instante todas tus credenciales en texto claro. Cero contraseñas maestras que recordar, cero binarios externos, cero segundos dispositivos y **cero razonamiento de modelos LLM en la ruta de rescate**.
- **Destinatario propietario obligatorio y rutas de respaldo**: Cada paquete creado con `brain.py pair` incluye siempre la clave pública del dueño (`vault/recipients.txt`), y cada fila del libro mayor documenta una vía humana de recuperación (`recover:`) auditada con `ledger verify all`.
- **Reconocimiento por trayectoria sin bloqueos**: `brain.py recognize` identifica al propietario a partir de anclas léxicas propias en `log/` (`r >= 0.30`, 12/12 sesiones reconocidas en pruebas) sin contraseñas, y nunca bloquea el acceso del dueño a sus archivos Markdown planos.

---

## Comparativa de Arquitectura

| Dimensión | Mem-Forever (v3.3) | Memoria Vectorial / Nube (Mem0, Zep) | Plugins Locales SQLite / Logs |
|---|---|---|---|
| **Algoritmo base** | Derivación de Kolmogórov (`K -> T -> C`) + relevo por hitos + eliminación `::EXCLUDE` | Fragmentos vectoriales con pérdida + similitud | Historial bruto / búsqueda por palabras |
| **Coste de contexto tras 1.000 sesiones** | **Fijo en ~400 tokens** al iniciar; carga diferida | Inyección masiva de fragmentos y ruido | Crece con el historial; degrada al modelo |
| **Contaminación por código obsoleto** | **Cero** ($M \cap \operatorname{live}(S) = \varnothing$; el código vive en `HEAD`) | Frecuente (fragmentos viejos contradicen `HEAD`) | Frecuente (rutas y ajustes antiguos persisten) |
| **Memoria de servidores y claves** | `env/ledger.env` en 3 estados + permisos locales por máquina | Alto riesgo al subir secretos a la nube | Inexistente o archivos `.env` manuales |
| **Defensa ante inyección de prompts** | Autoría `by:owner_verbatim` + compuerta de lectura y escritura | Ninguna (textos inyectados pisan recuerdos) | Débil o nula |
| **Riesgo de bloqueo del propietario** | **Cero** (`ledger decode` solo requiere el repo + Python estándar) | Caída del proveedor o revocación de API | Base corrupta o pérdida de contraseña maestra |
| **Portabilidad entre herramientas** | Cualquier IDE/CLI que lea archivos, conectores o 1 mensaje pegado | Requiere SDK y clave API por herramienta | Atado a una sola app o demonio local |
| **Infraestructura y coste** | **Gratis para siempre** (1 repo GitHub privado + 1 `.py` estándar, MIT) | Suscripción mensual + facturas de vectores | Demonio en segundo plano + mantenimiento DB |

---

## Inicio Rápido

### Opción A: Inicialización desde terminal (recomendado)

Solo requiere Git y Python 3.10 o superior.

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
# Crea un repositorio PRIVADO vacío en GitHub y ejecuta:
#   git remote add origin https://github.com/YOU/brain.git
#   git push -u origin main
```

**bash (macOS / Linux):**

```bash
git clone --depth 1 https://github.com/ilang-ai/Mem-Forever.git brain \
 && cd brain && rm -rf .git && git init -q -b main \
 && python3 -X utf8 tools/brain.py init . && python3 -X utf8 tools/brain.py check \
 && git add -A && git commit -q -m "init: brain from the Mem-Forever template"
# Crea un repositorio PRIVADO vacío en GitHub y ejecuta:
#   git remote add origin https://github.com/YOU/brain.git && git push -u origin main
```

**¿Sin terminal?** Haz clic en **"Use this template"** -> **Create a new repository** -> **Private** en GitHub. Mismo resultado en un solo commit.

### Opción B: Comandos esenciales

```text
python -X utf8 tools/brain.py check               # Valida frontmatter OKF y ausencia de secretos sueltos
python -X utf8 tools/brain.py ledger verify all   # Comprueba que cada puerta registrada sigue abriendo
python -X utf8 tools/brain.py grant --all         # Autoriza puertas estándar en esta máquina física (git config)
python -X utf8 tools/brain.py unlock HK           # Carga la clave solo si una tarea activa en next la solicita
python -X utf8 tools/brain.py ledger decode       # Rescate directo del dueño: muestra todas las claves usando solo el repo
python -X utf8 tools/brain.py paste               # Genera un mensaje único para chats web sin herramientas
python -X utf8 tools/brain.py handoff review returned.md --overlay --out candidate.md
```

---

## Herramientas Compatibles

| Herramienta | Lectura automática | Cómo empezar |
|---|---|---|
| Claude Code | `CLAUDE.md` | Abre el repositorio y trabaja. `brain.py install` enlaza su memoria automática |
| Google Antigravity | `GEMINI.md` / `AGENTS.md` / skill | Abre el repositorio o monta `skills/mem-forever/SKILL.md` |
| Codex | `AGENTS.md` | Abre el repositorio y trabaja |
| Cursor / Windsurf | `.cursorrules` / `AGENTS.md` | Abre el repositorio y trabaja |
| GitHub Copilot | `.github/copilot-instructions.md` | Abre el repositorio y trabaja |
| Gemini CLI | `GEMINI.md` | Abre el repositorio y trabaja |
| Hermes Agent | Plugin proveedor de memoria | `hermes plugins install mem-forever` y luego `hermes memory setup` ([hermes/](../hermes/README.md)) |
| ChatGPT / Claude.ai / Gemini Web | `BRAIN.md` + conector | Pega `BRAIN.md` en instrucciones y conecta GitHub o Drive |
| Cualquier chat web sin herramientas | Un mensaje pegado | Pega la salida de `brain.py paste` y recibe bloques en un bloque de código |

---

## Ejemplo de Bloques iLang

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

Para consultar la especificación completa del protocolo, demostraciones matemáticas, mediciones reales en diez tokenizadores y los 45 escenarios de prueba más 49 verificaciones del plugin Hermes, lee el libro de ingeniería en inglés [README.md](../README.md).

---

## Citación y Licencia

- Citación: [CITATION.cff](../CITATION.cff) · Zenodo Concept DOI: [10.5281/zenodo.22865160](https://doi.org/10.5281/zenodo.22865160)
- Licencia: MIT

---

<sub>Desarrollado por <a href="https://ilang.ai">iLang Protocol</a> (<a href="https://x.com/ilanginc">@ilanginc</a>) · El lenguaje nativo de la inteligencia artificial</sub>
