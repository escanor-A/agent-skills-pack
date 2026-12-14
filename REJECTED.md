# What was rejected, and why

A filter you cannot inspect is a marketing claim. This is the other half of the catalog: candidates that looked plausible and were cut, with the reason and the evidence, plus the ones that were only deferred.

Checked on 2026-12-14.

## Rejected on the filter

### `optimizing-sql-queries` — `jeremylongshore/tons-of-skills-marketplace`

Path: `plugins/database/sql-query-optimizer/skills/optimizing-sql-queries`

Its description reads: "use when you need to work with query optimization ... provides query performance analysis with comprehensive guidance and automation." That sentence could describe any skill in any repository. It never says what it produces or what a good result looks like.

Fails **#2, one concrete job**. A skill whose description is interchangeable with a hundred others cannot trigger reliably, which is the one thing a skill has to do.

### `spec-writing` — `jeremylongshore/tons-of-skills-marketplace`

Path: `skills/.curated/spec-writing`

The description is a list of trigger phrases ("writing specs", "specs.md format", "sprint requirements") followed by "Execute this skill should be used when..." — generated text that describes when to fire, not what the skill does. It also covers the same ground as `writing-plans` from `obra/superpowers`, which states its output precisely.

Fails **#2, one concrete job** and **#4, not a duplicate**.

### `feature-spec` — `davepoon/buildwithclaude`

Path: `plugins/agent-triforce/skills/feature-spec`

A useful-looking skill for writing a feature spec, except its description ends with "Delegates to the Prometeo (PM) agent". That subagent exists only inside the `agent-triforce` plugin. Install the folder on its own and you get instructions pointing at something that is not there.

Fails **#3, works on its own**.

### Bulk bundles — `davepoon/buildwithclaude` (`plugins/all-skills`, 488 skills) and `jeremylongshore/tons-of-skills-marketplace` (`plugins/saas-packs/*-debug-bundle`)

These are generated in bulk, one per SaaS product, with near-identical text. They are not wrong, they are just not a decision: a catalog entry has to be a choice with a reason, and "here are 488 skills" is a listing, which is what this repository exists to replace.

Fails **#2** as entries. Individual skills from those bundles are welcome when one earns its place, which is how `anti-ui-slop` and `data-analyst` got in.

### `template` — `anthropics/skills`

Path: `template/SKILL.md`

The starter template for writing a new skill, not a skill. It is useful and it is not an entry. `skill-creator` is the entry that covers this ground.

Fails **#2, one concrete job** (it does nothing until filled in).

## Deferred, not rejected

These are fine. They are out of the catalog because they do not earn their place for the work this pack is aimed at yet, not because something is wrong with them.

| Skill | Source | Why deferred |
|---|---|---|
| `slack-gif-creator` | anthropics/skills | Narrow to one medium |
| `theme-factory` | anthropics/skills | Useful once there is a product with themes |
| `brand-guidelines` | anthropics/skills | Tied to one brand's assets |
| `canvas-design`, `algorithmic-art` | anthropics/skills | Visual experiments, not daily work |
| `web-artifacts-builder` | anthropics/skills | Needs a host for artifacts |
| `subagent-driven-development`, `dispatching-parallel-agents`, `using-git-worktrees` | obra/superpowers | Assume tooling a single small project does not have |
| `receiving-code-review`, `finishing-a-development-branch` | obra/superpowers | Only meaningful once someone else is reviewing |
| `webapp-testing` | anthropics/skills | Valuable, but needs Playwright installed first |

A deferred skill moves up when the work it serves actually exists. That is a smaller, more honest claim than calling it rejected.
