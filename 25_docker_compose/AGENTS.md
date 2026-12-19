# AGENTS.md

## What this workspace is

`/work` is a coursework workspace for a Codeby Academy lab (profession "AppSec-Engineer", topic 25 "Docker-compose"). It is **not a software project**: no git, build system, tests, lint, CI, or `opencode.json` — don't look for them or invent them. The deliverables are a `docker-compose.yml` and one report file.

| Path | Role |
|---|---|
| `task.md` | The assignment (Russian). Source of truth for requirements, the report structure («Что нужно сдать») and the grading checklist («Требования к зачёту»). |
| `web/` | Handed-out Flask project — read-only input, never modify it. |
| `docker-compose.yml` | The lab's main deliverable (services `web`, `db`). |
| `report_template.odt` | The previous lab's report (Git). **Style template only** — copy its typography, not its section titles or content. |
| `Отчет_по_заданию_Docker-compose.docx` / `.odt` | The report (DOCX is the submission file). |
| `screenshots/` | Real captures used in the report. |
| `25. Docker-compose.pdf` | Lecture handout (DVWA + MySQL example). Reference only. |
| `Файлы к заданию.7z` | Archive the `web/` project was unpacked from (no 7z tool here). |

## Report rules (explicit user instruction)

- Content and section order come from `task.md` only: full `docker-compose.yml` text → «Краткое описание настроек» (5–8 sentences: service names, PostgreSQL image, env vars for db and web, port to open) → «Скриншоты» (`docker compose ps`; app page with the address bar visible, notes list + add form, no DB errors) → «Короткий вывод» (3–5 sentences answering the three questions).
- Only the visual style comes from `report_template.odt`: fonts, dash-bulleted paragraphs, captions above the images, labels ending with a colon.
- Russian language. The task accepts only PDF or DOCX — the ODT sample is a style source, not an output format.

## How `web` is wired (verified in source)

- `web/app.py` reads `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER`, `DB_PASSWORD` with defaults `db` / `5432` / `labdb` / `labuser` / `labpass` → the database service **must be named `db`** (the name is used as the DNS host), and `POSTGRES_DB` / `POSTGRES_USER` / `POSTGRES_PASSWORD` on the official image must match.
- Binds `0.0.0.0:5000` (Flask dev server; `web/Dockerfile`: `python:3.11-slim`, `CMD ["python", "app.py"]`).
- Every `GET /` runs `ensure_db()`: creates table `notes` and seeds one default note («Привет из БД») if it is empty — **no init SQL or seed is needed** in compose.
- DB errors are caught and rendered on the page («Ошибка работы с базой данных: …»); success shows «Соединение с базой данных установлено успешно.». The app does not wait for the DB, so compose gives `db` a `pg_isready` healthcheck and starts `web` with `depends_on: condition: service_healthy`.

## Environment gotchas

- **Docker here is a nested sandbox.** `mknod` is denied, so the overlayfs snapshotter cannot extract Debian-based images (pull fails with `failed to convert whiteout file … operation not permitted`). The daemon therefore runs with `"storage-driver": "native"` (`/etc/docker/daemon.json`) and was restarted by hand into tmux session `dockerd` (log `/tmp/pentestcode/dockerd.log`). Consequences: image sizes look inflated, disk is tight (~9.5 GB free on `/`), and **a daemon restart leaves the stack down** — bring it back with `docker compose up -d` in `/work` (no rebuild needed).
- **Compose/buildx plugins were installed by hand** into `/usr/libexec/docker/cli-plugins/` from GitHub release binaries (Ubuntu's repos only offer EOL `docker-compose` 1.29.2; the buildx asset is `buildx-v<ver>.linux-amd64` — there is no `buildx-latest-*`). Check `docker compose version` before relying on it.
- **Headless box.** `DISPLAY` is unset. Available: Xvfb, xterm, xdotool, ImageMagick `import`; Playwright Chromium in `/ms-playwright/` (not on `PATH`). A screenshot with the browser address bar needs a headful Chromium under Xvfb + `import -window root`; run xterm with `LANG=C.UTF-8` or `…` renders as mojibake. Never fake a screenshot by rendering text into an image.
- **No LibreOffice/pandoc/pdftotext.** Build DOCX with `python-docx` (installed); read or produce ODT by editing `content.xml` (`unzip -p <file> content.xml`). Layout cannot be rendered here — the user must open the files to check pagination. Read PDFs with the Read tool.
- **Ownership.** `/work` belongs to `node:node`; the agent runs as root — `chown node:node` every file you create.
- **Language.** Everything user-facing is Russian: the report and compose-file comments.
