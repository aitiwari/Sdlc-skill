---
name: sdlc
description: Phase-based software development workflow for new applications, features and significant changes. Use when a project starts from an app name and brief requirement or when requirements, design, implementation, testing, validation, deployment or documentation must stay aligned.
---

# SDLC Skill

Use this skill as the orchestration workflow for software delivery. The `docs/` directory is the source of truth for requirements, design, task status and delivery evidence. Keep documentation aligned with the code throughout the project.

## Operating rules

1. Start from the application or project name and the user's brief requirement.
2. Inspect the existing repository before creating or changing structure.
3. Do not jump directly to implementation when requirements or design are missing.
4. Work phase by phase and keep each phase traceable to the previous one.
5. Prefer small modular changes over large coupled changes.
6. Update documentation and status whenever implementation changes.
7. Do not overwrite useful existing project conventions without a clear reason.
8. Record important assumptions, open questions, risks and architecture decisions.
9. Run the relevant tests and validation before marking work complete.
10. Never mark a task complete when its acceptance criteria are not satisfied.

## Phase 0: Repository discovery

Before changing the project:

- Read `AGENTS.md` and any nested `AGENTS.md` files that apply.
- Inspect the repository structure, technology stack, package files, configuration and tests.
- Inspect existing `docs/` content.
- Reuse existing naming and architecture conventions where they are sound.
- Identify whether the request is a new application, new feature, bug fix, refactor or infrastructure change.

## Phase 1: Requirements

Create or maintain a meaningful requirements folder such as:

```text
docs/1-requirements-<meaningful-name>/
```

Keep the following information there. Split it into files when the project is large enough to benefit from separate documents.

- problem statement and goals
- scope and out of scope
- functional requirements
- non-functional requirements
- assumptions and constraints
- user stories
- acceptance criteria
- subtasks or implementation-ready work items
- dependencies and risks
- requirement status

Recommended files:

```text
requirements.md
user-stories.md
acceptance-criteria.md
subtasks.md
status.md
```

Each user story should have clear acceptance criteria. Each implementation task should trace back to a requirement or user story.

Do not invent business requirements when the brief does not support them. Record uncertain items as assumptions or open questions.

## Phase 2: Design

Create or maintain a meaningful design folder such as:

```text
docs/2-design-<meaningful-name>/
```

Capture:

- high-level architecture
- component responsibilities
- frontend and backend boundaries
- APIs and contracts
- data model and storage
- external integrations
- AI or agent flows when applicable
- authentication and authorization
- security and privacy controls
- observability and audit requirements
- failure handling and resilience
- performance and scalability considerations
- deployment topology
- architecture decisions and trade-offs
- diagrams where useful
- design status

Recommended files:

```text
architecture.md
technical-design.md
data-and-api-contracts.md
decisions.md
status.md
```

For important architecture choices add an ADR or a concise decision entry that records context, decision, alternatives and consequences.

## Phase 3: Implementation planning

Before coding:

1. Pick the next incomplete task from the documented subtasks.
2. Confirm its acceptance criteria.
3. Identify the files and modules likely to change.
4. Identify required tests.
5. Note dependencies, migrations or configuration changes.
6. Update task status to show that work has started when a status document exists.

Keep implementation slices small enough to test and review independently.

## Phase 4: Implementation

Use a modular structure appropriate to the chosen stack. For applications with separate services prefer clear boundaries such as:

```text
src/
  backend/
  frontend/
```

Do not create frontend or backend directories when the project does not need them.

### Python

When Python is requested:

- use a proper package structure
- keep domain, service, API and infrastructure concerns separated where appropriate
- use type hints
- use explicit configuration management
- avoid secrets in source control
- keep functions and classes focused
- handle errors deliberately
- add logging at useful operational boundaries
- keep dependencies minimal and explicit

For FastAPI prefer routers, schemas/models, services and infrastructure or repository layers when the project complexity justifies them.

### Frontend

When a frontend is required:

- keep UI components focused and reusable
- separate API/data access from presentation where appropriate
- handle loading, empty, error and success states
- keep accessibility in scope
- avoid business logic duplicated across components

### AI and agent systems

When AI, LLMs or agents are involved:

- separate deterministic rules from model-driven decisions
- use structured outputs when downstream code depends on model results
- define tool contracts clearly
- validate model and tool inputs and outputs
- add guardrails appropriate to risk
- capture tracing, audit and evaluation evidence where required
- avoid using an LLM for deterministic logic without a reason
- define fallback and failure behaviour
- treat prompts, tools and evaluations as versioned implementation assets

## Phase 5: Testing

Add or update the relevant test layers:

- unit tests
- integration tests
- API or contract tests
- frontend/component tests
- end-to-end tests when justified
- AI evaluation tests when AI behaviour is part of the requirement

Tests should trace to acceptance criteria for important behaviour.

Cover normal paths, boundary cases and failure paths. Mock external systems at the correct boundary but do not over-mock the logic being tested.

Run the narrowest relevant tests during development then run the broader project test suite before completion when practical.

## Phase 6: Validation

Before declaring completion validate:

- requirements coverage
- acceptance criteria
- code correctness
- test results
- security implications
- privacy implications
- architecture compliance
- configuration and secret handling
- observability
- documentation accuracy
- deployment readiness

For AI systems also validate relevant quality, safety, latency and cost characteristics.

If validation fails, move the affected task back to in-progress and fix it before completion.

## Phase 7: Deployment and release

Create or update what the project requires, for example:

- environment configuration
- container or hosting configuration
- infrastructure as code
- CI/CD workflows
- database migrations
- deployment instructions
- rollback approach
- release notes
- operational checks

Do not claim deployment occurred unless it was actually performed and verified.

## Phase 8: Documentation and status sync

After a meaningful code change:

1. Update the related requirement or user story status.
2. Update subtasks.
3. Mark acceptance criteria only when verified.
4. Update design documentation if architecture or contracts changed.
5. Record important decisions.
6. Record test and validation evidence when useful.
7. Keep `docs/` consistent with the implementation.

A task is complete only when code, tests and documentation agree.

## Suggested project documentation layout

Adapt this to project size rather than creating empty folders unnecessarily.

```text
docs/
  1-requirements-<feature>/
    requirements.md
    user-stories.md
    acceptance-criteria.md
    subtasks.md
    status.md
  2-design-<feature>/
    architecture.md
    technical-design.md
    decisions.md
    status.md
  3-implementation-<feature>/
    implementation-notes.md
    status.md
  4-testing-<feature>/
    test-plan.md
    validation-results.md
  5-deployment-<feature>/
    deployment.md
    release-notes.md
```

## Completion response

When finishing a work slice provide a concise delivery summary containing:

- what was completed
- files or modules changed
- tests and validation performed
- documentation/status updated
- remaining work, blockers or risks

Do not hide incomplete work.