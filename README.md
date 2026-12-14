# agent-skills-pack

A small, filtered index of agent skills: 16 skills picked out of 6,281 candidates across four upstream repositories, each one with a stated reason, its licence, and a one-line install.

```bash
python install.py --list
python install.py --install xlsx
```

## The problem

Agent skills are now spread across a handful of big repositories. Between them they hold thousands of `SKILL.md` folders, and the existing hubs are good at listing all of them. What they do not do is tell you which ones are worth your time, which ones still work, and which ones you are not allowed to copy. Installing a skill is easy. Choosing one is the hard part.

This repository is the choosing part, written down.

## What it is, and what it is not

It is not a copy of other people's files. Nothing from upstream is vendored here. Each entry records the upstream repository, the exact folder, the licence, and the commit the entry was checked against. `install.py` downloads that commit and writes out only the one skill you asked for, with its upstream licence file next to it.

It is also not an unfiltered list. Every entry passed the filter below, and [REJECTED.md](REJECTED.md) shows the candidates that did not, with the reason. That file is the honest half of the filter: a catalog that only shows what it kept cannot be checked.

## The catalog

| Skill | Category | Source | Licence |
|---|---|---|---|
| `xlsx` | documents | anthropics/skills/skills/xlsx | Apache-2.0 |
| `docx` | documents | anthropics/skills/skills/docx | Apache-2.0 |
| `pdf` | documents | anthropics/skills/skills/pdf | Apache-2.0 |
| `data-analyst` | documents | jeremylongshore/tons-of-skills-marketplace/skills/.curated/data-analyst | MIT |
| `doc-coauthoring` | writing | anthropics/skills/skills/doc-coauthoring | link-only |
| `brainstorming` | writing | obra/superpowers/skills/brainstorming | MIT |
| `frontend-design` | design | anthropics/skills/skills/frontend-design | Apache-2.0 |
| `anti-ui-slop` | design | davepoon/buildwithclaude/plugins/all-skills/skills/anti-ui-slop | MIT |
| `writing-plans` | engineering | obra/superpowers/skills/writing-plans | MIT |
| `test-driven-development` | engineering | obra/superpowers/skills/test-driven-development | MIT |
| `systematic-debugging` | engineering | obra/superpowers/skills/systematic-debugging | MIT |
| `verification-before-completion` | engineering | obra/superpowers/skills/verification-before-completion | MIT |
| `requesting-code-review` | engineering | obra/superpowers/skills/requesting-code-review | MIT |
| `skill-creator` | agent-building | anthropics/skills/skills/skill-creator | Apache-2.0 |
| `mcp-builder` | agent-building | anthropics/skills/skills/mcp-builder | Apache-2.0 |
| `security-audit` | security | davepoon/buildwithclaude/plugins/agent-triforce/skills/security-audit | MIT |

`link-only` means the upstream folder carries no licence file, so the pack gives you the source and nothing else.

## Install

Python 3.8 or newer. No packages, no API keys.

```bash
git clone https://github.com/escanor-A/agent-skills-pack.git
cd agent-skills-pack

python install.py --list                      # everything
python install.py --list --category documents # one category
python install.py --install xlsx              # into ~/.claude/skills/xlsx
python install.py --install xlsx --dest ./skills
```

Each install prints the upstream URL, the pinned commit and the licence. `--force` replaces an existing copy.

To see whether the catalog still describes the world, run:

```bash
python check.py
```

It reads the live GitHub metadata for every entry and reports a repository that is archived, has not been pushed to in 90 days, or whose licence no longer matches the catalog.

## The filter

A candidate had to pass all six. The reasons are in each entry's `why` field, and the failures are in [REJECTED.md](REJECTED.md).

1. **A real `SKILL.md`** with `name` and `description` in the frontmatter, in the layout agents actually read.
2. **One concrete job.** The description has to say what the skill does and when it triggers. A description made of buzzwords is a rejection, however many stars the repo has.
3. **Works on its own.** If the skill only functions inside a specific plugin, marketplace or subagent, installing the folder alone would give you something broken.
4. **Not a duplicate.** Where two skills do the same job, the sharper one wins and the other is listed as rejected with a pointer.
5. **A licence you can act on.** Apache-2.0 or MIT means the installer may copy it, keeping the licence. No licence file means link-only, and the entry says so.
6. **Still maintained.** A push within 90 days, checked on the date at the top of `catalog.json`.

## What it does not do

- It does not judge quality of output. It judges whether a skill is well-formed, licensed, current and non-duplicated. A well-formed skill can still be a bad idea for your work.
- It does not track upstream changes automatically. `check.py` reports drift when you run it; the pins in `catalog.json` stay where they are until someone updates them.
- It does not install into every agent. The default destination is `~/.claude/skills`, and `--dest` covers the rest.

## Verification

Everything in `catalog.json` was read from GitHub on **2026-12-14**, at these commits:

```
anthropics/skills c82f95bc9d46711013adb11f692bcd915f559ce0
davepoon/buildwithclaude 630bc0b7fc1cd2f16fda3430a36a9718597a4ae2
jeremylongshore/tons-of-skills-marketplace 2c73f1ad0b103a80d3f0847e73810adf60c1dfb5
obra/superpowers 522986dabe61efd8bee711a6ffe30df679cf6195
```

What that check found, in numbers: `anthropics/skills` 19 skills (18 ship an Apache-2.0 `LICENSE.txt`; `doc-coauthoring` ships none), `obra/superpowers` 15 skills under MIT, `davepoon/buildwithclaude` 488 `SKILL.md` files under MIT, `jeremylongshore/tons-of-skills-marketplace` 5,758 `SKILL.md` files under MIT. 6,281 in total, 16 kept.

## Layout

```
catalog.json    the entries: source, pinned commit, licence, category, reason
install.py      lists and installs one skill, standard library only
check.py        compares the catalog with live GitHub metadata
test_install.py tests for the catalog and the safe extractor
REJECTED.md     what was cut and why
START-HERE.md   five skills in the order to learn them
LICENSES.md     attribution for every upstream project
SHARH-AR.md     شرح بالعامية المصرية لكل skill
```

## Tests

```bash
python -m unittest -v test_install
```

## Licence

MIT for the code and the writing in this repository. The skills themselves stay under their upstream licences, listed in [LICENSES.md](LICENSES.md).
