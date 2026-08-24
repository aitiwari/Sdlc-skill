---
name: scp-phase1-requirements
description: Phase 1 of the SCP pipeline. Turns a short project brief into a full requirements specification, user stories with acceptance criteria and a task backlog. Use this skill when the user says /scp-phase1-requirements, asks for requirements, user stories, acceptance criteria or a backlog for a new project, or when docs/PROJECT_STATUS.md shows phase 1 is not done.
---

# Phase 1: Requirements and user stories

## Preconditions

- Phase 0 ✅ DONE, `docs/PROJECT_STATUS.md` exists.
- `docs/1-requirements/1-0_original-brief.md` exists.

## Inputs

- `docs/1-requirements/1-0_original-brief.md`
- `agent/shared/documentation-standards.md`
- Templates: `requirements-spec.md`, `user-stories.md`, `BACKLOG.md`

## Steps

1. **Read the brief and infer the domain.** Name the actors, the core objects and the one job the product must do well.

2. **Ask up to five questions, once.** Only questions that would change the build: who uses it, the must have flow, data that must be stored, any fixed technology, any deadline or hosting constraint. If the user does not answer, write a sensible assumption into the assumptions table and continue. Never stall the pipeline waiting for answers.

3. **Write `docs/1-requirements/1-1_requirements-spec.md`** from the template. Rules:
   - Every functional requirement gets `REQ-nnn`, is one testable sentence and uses "The system shall".
   - Prioritise with MoSCoW. Aim for six to twelve Must requirements for a rapid build, and push the rest to Should or Could.
   - Fill non functional requirements with numbers, not adjectives.
   - Record the data entities and their key fields. Phase 2 turns these into the data model.

4. **Write `docs/1-requirements/1-2_user-stories.md`** from the template. Rules:
   - Every Must requirement maps to at least one story.
   - Each story has a clear "As a, I want, so that" line, two to five acceptance criteria in Given When Then form, and an estimate of S, M or L.
   - Each story is broken into subtasks split by layer: backend, frontend, test. Keep each subtask to something that can be finished in one sitting.
   - Mark the smallest set of stories that forms a working end to end slice as `Slice 1`. Phase 3 and 4 build Slice 1 first.

5. **Write `docs/1-requirements/1-3_scope-and-slices.md`**: the slice plan, what is deliberately out of scope, and the demo script that will be shown at the end.

6. **Populate `docs/BACKLOG.md`** with every subtask as a row, all ⬜ NOT STARTED, each carrying its story ID, layer and target phase.

## Outputs

```
docs/1-requirements/1-1_requirements-spec.md
docs/1-requirements/1-2_user-stories.md
docs/1-requirements/1-3_scope-and-slices.md
docs/BACKLOG.md            (populated)
docs/PROJECT_STATUS.md     (updated)
```

## Quality gate

- Every Must `REQ` appears in the traceability table with at least one `US`.
- Every story has acceptance criteria and at least two subtasks.
- No requirement contains a vague word such as fast, easy, intuitive or robust without a number.
- Slice 1 is identified and is genuinely end to end, not backend only.

## Status update

Phase 1 ✅ DONE, change log line, story and task counts filled in the progress summary.

## Handover

List the story titles with their IDs and the Slice 1 selection, then point to `/scp-phase2-design`.
