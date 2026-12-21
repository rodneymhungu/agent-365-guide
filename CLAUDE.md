# Working in this repository

This is the Agent 365 field guide, live at rodneymhungu.github.io/agent-365-guide.
Merging to `main` publishes. Read `PLAN.md` first, then this file. Where the two
differ on unattended work, this file is the newer decision (Rodney, 21 December 2026).

## What the guide is made of

- `index.html` is the guide. `licensing.html` is chapter 2 on its own page: its
  `<section id="s2">` must match `index.html`, so every chapter 2 edit is made in both.
- `a365-data.js` holds everything that goes stale: review date, prices, the
  `changes` log and the status tier of every capability. Status is never typed in prose.
- `changes.html`, the chapter 10 board, the static dates and `sitemap.xml` are copies.
  Never edit them by hand. Run `python3 scripts/check_pages.py --fix`.

## How to work

1. Make the smallest change that does the job. Do not restructure, rename or tidy
   anything the task did not ask for.
2. Reuse the scripts in `scripts/`. Do not write a new helper when one exists.
3. A factual claim goes in only when you have read it on the live Microsoft Learn
   page in this session, and the sentence links that page. A blog post or an
   announcement is a lead, not a source.
4. Prose: UK spelling, no em or en dashes, the author's voice and sentence rhythm.
   Opinion lives only in the numbered field notes (`<aside class="operator-note">`).
   Never edit a field note.
5. Out of scope: US government clouds, FedRAMP and FinOps. See "Out of scope" in `PLAN.md`.
6. Never put a token or key in this repository. It is public.

## Before you say it is done

Run these after your last edit, and report what they printed:

```bash
python3 scripts/check_pages.py --fix && python3 scripts/check_pages.py
node -e "new Function(require('fs').readFileSync('a365-data.js','utf8'))"
node -e "new Function(require('fs').readFileSync('guide.js','utf8'))"
python3 scripts/guard_tiers.py --check --base origin/main
```

The evidence rule: every claim in your summary or pull request body comes from a
command or a page fetch you ran after your last edit. If you did not check it, write
"not verified". Then have the `learn-reviewer` agent (`.claude/agents/learn-reviewer.md`)
review the diff, and fix what it marks must-fix before anything is marked ready.

## Status tiers

Maturity runs `roadmap` (early preview), `frontier`, `preview`, `ga`.

- **Down** (towards `roadmap`): apply it when the Learn page itself carries the lower
  label today. Add the reason to the capability's `note` and one entry to `changes`.
- **Up, short of GA**: do not apply. Put it in the "Needs Rodney" pull request.
- **To GA**: only Rodney, and only with a GA entry from the product's release notes or
  What's new page linked in the pull request body. A Learn page losing "(Preview)" from
  its title is not a GA signal.
- A new or removed capability row is Rodney's decision too.

## Two lanes for unattended work

**Publishes without Rodney** (only when `.claude/automation.json` on `main` says `on`
and `python3 scripts/publish_gate.py --base origin/main` prints `PUBLISH`): corrections
to existing sentences confirmed on Learn, capability notes, downward tier moves, the
`changes` entries for them, a tense change once a date the guide states has passed,
and the `PLAN.md` log.

**Waits for Rodney**, in a separate pull request labelled `needs-rodney`: upward tier
moves, new or removed capabilities, new sections or new cited pages that need new
paragraphs, any point where Learn contradicts itself or another Microsoft source,
screenshots, scope decisions, field notes, anything under `distribution/`, and any
change to `guide.css`, `guide.js`, `scripts/`, `.github/` or `.claude/`.

When unsure which lane, it waits for Rodney.

## Writing review

Run the `ai-writing-review` skill on every sentence you changed. In a session with
Rodney, report the flags and apply the ones he approves. In an unattended run, apply
the flags that are mechanical and keep the meaning (dashes, spelling, filler), list
the others in the pull request under "Writing flags kept", and do not hold a factual
correction back for style alone.

## Never, in an unattended run

Post to LinkedIn or any other channel. Change `.claude/automation.json`. Touch another
repository. Merge anything `publish_gate.py` did not pass.
