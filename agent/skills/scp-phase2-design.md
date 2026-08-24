---
name: scp-phase2-design
description: Phase 2 of the SCP pipeline. Chooses the tech stack, designs the architecture, data model and API, draws Mermaid diagrams and produces a complete design document in markdown and Word. Use this skill when the user says /scp-phase2-design, asks for architecture, tech stack recommendation, system design, ER diagram or a design document, or when phase 1 is done and phase 2 is not.
---

# Phase 2: Design and technical architecture

## Preconditions

- Phase 1 ✅ DONE.
- `docs/1-requirements/1-1_requirements-spec.md` and `1-2_user-stories.md` exist.

## Inputs

- Phase 1 documents
- `agent/shared/tech-stack-recommendations.md`
- `agent/shared/documentation-standards.md`
- Template: `design-document.md`

## Steps

1. **Choose the stack.** If the requirement fixed it, use it. If not, present the recommendation table with your pick per layer and one line of reasoning, ask once, and if there is no answer use the documented defaults. Cover backend, frontend, database, LLM if the project needs one, hosting and CI. Write the outcome as `ADR-001` in `docs/DECISIONS.md`.

2. **Design the architecture.** Components, their responsibilities and their boundaries. Keep it to the smallest number of moving parts that satisfies the requirements.

3. **Design the data model.** Entities, fields, types, keys and relationships, taken from the phase 1 data table.

4. **Design the API.** One table row per endpoint with method, path, purpose, request shape, response shape and status codes. Cover every Slice 1 story.

5. **Design the frontend.** Route map, screen list, component hierarchy for the main screen, and where state lives.

6. **Draw the diagrams** as Mermaid source in `docs/2-design/diagrams/`:
   - `context.mmd`, `architecture.mmd`, `data-model.mmd` (erDiagram), `sequence-main-flow.mmd`, `deployment.mmd`.
   Render each to PNG:
   ```bash
   cd docs/2-design/diagrams
   npx --yes @mermaid-js/mermaid-cli -i context.mmd -o context.png
   ```
   If rendering is unavailable, keep the `.mmd` files, note it in the document and continue.

7. **Write `docs/2-design/2-1_design-document.md`** from the template, embedding the rendered diagrams and filling the traceability table from REQ to component to API to screen.

8. **Produce the Word version** `docs/2-design/2-1_design-document.docx`, unless the user asked for markdown only. Use the `docx` skill if it is available, otherwise `python-docx` installed inside `src/backend/.venv`. Include a cover page, numbered headings, the diagram images and the API table.

9. **Write `docs/2-design/2-2_folder-structure.md`**: the exact folders and files phase 3 and 4 will create, so coding starts without guesswork.

## Outputs

```
docs/2-design/2-1_design-document.md
docs/2-design/2-1_design-document.docx
docs/2-design/2-2_folder-structure.md
docs/2-design/diagrams/*.mmd and *.png
docs/DECISIONS.md          (ADR-001 and any further decisions)
docs/PROJECT_STATUS.md     (updated, stack line filled)
```

## Quality gate

- Every Slice 1 story has at least one API endpoint and one screen in the design.
- The data model covers every entity named in phase 1.
- The stack decision is recorded with the rejected alternatives.
- All five diagrams exist as `.mmd` at minimum.
- The design document has no unfilled placeholder text.

## Handover

Summarise the chosen stack in five lines, list the endpoints, then point to `/scp-phase3-backend`.
