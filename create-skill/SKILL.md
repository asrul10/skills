---
name: create-skill
description: Create a new SKILL.md file with valid frontmatter and content.
---

# Create SKILL.md

A skill is a folder containing a SKILL.md file. At minimum that file has a name, a description, and instructions for the agent to follow. Skills can also bundle scripts, reference documentation, templates, and other assets.

## Place files

Create one folder per skill name and put a `SKILL.md` inside it. OpenCode searches these locations:
- Project config: `.opencode/skills/<name>/SKILL.md`
- Global config: `~/.config/opencode/skills/<name>/SKILL.md`

## Skill structure
- `SKILL.md` (required: name, description, instructions)
- `scripts/` (optional: executable code)
- `references/` (optional: docs and specs)
- `assets/` (optional: templates and data)

## Write frontmatter

Each `SKILL.md` must start with YAML frontmatter. Only these fields are recognized:

- `name` (required)
- `description` (required)
- `license` (optional)
- `compatibility` (optional)
- `metadata` (optional, string-to-string map)

Unknown frontmatter fields are ignored.

## Validate names

`name` must:

- Be 1–64 characters
- Be lowercase alphanumeric with single hyphen separators
- Not start or end with `-`
- Not contain consecutive `--`
- Match the directory name that contains `SKILL.md`

Equivalent regex:
```
^[a-z0-9]+(-[a-z0-9]+)*$
```

## Follow length rules

`description` must be 1-1024 characters. Keep it specific enough for the agent to choose correctly.

## Example

```markdown
---
name: git-release
description: Create consistent releases and changelogs
license: MIT
compatibility: opencode
metadata:
  audience: maintainers
  workflow: github
---

## What I do

- Draft release notes from merged PRs
- Propose a version bump
- Provide a copy-pasteable `gh release create` command

## When to use me

Use this when you are preparing a tagged release.
Ask clarifying questions if the target versioning scheme is unclear.
```
