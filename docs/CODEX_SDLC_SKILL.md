# Codex SDLC Skill (preserved repo history)

> This document preserves the original purpose of this repository's root
> `README.md` before it was repointed to describe the Scottish Power
> Customer Support Dashboard app built via the SCP pipeline. The skill
> files themselves are untouched at `.agents/skills/sdlc/SKILL.md`.

# SDLC Skill for Codex

This repository is the canonical source for a reusable Codex SDLC workflow.

The skill is stored at:

```text
.agents/skills/sdlc/SKILL.md
```

## What it does

The skill guides software work through a phase-based flow:

```text
Repository discovery
  -> Requirements
  -> Design
  -> Implementation planning
  -> Implementation
  -> Testing
  -> Validation
  -> Deployment
  -> Documentation and status sync
```

The `docs/` directory in each project should be treated as the source of
truth for requirements, user stories, subtasks, acceptance criteria, design
and delivery status.

## Use inside a repository

Copy the skill into the target project:

```text
<project>/.agents/skills/sdlc/SKILL.md
```

Then open that project in Codex and invoke:

```text
$sdlc
```

Example:

```text
$sdlc

App name: Employee Feedback AI

Requirement:
Build a FastAPI and React application where users submit free-text feedback. AI classifies the intent and routes it to the correct department.
```

## Global personal installation

For use across local projects you can also keep a copy in your Codex skills
directory:

```text
~/.codex/skills/sdlc/SKILL.md
```

On Windows this normally resolves under your user profile, for example:

```text
C:\Users\<your-user>\.codex\skills\sdlc\SKILL.md
```

## Recommended project instruction

A project can also include an `AGENTS.md` file that tells Codex when to use
the skill:

```md
# Project Instructions

Use the `$sdlc` skill for new features and significant application changes.

Treat `docs/` as the source of truth.

Before implementation verify requirements, user stories, acceptance criteria and technical design.

After implementation run relevant tests and update documentation and task status.
```

## Canonical-source rule

Update this repository first when the SDLC workflow changes. Then sync the
latest `SKILL.md` into projects that need it.
