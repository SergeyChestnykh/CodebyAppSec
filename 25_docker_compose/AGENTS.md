# AGENTS.md

## What this workspace is

`/work` is a coursework workspace for a Codeby Academy lab (profession "AppSec-Engineer", topic 25 "Docker-compose"). It is **not a software project**: no git, build system, tests, lint, CI, or `opencode.json` — don't look for them or invent them. The only things to produce here are a `docker-compose.yml` and a report.

| File | Role |
|---|---|
| `task.md` | The assignment. Source of truth for requirements, the deliverable structure («Что нужно сдать») and the grading checklist («Требования к зачёту»). |
| `25. Docker-compose.pdf` | Lecture handout (6 pages, DVWA + MySQL example). Reference only — it does **not** contain the lab's project or a Dockerfile. |
| `Отчет_по_заданию_Git.odt` | The previous lab's report (topic 23, Git). Tone/format reference only; its section structure belongs to that lab, not this one. |

## The task, compressed

Write `/work/docker-compose.yml` so that a single `docker compose up` brings up:

- `web` — `build:` from `web/Dockerfile`; listens on **5000** inside the container; publish it (e.g. `8080:5000`).
- `db` — official PostgreSQL image, configured to match what `web` expects.

`web`'s defaults (each overridable via env): `DB_HOST=db`, `DB_PORT=5432`, `DB_NAME=labdb`, `DB_USER=labuser`, `DB_PASSWORD=labpass`. Because `DB_HOST` defaults to `db`, the database service **must be named `db`** unless `DB_HOST` is also overridden on `web`.

Deliverable: one **PDF or DOCX**, written in **Russian**, with exactly the four parts listed in `task.md`: full compose file text → 5–8 sentence description of the settings → screenshots → 3–5 sentence conclusion answering the three posed questions. Check the result against «Требования к зачёту» in `task.md`, not against your own judgement.

## Gotchas

- **`web/` is missing.** `task.md` assumes a Flask project (`web/` with a `Dockerfile`) was handed out separately; as of 2026-12-19 it exists neither here nor anywhere else on this machine. Don't guess its contents or scaffold it silently — ask the user whether they will add it or want it created. Once present, read `web/Dockerfile` and the app source to confirm the port, the env-var names, and whether the app creates and seeds its table itself. The report must show at least one default note; if the app doesn't seed one, compose has to (init SQL mounted into `/docker-entrypoint-initdb.d/`).
- **`docker compose` is not installed.** As of 2026-12-19 `docker compose …` fails with "unknown command": the only CLI plugin in `/usr/libexec/docker/cli-plugins/` is `trust`, and `docker build` falls back to the deprecated legacy builder (no buildx). The daemon itself works (Docker 29.1.3, Ubuntu 24.04, x86_64). Ubuntu's repos only offer the EOL hyphenated v1 `docker-compose` 1.29.2 — not the v2 CLI the task asks to run and screenshot. The v2 plugin has to come from Docker's apt repo or a GitHub release binary placed in that `cli-plugins` dir (both hosts reachable at time of writing). Re-verify with `docker compose version` before relying on any of this.
- **Screenshots must be real captures.** The task requires `docker compose ps` output and the app in a browser **with the address bar visible**. This environment is headless (`DISPLAY` unset, no desktop browser on `PATH`); the previous report's shots were taken on the user's own Kali desktop. The agent can get the stack up and hand over exact commands/URLs, but the user takes the pictures — never fabricate "screenshots" from text.
- **Report format.** The previous report is ODT, but this task accepts only PDF or DOCX. `python-docx` is installed — generate DOCX with it. There is no LibreOffice/pandoc (no DOCX→PDF or ODT→DOCX conversion) and no `pdftotext`/`pypdf`.
- **Reading the materials.** PDF: use the Read tool (no CLI extractor installed). ODT: `unzip -p <file> content.xml`, then strip the XML tags.
- **File ownership.** `/work` and its contents belong to `node:node`; the agent runs as root. `chown node:node` anything you create so the user's IDE can edit it.
- **Language.** Everything here is Russian — write the report and any compose-file comments in Russian.
