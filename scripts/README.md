# Automation for agent-365-guide

Two weekly GitHub Actions workflows, a check that runs on every push
(`pages-check.yml`: split pages match the guide, shared scripts parse, every
page is in the sitemap), plus a GoatCounter snippet on each page.
Everything here was verified against the live docs on 5 September 2026; the
"things to check" list at the bottom is what could still drift.

## What runs

| Workflow | When | What it does | Output |
|---|---|---|---|
| `learn-drift.yml` | Mon 05:00 UTC | `learn_watch.py` fetches the 51 Learn pages `index.html` cites, plus the Agent 365 and Security-for-AI docs tables of contents and the Windows 365 for Agents what's-new page, and diffs them against `.learn-cache/`. It also reads two announcement feeds (`DISCOVERY_FEEDS`): the Agent 365 blog and the Microsoft Security blog, the latter filtered to posts mentioning agents or MCP; new posts land in the report as coverage candidates, separate from drift. Only if something changed or a candidate or feed failure appeared: Copilot CLI proposes minimal edits to `index.html` and the `window.A365` status block. | A pull request, never a push to `main` |
| `feedback-digest.yml` | Mon 05:30 UTC | `feedback_collect.py` pulls GoatCounter visitors, per-page and per-section views and referrers, GitHub stars, issues and open `learn-drift` pull requests with their age, Brave Search mentions, and the week's focus from the rotation in `PLAN.md`. Copilot CLI writes a ≤350-word digest. Every week something has moved, the collector also writes a LinkedIn feed post draft from the `changes` entries dated after the last posted update, appended to the issue verbatim (no model touches it). "Posted" means the newest file in `distribution/` whose first lines carry `**Status: posted`; its file-name date is where the next draft starts, so a skipped week loses nothing and no change is posted twice. The article shape is still written every second week, for the dev.to cross-post only. | An issue on this repo, assigned to the owner; the previous digest issue is closed as superseded |

Both outputs are assigned to `rodneymhungu` and mention him in the first
line, so they arrive as GitHub notifications and email without anyone
watching the repository. A drift pull request open for two days or more, or
an analytics failure, is listed under "Action needed" at the top of the
digest. The `OWNER` value at the top of each workflow is the only place the
name lives.

`.learn-cache/` is committed and already seeded, so the first scheduled run is a
real comparison. There is no Agent 365 "What's new" page on Learn; the docs
tables of contents stand in for it, so a page Microsoft adds shows up as a diff
line and the PR's "Needs a human decision" list will name it.

## Verify and publish (added 21 December 2026)

The drift pull request used to wait for Rodney, and the review mattered: on
28 November it corrected six of eleven drafted edits, on 15 December nine more.
So the review is now a scheduled step, and Rodney decides only what is his.

| Step | Where | What it does |
|---|---|---|
| Verify | A scheduled Claude task, Tuesdays 07:37 Amsterdam. Its order of work is `.claude/weekly-verify.md`; its rules are `CLAUDE.md`. | Checks every drafted edit on the live Learn page, corrects it, runs the writing review and the page checks, has the read-only `learn-reviewer` agent (`.claude/agents/learn-reviewer.md`) check the result, logs it in `PLAN.md` and opens "Drift to <date>, verified". |
| Split | The same run | Anything that is Rodney's call goes to a second pull request labelled `needs-rodney`: upward status moves, new or removed capabilities, new sections, contradictions between sources, screenshots, scope. |
| Gate | `publish_gate.py --base origin/main` | Prints `PUBLISH` or `HOLD` with reasons. The answer is code, not a model's opinion of its own work: mode `on`, only publish-lane files changed, no field note touched, no section added, no tier moved up, `check_pages.py` passes, at most 120 lines of `index.html` changed. |
| Publish | The same run, only on `PUBLISH` | Merges the verified pull request, then confirms the Pages check and the live page; reverts if either fails. |

