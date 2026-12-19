# AGENTS.md

## What this workspace is
- NOT a code repository — there is no build/test/lint config and nothing to run. This is a student lab workspace for a Russian-language DevOps course.
- `task.md` — the active assignment (Docker): containerize a small project and produce a report. Ends with an empty «Ваш ответ на задание» placeholder; per «Что сдать», the actual deliverable is a separate report file.
- `24. Docker.pdf` — the Docker lecture/cheat-sheet that task.md tells the student to consult.
- `Отчет_по_заданию_Git.odt` — the previous (Git) assignment's accepted report; use it as the structural template for any new report.

## Environment gotcha
- **No container engine is installed here** — `docker`, `podman`, `nerdctl`, `buildah` are all absent. You can author the app, Dockerfile, and report, but you CANNOT build/run an image or capture real build/run screenshots in this environment. Never claim a container was verified working; prepare everything so it can be built and screenshotted on a machine that has Docker.

## Deliverable (per task.md)
- A minimal project (Flask/static site/CLI — any type is allowed) with a `Dockerfile` in its root.
- One report file (PDF or DOCX), **written in Russian**, containing exactly:
  1. Short project description: what it does, language, how it runs without Docker (3–5 sentences).
  2. Full Dockerfile text + 2–4 sentences justifying the base image and the CMD/ENTRYPOINT choice.
  3. The Docker commands actually used (build, run; `ps`/`logs` optional — only what was really run).
  4. Screenshots: successful image build; container list or working app output; for web apps — the browser page with the address bar visible.
  5. Conclusion (3–5 sentences): what was hardest, container vs bare-metal advantage, where else you'd use Docker.

## Grading bar («на отлично» in task.md — easy to miss)
- Image must have a meaningful tag, not bare `latest`.
- Dockerfile should be tidy: dependencies installed in one RUN layer, not scattered.
- Conclusion must mention concrete future improvements (smaller image / alpine, dev/prod split).

## Report style
- Match `Отчет_по_заданию_Git.odt`: same section order as above, concise bullet style, Russian throughout.
