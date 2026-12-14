# Start here

Five skills, in this order, for work that is mostly data, documents and a repository someone will read.

## 1. `xlsx` — spreadsheets that open cleanly

Data work usually ends in a spreadsheet, and that is where generated files go wrong: broken formulas, repair warnings, dates turned into text. This skill carries the known traps for `openpyxl` and `pandas` so the file you hand over opens without a warning box.

Try it on: take a CSV you already have, ask for a workbook with a summary sheet and a chart, then open it in Excel or LibreOffice.

## 2. `doc-coauthoring` — writing a document someone else can follow

Not a grammar pass. It walks through three stages: gather the context, decide the structure, then test the draft on a reader. That is the difference between a document that explains something and one that only makes sense to its author.

Link-only: the upstream folder ships no licence file, so the pack points you at the source instead of copying it.

Try it on: a one-page project description you would hand to someone who has never seen the code.

## 3. `writing-plans` — decide before you type

Writes the plan for a person who has not seen the codebase: which files, which names, which signatures, and the test that proves each step. Planning this way is also the fastest way to find out that a task is bigger than it looked.

Try it on: the next feature in any project, before writing a line of it.

## 4. `test-driven-development` — the habit that makes a repository believable

Write the test, watch it fail, then write the code. The failing step is the point: without it you do not know the test checks anything. A repository with tests that were seen failing is a repository a stranger can trust.

Try it on: one function in your own project, however small.

## 5. `verification-before-completion` — evidence before claims

Before saying "done", run the command and read the output. This one is a discipline, not a tool, and it is the habit an interviewer notices first: you can show the result instead of describing it.

Try it on: the next time you are about to write "it works".

## After those five

`skill-creator`, when you want to write your own skill instead of installing one. It covers how a skill should be described so it triggers on the right request, and how to measure whether it actually helped.

## Not on this list, on purpose

The `engineering` skills from `obra/superpowers` that assume parallel subagents or git worktrees (`subagent-driven-development`, `dispatching-parallel-agents`, `using-git-worktrees`) are in the catalog but not here: they pay off on a team-sized codebase, and cost you setup time on a small one.