The switch is `.claude/automation.json`: `off`, `shadow` (verify and mark ready,
Rodney merges) or `on` (merge what the gate passes). The gate reads it from
`main`, so a pull request cannot switch itself on. It starts at `shadow`.
To pause everything, set it to `off`. Only Rodney edits that file.

Tests: `python3 scripts/test_publish_gate.py` (standard library only).

## Status tiers: who may move them

Decided by Rodney on 21 December 2026: the weekly verification may move a
status **down** (towards early preview) when the Learn page itself carries the
lower label. A move **up** waits for Rodney in its own pull request, and a move
to GA still needs the release-notes link. `guard_tiers.py --auto`, called by
`publish_gate.py`, holds any unattended change that moves a tier up or adds or
removes a capability row. The drift model itself still never moves a tier:

`guard_tiers.py` enforces that twice. In the drift workflow, `--restore` puts
back any `tier` the model changed in `a365-data.js` and writes the proposal
into the pull request under "Needs a human decision". In `pages-check.yml`,
`--check` fails any pull request that moves a tier to `ga` unless the pull
request body links a release-notes or What's new page on learn.microsoft.com.
The watcher also tracks six product release-notes pages (`RELEASE_NOTES` in
`learn_watch.py`), keeping only diff lines that mention agents or MCP, so a
real GA entry arrives as evidence in the Monday pull request. Reason: on
21 September 2026 a Learn page dropped "(Preview)" from its title, the drift
run moved the capability to GA, and the product's release notes and portal
still said preview.

## Two outputs: drift and coverage candidates

Added 6 November 2026, after Execution Containers went GA and the Action
Center was announced on blogs days before any cited Learn page moved. The
drift check only re-reads pages the guide already cites, so it cannot see a
capability the guide has never covered. `learn_watch.py` therefore keeps two
distinct outputs in `learn-diff.md`:

1. **Documentation drift**: diffs of cited Learn pages, which may change
   claims already in the guide.
2. **New coverage candidates**: new posts on the announcement feeds, each with
   its URL, published date and retrieval date. A post is a lead to verify, not
   documentation: the workflow prompt tells the model to find the Learn page
   that confirms it before any prose edit, and a post alone never moves a tier
   (`guard_tiers.py` enforces that regardless).

Posts are reported once: `.learn-cache/discovery-seen.json` records every link
already seen and is committed with the cache. A feed that cannot be fetched is
listed under "Discovery feed failures" and sets `changed=true`, so a failed
check opens a pull request rather than passing as a quiet week. Public-mention
and audience-question searches in the digest are a separate, credential-gated
concern (`GOOGLE_CSE_KEY`/`GOOGLE_CSE_ID` or `BRAVE_API_KEY`); the feeds here
need no credential.

## Distribution automation (every second week)

| Step | Script | Needs | Behaviour |
|---|---|---|---|
| IndexNow | `.github/workflows/indexnow.yml` | the `<key>.txt` file at the site root (committed; public by design) | On every push to main that changes a page, submits every sitemap URL to api.indexnow.org (Bing, Yandex, Naver, Seznam). Google is served by the sitemap in Search Console. |
| Bluesky and Mastodon | `scripts/social_post.py` | `BLUESKY_HANDLE`, `BLUESKY_APP_PASSWORD`, `MASTODON_INSTANCE`, `MASTODON_TOKEN` | Posts `social-post.txt` (under 300 characters, from the fortnight's changelog) to whichever network has credentials. |
| dev.to | `scripts/devto_post.py` | `DEVTO_API_KEY`; repository variable `DEVTO_PUBLISH=true` to publish, otherwise a draft | Cross-posts the release note with `canonical_url` on the guide. |
| Questions to answer | `feedback_collect.py` | `GOOGLE_CSE_KEY` and `GOOGLE_CSE_ID`, or `BRAVE_API_KEY` | Lists last week's Reddit, Microsoft Q&A and Tech Community threads a section answers. The owner answers; the guide is never posted. |

Every poster skips itself when its credentials are missing and writes what it did
to `distribution-log.md`, which the digest issue shows under "Distribution this week".

## LinkedIn posting, by hand (added 29 November 2026)

`linkedin_post.py` publishes one feed post draft from `distribution/` through
LinkedIn's API, so the post is not pasted. It sends the text under `## Body`
with one empty line between paragraphs, uploads the image the draft names,
and attaches the draft's alt text. Then it marks the draft as posted, which is
what the Monday digest reads. No workflow runs it and it needs no repository
secret: it is a command for the owner's Mac, and the credentials stay in the
macOS Keychain.

### One-time setup (the owner does this; the script cannot)

1. At linkedin.com/developers/apps, create an app. LinkedIn asks for a
   LinkedIn Page to attach the app to, so one has to exist first.
2. On the app's Products tab, add **Share on LinkedIn** (it grants
   `w_member_social`, the permission to post as you) and **Sign In with
   LinkedIn using OpenID Connect** (it grants `openid` and `profile`, which is
   how the script learns the member id it posts as). Both are self-serve.
