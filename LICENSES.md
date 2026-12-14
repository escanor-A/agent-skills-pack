# Attribution

This repository contains no upstream skill files. `install.py` downloads them at install time from the commit pinned in `catalog.json` and keeps the upstream licence file next to the skill it installs.

| Upstream | Licence | Pinned commit | What we take |
|---|---|---|---|
| [anthropics/skills](https://github.com/anthropics/skills) | Apache-2.0 inside each skill folder (the repository root has no licence file) | `c82f95bc9d46711013adb11f692bcd915f559ce0` | 7 skills, copied with their `LICENSE.txt` |
| [obra/superpowers](https://github.com/obra/superpowers) | MIT | `522986dabe61efd8bee711a6ffe30df679cf6195` | 6 skills, copied with the repository `LICENSE` |
| [davepoon/buildwithclaude](https://github.com/davepoon/buildwithclaude) | MIT | `630bc0b7fc1cd2f16fda3430a36a9718597a4ae2` | 2 skills, copied with the repository `LICENSE` |
| [jeremylongshore/tons-of-skills-marketplace](https://github.com/jeremylongshore/tons-of-skills-marketplace) | MIT | `2c73f1ad0b103a80d3f0847e73810adf60c1dfb5` | 1 skill, copied with the repository `LICENSE` |

## Per skill

| Skill | Upstream | Licence | Install |
|---|---|---|---|
| `xlsx`, `docx`, `pdf`, `skill-creator`, `mcp-builder`, `frontend-design` | anthropics/skills | Apache-2.0 (`LICENSE.txt` in each folder) | copied |
| `doc-coauthoring` | anthropics/skills | none | **link-only** |
| `brainstorming`, `writing-plans`, `test-driven-development`, `systematic-debugging`, `verification-before-completion`, `requesting-code-review` | obra/superpowers | MIT | copied |
| `anti-ui-slop`, `security-audit` | davepoon/buildwithclaude | MIT | copied |
| `data-analyst` | jeremylongshore/tons-of-skills-marketplace | MIT | copied |

## Notes

- **Apache-2.0** requires keeping the licence text and stating changes. The installer copies `LICENSE.txt` unchanged and does not modify the skill's files.
- **MIT** requires keeping the copyright notice. The installer writes the repository `LICENSE` into the installed folder.
- **`doc-coauthoring` has no licence file.** Nothing from it is copied; the catalog links to the source and says why. If a licence is added upstream, the entry can become installable.
- The descriptions and reasons in `catalog.json` are this repository's own writing, not copied from upstream.
