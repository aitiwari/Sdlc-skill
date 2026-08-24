# Documentation standards

## 1. Where things live

| Content | Location | Format |
|---|---|---|
| Requirements spec | `docs/1-requirements/1-1_requirements-spec.md` | Markdown |
| User stories | `docs/1-requirements/1-2_user-stories.md` | Markdown |
| Subtasks and live status | `docs/BACKLOG.md` | Markdown table |
| Design document | `docs/2-design/2-1_design-document.md` plus `.docx` | Markdown and Word |
| Architecture diagrams | `docs/2-design/diagrams/*.mmd` plus rendered `*.png` | Mermaid and PNG |
| Decisions | `docs/DECISIONS.md` | Markdown, ADR style |
| Test plan and test cases | `docs/6-testing/6-1_test-cases.md` plus `.docx` | Markdown and Word |
| Progress | `docs/PROJECT_STATUS.md` | Markdown |

Every document starts with a header block:

```
Project      : <name>
Document     : <title>
Phase        : <n>
Version      : 0.1
Last updated : <YYYY-MM-DD>
Status       : Draft | Reviewed | Final
```

## 2. Word documents

Produce `.docx` for the **design document** (phase 2) and the **test case document** (phase 6), unless the user says markdown only.

- On Claude.ai or Claude Code with skills available, use the `docx` skill to build the file. Read `/mnt/skills/public/docx/SKILL.md` first.
- In any other environment, generate the Word file with a local Python library inside the project virtual environment:
  ```bash
  cd src/backend && source .venv/bin/activate && pip install python-docx
  ```
- Word document must contain: cover page, table of contents placeholder, numbered headings, embedded diagram images, and tables for the interface and test case listings.
- Keep the markdown version as the editable source of truth. The Word file is the shareable deliverable and is regenerated when the markdown changes.

## 3. Mermaid diagrams

Write diagrams as `.mmd` source so they stay in version control, then render to PNG for the Word document.

```bash
cd docs/2-design/diagrams
npx --yes @mermaid-js/mermaid-cli -i context.mmd -o context.png
```

Minimum diagram set for phase 2:

1. `context.mmd` — system context, who talks to what.
2. `architecture.mmd` — components and their boundaries.
3. `data-model.mmd` — entity relationships (`erDiagram`).
4. `sequence-<main-flow>.mmd` — the primary user journey (`sequenceDiagram`).
5. `deployment.mmd` — where each piece runs.

If Mermaid rendering is not available, save the diagram as an SVG drawn by hand or embed the Mermaid code block and note in the document that the rendered image is pending.

## 4. Writing style

- Plain English, short sentences, no filler.
- Present tense for behaviour, imperative for instructions.
- Every requirement is testable. Avoid words like fast, easy, user friendly. Give a number instead.
- Tables over long prose lists for anything with more than three attributes.
- Every artefact carries its ID (`REQ-nnn`, `US-nnn`, `TASK-nnn`, `TC-nnn`).

## 5. Status protocol

After every phase, update `docs/PROJECT_STATUS.md`:

- Set the phase row status.
- Add a dated line in the change log with what was produced.
- List any open risk or blocker.

Status values: ⬜ NOT STARTED, 🟨 IN PROGRESS, ✅ DONE, ⛔ BLOCKED, ⏭️ SKIPPED.

Never mark a phase ✅ DONE if its quality gate did not pass. Mark ⛔ BLOCKED with the reason instead and tell the user what is needed.