3. On the Auth tab, add the redirect URL exactly as written:
   `http://localhost:8765/callback`
4. Copy the client id and the client secret from the Auth tab into the
   Keychain. Each command asks for the value, so it never lands in shell
   history:

   ```bash
   security add-generic-password -U -s agent-365-guide-linkedin -a client-id -w
   ```

   ```bash
   security add-generic-password -U -s agent-365-guide-linkedin -a client-secret -w
   ```

   The environment variables `LINKEDIN_CLIENT_ID` and `LINKEDIN_CLIENT_SECRET`
   work instead, if you would sooner not store them.

### The three commands

| Command | What it does |
|---|---|
| `python3 scripts/linkedin_post.py auth` | Opens LinkedIn in the browser, you choose Allow, and the access token, its expiry and your member id go into the Keychain. Nothing is printed or written to a file. |
| `python3 scripts/linkedin_post.py status` | Says whether a token is stored and how many days it has left. |
| `python3 scripts/linkedin_post.py post distribution/<draft>.md` | A dry run. Prints exactly what would be sent: the text with its empty lines, the character count, the image file and its size, the alt text. Nothing reaches LinkedIn. |
| the same, with `--publish` | Uploads the image, creates the post as you with public visibility, then edits the draft: the status line becomes `**Status: posted, <day month year>.**` and the `Posted:` line gets the date and the post's link. |

`--publish` refuses, with the reason, when the file is already marked posted,
the body is over 1,300 characters, the image is missing, or the token is
absent or expired. A refusal sends nothing. After a real post, commit and push
the draft file, because the digest reads `distribution/` from `main`, and add
the date and link to the log in `PLAN.md`; the script does neither. Setting
`DRY_RUN=1` forces a dry run even with `--publish`.

### Every 60 days

LinkedIn's access tokens last 60 days. Refresh tokens are only issued to
approved Marketing Developer Platform partners, so a self-serve app cannot
renew one in the background. When `status` says the token is nearly out, or
`post --publish` refuses because it has expired, run `auth` again. It takes one
click while you are signed in to LinkedIn.

### What it cannot do

- **Read post analytics.** Impressions, reactions and the rest need
  `r_member_social` or the member analytics permissions, which belong to the
  Community Management API; LinkedIn's documentation says `r_member_social` is
  closed to new requests. The Performance tables in the drafts are still
  copied from LinkedIn by hand.
- **Publish articles or newsletters.** The API creates feed posts. An article
  or a newsletter issue is still written in LinkedIn's editor.
- Edit or delete a post, schedule one, or post to a Page.

### Which API, and what is not yet proven

