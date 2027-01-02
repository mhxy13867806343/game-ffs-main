# Project constraints

- Keep changes scoped to the requested game behavior or asset workflow. Preserve established identifiers, data contracts, architecture, and approved visual specifications.
- Use the existing project data sources and test commands. Do not migrate databases or frameworks merely to adopt a generic skill's preferred pattern.
- Skill process templates are advisory within the user's authorized scope. A small edit does not require a new spec, repository map, full test suite, or subagent review. Complete the relevant checks and report remaining limitations.
- Follow existing Chinese GDScript comment conventions when editing scripts; explain non-obvious gameplay and UI timing rather than adding redundant narration.

## Shared project schedule

- Read `docs/PROJECT_SCHEDULE.md` before planning or starting development. Append user-requested additions and schedule changes there. While the desktop and Codex checkouts are separate, reconcile both copies before updating them. Keep unrelated changes intact.

## Git publishing

- Do not push to Gitee.
- A request to commit means a local commit. Push only when the user explicitly requests it, to an authorized non-Gitee remote. Do not include unrelated work.

## Asset workflows

- For battle-magic asset requests only, read `.cursor/rules/magic-vfx-generation.mdc`. Preserve its approved dimensions, frame count, database mappings, and targeting rules when applicable; an image request alone does not authorize unrelated database deletion.
- When importing external VFX sprite sheets (e.g. from pixelfx or frameronin), use `tools/import_vfx_spritesheet.py` to generate standard 128x128 transparent frames and `SpriteFrames` (.tres) under `assets/material/magic/<id>/`.
- Reuse existing UI design and asset contracts. Do not restart the full GDD/PRD/design process for an isolated page or asset adjustment. Honor explicitly requested visual approval gates; never label an unreviewed asset as approved.