The script calls `POST /v2/ugcPosts` with the image registered through
`/v2/assets?action=registerUpload`. That is the pair LinkedIn's own page for
the Share on LinkedIn product documents. The newer Posts API (`/rest/posts`
with `/rest/images`) is documented under the Community Management API, a
vetted product; it also needs a dated `LinkedIn-Version` header that expires
about a year after each release, and its text field treats `#`, brackets and
underscores as markup that must be escaped. The older pair takes plain text
and has no version header to keep current.

Read on 29 November 2026: the Share on LinkedIn, Sign In with LinkedIn using
OpenID Connect, Authorization Code Flow, Posts API and Images API pages on
learn.microsoft.com/en-us/linkedin. Not yet proven, because no app existed
when this was written and the tests use a fake HTTP layer:

- No request has reached LinkedIn. The first `auth` and the first `--publish`
  are the real test.
- The alt text is sent as the image's `description`, the only text field the
  older API has for an image. Check the first live post: if the image has no
  alt text there, add it in LinkedIn's editor and move `publish()` to the
  Posts API, which has an explicit `altText` field.
- LinkedIn's documentation shows an https redirect URL and does not say that
  `http://localhost` is accepted. If the Auth tab rejects it, the `auth`
  command needs another route.

Tests: `python3 scripts/test_linkedin_post.py` (standard library only; nothing
in them reaches LinkedIn or the Keychain).

## Secrets to add (Settings → Secrets and variables → Actions)

No secret is required. Both workflows run on the automatic `GITHUB_TOKEN`.
The two below only add optional sources to the digest.

| Secret | Where to get it | Used by |
|---|---|---|
| `GOATCOUNTER_TOKEN` | rodneymhungu.goatcounter.com → Settings → API tokens (read-only, "statistics") | digest, visitor numbers |
| `GOOGLE_CSE_KEY` and `GOOGLE_CSE_ID` | programmablesearchengine.google.com (new engine, "Search the entire web" on, copy the engine id) and console.cloud.google.com (enable Custom Search API, create an API key). Free, 100 queries a day, no card. | digest: public mentions and questions to answer |
| `BRAVE_API_KEY` | brave.com/search/api; since February 2026 a card on file and metered billing with a monthly credit tied to attribution. Alternative to the Google pair. | same |
| `BLUESKY_HANDLE`, `BLUESKY_APP_PASSWORD` | bsky.app → Settings → App passwords | article-week post |
| `MASTODON_INSTANCE`, `MASTODON_TOKEN` | your instance → Preferences → Development → New application, scope `write:statuses` | article-week post |
| `DEVTO_API_KEY` | dev.to → Settings → Extensions → DEV Community API Keys | article-week cross-post (draft unless variable `DEVTO_PUBLISH=true`) |
| `COPILOT_PAT` | github.com/settings/personal-access-tokens/new → fine-grained PAT with **Copilot Requests** permission | not needed; the token fallback works |

`GITHUB_TOKEN` is provided automatically. The drift workflow also needs the
repository setting "Allow GitHub Actions to create and approve pull requests"
(Settings, Actions, General, Workflow permissions) switched on, or the
pull-request step fails. Both workflows also request the
`copilot-requests: write` permission, and the 7 September run confirmed the CLI
falls back to `GITHUB_TOKEN` successfully on a personal account, so `COPILOT_PAT`
is not needed.

Any source whose secret is missing is reported as "unavailable" in the digest
rather than failing the run.

## Delivery

The digest is posted as an issue labelled `digest`, opened by the
`github-actions` bot. GitHub emails it to anyone watching the repository, so the
owner gets it without any mail credential stored here. It was an SMTP email to
Gmail until 7 September 2026; that needed a Google app password, which is a real
credential granting mailbox access, and the issue route removes it. The raw
signals are folded into a collapsed block at the bottom of the issue.

## Analytics

Same GoatCounter site as data-security-art-of-the-possible; the two sites are
separated by path. The guide navigates by hash (`#s6-2`), which GoatCounter
ignores by default, so the second script in the snippet records each section a
reader opens as its own path (`/agent-365-guide/#s6-2`). The digest reports
those as "sections opened" and treats paths without a hash as page visits.

## Verified on 5 September 2026

- Copilot CLI: `-p`, `--allow-tool=write`, `--allow-tool='shell(cat:*)'`,
  `--allow-tool='<mcp-server-name>'`, `--model claude-haiku-4.5`, `--no-ask-user`,
  `-s`, and the `COPILOT_GITHUB_TOKEN` → `GITHUB_TOKEN` auth precedence, all per
  the programmatic reference on docs.github.com.
- MCP config path `~/.copilot/mcp-config.json` with `type: http` entries.
- GoatCounter API: `/api/v0/stats/hits` (limit ≤ 100, `count` is visitors, no
  path-prefix filter so the collector filters client-side) and
  `/api/v0/stats/toprefs` with `include_paths`. Shapes taken from
  goatcounter.com/api.json.
- Seed run: 54 pages fetched, none unreachable, no Learn chrome in the cache.

## Verified on the runner, 7 September 2026

The first scheduled `learn-drift` run compared all 55 cached pages, found no
drift and skipped the Copilot steps. Manual `feedback-digest` runs reached the
delivery step, and once the GoatCounter token existed, pulled real numbers.

- `copilot-requests: write` **does** work on a personal account with no
  `COPILOT_PAT`. The CLI authenticated with `GITHUB_TOKEN` and wrote a digest
  that followed the prompt. `COPILOT_PAT` is optional, not required.
- `--model claude-haiku-4.5` was accepted by the CLI on the runner.
- The GitHub traffic API returns **403 Forbidden** to `GITHUB_TOKEN`. Traffic
  needs push access, and workflow `permissions` has no `administration` key to
  grant it. Rather than store a personal access token, the traffic section was
  dropped on 7 September: it measured visits to the repository page, not the
  guide, and GoatCounter already reports referrers for the guide itself.
- GoatCounter works, verified with a real token. Every API call must send
  `Content-Type: application/json`; without it the API answers **404** and an
  HTML error page rather than `{"error": ...}`. `start`/`end` as `YYYY-MM-DD`
  are accepted.
- Referrers are reduced to hostnames before they reach the digest, because the
  digest is a public issue and a full referrer can carry a reader's internal URL.
- The collector ignores issues labelled `digest`, so a digest never reports on
  the previous digests.
- Scheduled runs arrive late. On 7 September the 05:00 drift run started at
  09:59 and the 05:30 digest run at 10:39. That is normal for GitHub's cron on a
  quiet repository, not a fault.

- The drift workflow's Copilot and pull-request path works, forced on
  7 September by altering one cached page on a throwaway branch. Copilot fetched
  the live page through the Learn MCP server, found the guide already correct,
  and proposed at most a one-line note change. The pull request only opened once
  the repository setting "Allow GitHub Actions to create and approve pull
  requests" was enabled; it is off by default and the run fails without it.

## Licensing FAQ, added 9 September 2026

`EXTRA_URLS` now includes the Agent 365 licensing FAQ at
microsoft.com/licensing/faqs/122, which is where the purchase prerequisites
live (Learn only links to it). The page returns a 4 KB JavaScript shell to the
watcher's own user agent and the full HTML to a browser user agent, so `fetch()`
uses a Chrome UA for any host other than learn.microsoft.com. First scheduled
run after this change caches it; drift shows up from the run after that.

## Still to check

- If a PR's diff is mostly boilerplate, extend the `CHROME` regex in
  `learn_watch.py`; the seed run was clean but Learn changes its chrome.

## Why it's split this way

The Learn watcher is deterministic so that most weeks cost nothing and the agent
only ever sees a bounded diff. The PR gate exists because the guide's value is
that every claim traces to Learn; a wrong GA/preview flip is worse than a stale
one. GitHub recommends Agentic Workflows (`gh-aw`) over raw `copilot` steps for
scheduled automation; if you move to that later, the two scripts stay the same
and only the YAML changes.
