# Plan: 2,000 high-value weekly visitors

This file is the plan of record for growing the Agent 365 field guide. It is
written for three readers: Rodney, anyone who finds the repository, and any
agent that picks up the work. If you are an agent, read this file first, then
the section "How an agent picks this up" at the bottom.

Started 21 September 2026. Reviewed every Monday alongside the weekly digest.

## Latest unattended run, 29 December 2026

- **Published, #109 and #106.** Rodney had both merged in the session. #109 is the
  28 December drift: sixty-eight tools on Windows in 5.5, and the Windows Subsystem
  for Linux count corrected to forty-three. #106 is four edits held since
  22 December, read again on live Learn before the merge: Linux discovery in 5.5,
  connected agents on the Single Agent Map, two connections that still need a
  secret in 5.4, MCP firewall rules by local agent type in 7.5.
- **Automation is on, #112.** Rodney, 29 December: the weekly run now merges its own
  verified pull request when the gate prints PUBLISH. A `needs-rodney` pull
  request no longer stops a run (#110).
- **Waits for Rodney, #111.** Thirteen open decisions; the 5.5 blocking rewrite first.
- **Not verified.** The live site could not be opened from the session.

## Where Rodney left off, 15 December 2026

Read this first when you come back. Two pull requests carry everything from
15 December, and both wait for Rodney to merge by 18 December. The first,
#100 from `drift-15-december`, holds the drift review, the Learn screenshots and
the Entra additions; merging it also closes the drift pull request (#96),
because its commit is in it. The second, #101 from `tiers-15-december`, holds only
the four status moves and merges after the first.

- **Drift, 30 November to 14 December.** Three weekly runs in one pull
  request: 41 of 90 cited pages changed. Every edit was checked on the live
  Learn pages on 15 December and kept, with nine corrections; see the log.
  Dynamic agent risk is on Learn in preview and now runs through 5.3, 7.1
  and 7.3; Connected platforms lists eleven platforms, all in public preview.
- **Four statuses wait on Rodney, in the second pull request.**
  `guard_tiers.py` reverted them in the drift run, so the first pull request
  moves none: `registry-sync` GA to preview, `third-party-observability`
  Frontier to preview, `connected-agent-id` and `dynamic-agent-risk` early
  preview to preview. Learn labels all four a preview. Until the second pull
  request merges, 5.4 shows a GA badge beside a sentence that says Learn calls
  it a public preview.
- **Entra, added.** Rodney asked for the Entra what's new items on
  15 December. 6.6 gains Agent ID lifecycle policies, the default inactivity
  policy, hard deletion protection and eligible Azure roles for agents in
  PIM; 7.1 gains Conditional Access policy plans and Dynamic permissions.
  Five new status rows, one of them GA: `agent-lifecycle-policies`. Entra's
  what's new lists it as generally available under November 2026, which is
  the evidence the GA rule asks for, but the default inactivity policy's page
  says lifecycle policies are in preview and shows the menu as Agent ID
  (Preview). The what's new entry also says the default policy disables at
  60 days; the policy's page says notify at 60, disable at 90, delete at 455,
  and the guide follows the page. Rodney to confirm the GA tier when he
  merges.
- **FinOps, decided: out of scope.** Rodney, 15 December: FinOps is not for
  security and compliance engineers, so the site does not cover it, but
  those readers should know what it is. 2.1 carries one paragraph that says
  what FinOps is, names Cost Management and Business Analytics, and stops
  there. No chapter 6 section. See Out of scope; the page review is below
  for reference.
- **Screenshots from Learn, done.** Three of Learn's five Dynamic agent risk
  screenshots are in: the Cloud agents and Local agents inventories in 7.3 and
  one agent's risk summary in 7.1.
- **Screenshots from a tenant, put off.** Rodney, 15 December: no time to
  capture now; they belong to a design review of the whole site over the
  Christmas period, a review and not a revamp, where he gathers a good set of
  captures for everything that is missing. The shot list below is the start
  of that list. Until then 5.3 keeps the earlier Risk details pane, captioned
  as the previous interface, and 7.1, 6.7 and 7.2 keep their deck slides.
- **The 7.3 strip no longer needs new wording.** Its first label reads
  "Before 22 November" in place of "Until now". After 23 December the "Your
  move" step is history; reword it in the Christmas review.
- **The feed post is still a draft.** `distribution/2026-11-28-linkedin-post.md`
  leads with the 23 December deadline, so it goes out before then or gets a
  new lead. The digests since 30 November carry a newer draft.
- **Numbers.** 11, 14 and 6 visitors in the three weeks; see the table. The
  last week was all direct, with the licence table (2.1) ahead of chapter 10
  for the first time, which is why the 14 December digest names focus 1.
- **Not done, from the drift report.** New Learn pages not yet cited:
  Databricks Unity Gateway, the GitHub Enterprise tool catalogue, network
  requirements, and the Agent 365 Admin plugin. 7.4 words its licence as
  "Plan 2, Microsoft 365 E5, and Agent 365 or E7" where Learn lists the four
  as alternatives; left for Rodney to confirm. `own-identity`,
  `shadow-ai-page` and `local-agents-page` stay Frontier though Learn's
  Frontier page no longer lists them.

### Shot list: Dynamic agent risk

For the Christmas design review. Dynamic agent risk is one risk level shown
in four portals, so the captures should follow one agent through all four.
Pick an agent that acts under its own identity (Copilot Studio or Foundry),
because agents that act on behalf of a user get no overall level. The tenant
needs Microsoft 365 E7: the Entra page says Dynamic agent risk requires it.
Checked on Learn on 15 December.

Learn has these, CC BY 4.0, no capture needed. All five sit under
`defender-xdr/security-for-ai/media/ai-agent-risk-assessment/`. Three went in
on 15 December.

| Learn image | Shows | Status |
|---|---|---|
| `agent-inventory-risk-levels.png` | Defender, Cloud agents tab: Dynamic agent risk, exposure level, blast radius level and indicator columns | In 7.3 as `learn-xdr-risk-inventory`, in place of `learn-xdr-agent-details` |
| `agent-dynamic-risk-summary.png` | One agent: High runtime risk, Medium exposure, Low blast radius | In 7.1 as `learn-xdr-risk-summary` |
| `local-agent-inventory-risk-levels.png` | Defender, Local agents tab with risk levels and device and user indicators | In 7.3 as `learn-xdr-risk-local` |
| `agent-recommendation-details-evidence.png` | A recommendation with related indicators and evidence | Not used; optional for 7.3 |
| `agent-risk-recommendations.png` | Three recommendations with severity and indicators | Not used; optional for 7.3 |

Learn has no screenshot of these, so each needs a capture from a tenant.
The same review takes the two captures open since 29 November: the Shadow AI
page in 5.5, and the exposure map in 5.5 once its tenant name and AWS account
number are confirmed as cleared.

| Capture | Portal and path | For |
|---|---|---|
| Risky agents report, the list with risk level and risk state | Entra admin centre, ID Protection, Risky agents | 7.1, new |
| Risky agent details: overall risk, exposure, blast radius, runtime risk and the evidence | The same report, one agent selected | 7.1, in place of `deck-s125` (2 September, before Dynamic agent risk) |
| Conditional Access policy with the agent risk condition | Entra admin centre, Conditional Access | 7.1, only if the label on `deck-s124` has changed from Agent risk (Preview) |
| Registry risk column and the risk pane for one agent | Microsoft 365 admin centre, Agents, All agents, Registry | 5.3, in place of `learn-mac-risk-details`, which shows an interface Learn has dropped |
| AI observability list with agent risk levels | Purview, Data Security Posture Management | 6.7, in place of `deck-s085` |
| One agent's risk profile | Purview, the same agent | 7.2, in place of `deck-s088` |
| An agent showing N/A overall with exposure and blast radius filled in | Defender, Cloud agents tab, an Agent Builder or SharePoint agent | 7.3, only if the Learn inventory image does not already show one |

Not checked: whether the Purview Learn pages carry a current screenshot that
would save the two Purview captures. `learn-entra-risky-agents.png` is in
`images/` and used nowhere; the Learn page it came from no longer has
images. Each new capture needs demo data cleared for publication, an entry
in `images/manifest.json` and a row in `images/README.md`.

### FinOps pages, reviewed 15 December

Kept for reference. Rodney decided on 15 December that FinOps is out of
scope; the guide carries one orientation paragraph in 2.1 and nothing more.

What Learn has:

| Area | Pages | Status on Learn | What it covers |
|---|---|---|---|
| Cost Management | `copilot/plan/usage-based-billing-overview-copilot-credits`; under `copilot/implement`: `usage-based-billing-copilot-credits-setup`, `usage-based-billing-manage-copilot-credits`, `usage-based-billing-copilot-credits-monitor-spending`, `usage-based-billing-manage-copilot-studio-costs` | No preview label on any page | Microsoft 365 admin centre, Copilot, Cost Management. Copilot Credits as the billing unit; spending policies by identity (tenant, groups) or by resource (Copilot Studio agents and environments); limits for a policy, a user or an agent; alerts; credit requests with custom routing; model templates, Cowork only; a Graph API |
| Business Analytics | `microsoft-agent-365/business-analytics/`: introduction, overview, cost-forecast, reference/metrics | Every page titled (Frontier) | A separate app for business leaders: Overview, Use cases, Cost and forecast, Users and groups, and a page for each service. A budget target there is a reporting line and limits nothing |
| Licence split | The Agent 365 service description | Cost Management unlabelled; Business Analytics "Frontier public preview" | Core, with no Agent 365 licence: delegating policy management, routing credit requests, projecting spend, and the Microsoft-service views. Premium: alerts, dashboards, use cases and spend for non-Microsoft agents |

Facts a security or compliance engineer would care about, each from the pages
above:

- A spending policy is also an access control. An identity policy decides
  which users and groups may use a service, and a user who reaches the limit
  loses access until the first of the month.
- Auto-apply new services is on by default, so a policy admits each newly
  supported service unless someone turns that off.
- Copilot Studio spending is opt-in. A resource policy in the Microsoft 365
  admin centre replaces the Power Platform capacity allocation and billing
  plan for the environments it covers, takes up to 12 minutes to apply, and
  does not cover AI Builder.
- Order of precedence: Microsoft 365 admin centre before Power Platform, a
  resource policy before an identity policy, and among equals the highest
  limit. Limits are never combined.
- Roles: Global and Billing administrators create policies and set billing;
  AI and Licence administrators edit them; AI Reader and Global Reader see
  consumption only.
- Business Analytics needs at least 50 Copilot licences in the tenant and
  takes its access from Viva Insights roles; the top three layers of the
  organisation and managers of ten or more get in by default. An Agent 365
  licence is needed only for data on third-party agents.

Where the guide stands against this:

- 2.1 carries two licence rows and one paragraph, and the board has
  `business-analytics` (Frontier) and `cost-management` (early preview, tier
  unconfirmed). Both rows still match the service description.
- The board note on `business-analytics` said the Copilot-licence condition
  from the Ignite post was not on Learn. Learn's introduction page sets its
  own condition, 50 Copilot licences; the note and the 2.1 paragraph now say
  so.
- `cost-management` stays early preview. Learn's pages read as a shipped
  product, with no preview label, but no release-notes entry says GA, so the
  tier is Rodney's call.

## Where Rodney left off, 28 November 2026

Read this first when you come back. The guide is current to 28 November and
no pull request is waiting.

- **Drift, 23 November.** All eleven edits checked on the live Learn pages on
  28 November and kept, with six corrections; see the log. The one with a
  deadline: Copilot Studio onboarding for Defender real-time protection
  retires on 23 December 2026 and blocking rules do not migrate (7.3).
- **Two statuses moved by hand.** Multi-tenant agent management to preview
  and Agent 365 Business Analytics to Frontier preview, each on what its
  Learn page says. Cost Management stays at early preview: Learn lists it
  with no preview label and the Ignite post calls it a preview.
- **The licensing table follows the service description's core and premium
  columns** (2.1). The plan selector reads the licence table only and counts
  the E5-only row apart. A note under the table explains the Audit and
  eDiscovery row, which Learn prints as core Yes, premium No.
- **Ignite, 18 November.** Nine capabilities announced at Ignite are in the
  guide as early previews; two have since moved, above. Runtime protection
  stays at preview: the Ignite post says GA on Windows, the Learn pages and
  the Defender what's new do not.
- **The 10 November feed post went out** (Rodney, 28 November), with the
  status board as its image. It is marked posted; its link is not recorded.
  The 16 November digest shows 29 visitors in the week of 9 November, 22 from
  LinkedIn, 14 of them on 10 November, every one on chapter 10. LinkedIn's
  own numbers, sent on 29 November: 12 reactions, no reposts, 4 saves, 14
  clicks, about a third of the 26 October post, and the gap is reach: 369
  members against 2,181, with twice the click rate among them. The
  comparison is in `distribution/2026-11-10-linkedin-post.md`. The next digest
  draft starts from 10 November.
- **Next post, drafted.** `distribution/2026-11-28-linkedin-post.md`: a feed
  post led by the 23 December deadline, with the dated strip from 7.3 as its
  image, `distribution/2026-11-28-linkedin-cover.png`. Post it, then tell
  Claude the link. The draft in the 23 November digest leads with a Learn page
  rename and a documentation discrepancy, which `distribution/README.md`
  keeps out of posts; do not post that one.
- **Images, 29 November.** The stale ones are replaced from Learn: both 5.1
  screenshots and the 6.5 tools registry, with the Risk details pane now in
  5.3. The retired SDK diagram in 5.4 is gone; the chapter 4 map covers it.
  Two deck slides wait on Rodney: the Shadow AI page in 5.5 needs a capture
  from a tenant, because Learn has no screenshot of it, and the exposure map
  in 5.5 shows a tenant name and an AWS account number to confirm as cleared.
- **Open, small.** The dated strip in 7.3 says "Until now" and needs new
  wording after 23 December 2026. The digest has no web search key
  (issue #10). Not checked again on 28 November: the pages the 23 November
  drift report listed as needing no edit.

## Where Rodney left off, 10 November 2026

Read this first when you come back. One pull request carries everything from
10 November; merging it also closes the 9 November drift pull request (#79)
and the article pull request (#78), because their commits are in it.

- **Drift, 9 November.** Both edits checked on the live pages and kept: fixed
  outbound IP addresses for Connected platforms (5.4), and Defender for
  Endpoint finding Visual Studio Code extensions from installed-extension
  data without a run (5.5). Added on review: an inventory entry is not proof
  of use (5.5) and Agent 365 SDK 2.0 with its migration page (5.4). Review
  date 10 November.
- **Chapter 10 is a status board.** The digests of 26 October, 2 November and
  9 November put 44, 94 and 73 per cent of visitors on chapter 10, which was
  a flat table that clipped on a phone. It now has a status meter that
  filters, product chips, a find box, a link from every row to the section
  that explains it, and cards on a phone. The hero carries the same meter
  and the three newest changes; sections changed in the last fortnight carry
  an Updated marker. See the log.
- **`changes.html` is live with this merge.** Built on 21 October and never
  merged; now brought up to date.
- **The drift workflow syncs its own static copies.** It runs
  `check_pages.py --fix` before the check and commits `changes.html` and
  `sitemap.xml`, so drift pull requests stop arriving with a stale sitemap
  and the false "chapter 2 differs" line.
- **The article for the week of 9 November is updated and ready** in
  `distribution/2026-11-09-linkedin.md`: eight bullets, the discovery
  sentence corrected against the 9 November Learn change, a second cover
  showing the status board. Three Low writing-review flags wait on Rodney;
  the default is keep.
- **Use case classification is in 6.4** (10 November, added in the
  pre-merge review). Agent Map classifies every eligible agent session into
  a predefined business use case, on by default, with an opt-out under
  Agents, Settings. The setting, who can change it and what happens to
  earlier results are in the guide as a Frontier preview control. The value
  and return-on-investment reporting built on it stays out, by the
  11 October decision on the Consumption Dashboard; see Out of scope. Take
  the paragraph out if you would sooner not cover it.
- **The week of 26 October is explained, and the native-post test is run.**
  Rodney posted the 25 October feed post with the chapter 4 map, from the
  draft on the closed pull request #73, and said so on 10 November. It drew
  3,605 impressions, 74 per cent out of network, 30 saves, 5 reposts, 19
  followers and 40 clicks; the article of 6 October drew 986 impressions, 2
  saves and no followers. Numbers side by side in
  `distribution/2026-10-25-linkedin-post.md`.
- **Format decided: post-first** (Rodney, 10 November). The weekly update is
  a feed post with an image; the article is kept for a quarterly piece. The
  digest now generates a feed post draft from the changes dated after the
  last posted update, and says so when nothing has moved. A feed post for
  today is drafted in `distribution/2026-11-10-linkedin-post.md` with the
  status board as its image. Mark each post `**Status: posted` when it goes
  out; the next draft starts from that file's date.
- **The 21 October native post draft was dropped** unmerged; the 25 October
  one superseded it.

## Where Rodney left off, 6 November 2026

The older handoff, kept because most of its list is still open.

The 2 November drift pull request (#74)
was reviewed and extended on 6 November: every proposed edit checked against
the live page, Defender for Endpoint local agent discovery moved to GA on its
October what's new entry, the two status conflicts (`defender-posture`,
`mde-runtime`) kept at preview with dated notes, and the November
announcements (Execution Containers GA, Project Perception direction, the
Manage agents page) folded in. Merged on 6 November, together with #77, which
adds announcement-feed discovery to the drift watcher (new posts arrive as
coverage candidates, feed failures are reported, never passed as "no
changes"). The Agent 365 Action Center (3 November Gartner MQ post) has no Learn
page yet and is deferred; see the pull request body. Rodney skipped the
25 October native feed post (PR #73, closed unposted) and will post one
article in the week of 9 November instead, drafted in
`distribution/2026-11-09-linkedin.md` with the chapter 4 map as its cover:
seven product changes from 11 October to 6 November, led by Defender for
Endpoint discovery reaching GA. The older list below is kept because most of
it is still open.

1. **The 6 October article is live and logged** (18 October, focus 4 row in
   the log). Still only Rodney can edit the live copy: the registry sync
   bullet wants "and" after "Connected platforms".
2. **Decide the weekly format: native post or article.** A second review
   (6 October) argues for a native feed post each week, under about 1,300
   characters, one change led, two or three more named, the guide linked
   once in the body, and the article kept for a quarterly piece. The
   21 September decision was the article, with the LinkedIn referrer as the
   test. Evidence so far: article week 1 brought 10 LinkedIn visitors, the
   week with no article brought 4, article week 2 brought 13 (986
   impressions, 39 article views; see the log row of 18 October), and a
   native post was tried on 26 October: 49 LinkedIn visitors, 3,605
   impressions, 30 saves, 19 followers (see the log row of 10 November and
   `distribution/2026-10-25-linkedin-post.md`). That is the 45 LinkedIn
   visitors the 2 November digest could not explain.
   Recommendation, 10 November: a feed post with an image every time there
   is something to say, the article kept for a quarterly piece. One caveat:
   the post differed from the article in format and in carrying a new
   diagram, so every feed post needs a real visual. Decided by Rodney on
   10 November: post-first. `feed_post` in `scripts/feedback_collect.py`
   generates the weekly draft; `article_draft` stays for the dev.to
   cross-post.
3. **Candidate for the next focus 2 week: a permissions table in 5.4.**
   One row per Connected platforms provider: credential type, the read
   permission set, whether delete is required, optional or absent, and the
   extra grant observability needs. Bedrock (two sets, Classic and
   AgentCore; delete opt-in; S3 or CloudWatch for activity) and Vertex AI
   (service account key; delete in the base set; four BigQuery, Monitoring
   and Trace roles for observability) are documented in enough detail; the
   other five pages are thinner. Source each cell from its setup page.
4. **Two claims from that review not to repeat.** The Learn hub was not
   renamed on 28 September; that is the page's ms.date. The guide's
   5 September cache already carried the Connected platforms title, so the
   rename sits between the April announcement and 5 September. And the
   graphic point stands: Foundry integrates automatically and is not a
   Connected platforms provider, so it should not sit under that label.
5. **Credentials to add, in any order, one at a time:** `GOOGLE_CSE_KEY`
   and `GOOGLE_CSE_ID` (Google Programmable Search, free, no card; Brave
   needs a card, so `BRAVE_API_KEY` is the fallback), `BLUESKY_HANDLE` and
   `BLUESKY_APP_PASSWORD` (bsky.app, Settings, App passwords),
   `MASTODON_INSTANCE` and `MASTODON_TOKEN` (your instance, Preferences,
   Development, scope write:statuses), `DEVTO_API_KEY` (dev.to, Settings,
   Extensions). All go in Settings, Secrets and variables, Actions. Plus the
   Bing Webmaster Tools and Google Search Console meta-tag codes, which
   Claude puts in both page heads. Steps in `scripts/README.md`. Nothing
   breaks while any are missing.
6. **Two drafts still unsent:** the curator email in
   `distribution/2026-09-27-curator-intune-newsletter.md` (from Rodney's own
   address, recipient to confirm) and the feed post in
   `distribution/2026-09-30-linkedin-post.md`, which now carries the 5.5
   table on its own since the article dropped that bullet.
7. **The claude.ai copy of `ai-writing-review`** still has the 17-tell
   checklist. The 19-tell version is in the local skill; upload the zip
   Claude packaged on 6 October, or ask for it again.
8. **Four pull requests from the 11 October site review, merge in order:**
   #61 video chapter buttons, #62 static copies of the data values, #63
   guide.js parts, then the September announcements pull request. Each is
   stacked on the one before, so its diff shrinks as the earlier ones merge.
   After the last one merges, the live page shows the 11 October review
   date.
9. **Closed on 15 December 2026: spending policies in chapter 6.** The
   11 October decision put a spending policy section in chapter 6 once a
   Learn page existed. Learn has the pages now, and Rodney decided not to
   write it: FinOps is out of scope. See Out of scope.

## Target

2,000 high-value visitors a week to
[rodneymhungu.github.io/agent-365-guide](https://rodneymhungu.github.io/agent-365-guide/).

High-value means the reader is a security, identity, compliance or endpoint
engineer who runs Entra, Purview, Defender or Intune, or the person who buys
Agent 365 for them. The proxy signals are the referrer (a Microsoft tenant,
Teams, LinkedIn, a search query that names Agent 365, Entra Agent ID, Purview
or Defender), the sections opened (anything in chapters 5 to 10 counts;
bouncing off the hero does not), and public mentions found by the digest.

Measured by GoatCounter, reported every Monday in the digest issue labelled
`digest`. The digest states visitors against this target and names the
week's focus.

## Where we are

| Week of | Visitors (7 days) | Top referrers | Notes |
|---|---|---|---|
| 31 August 2026 | 1 | direct | Baseline. Guide published 4 September. |
| 7 September 2026 | not measured | not measured | GoatCounter returned HTTP 404 to the digest: the secret held a bad copy of a good token. |
| 14 September 2026 | not measured | not measured | Drift pull request #16 sat unmerged for a week. Nothing shipped. |
| 14 September 2026 | 24 | LinkedIn 11, direct 9, Teams 3 | Measured on 21 September once the token was fixed. Eleven sections opened; 5.1, 2.2, 10, 3 and 2.1 most. |
| 21 September 2026 | measuring | measuring | Catch-up week: focus 1, 2 and 3 all shipped, see log. Analytics restored 15:36; the first live digest is the second one dated 21 September. |
| 28 September 2026 | 26 | direct 18, LinkedIn 4, static.microsoft.com 3 | From the 6 October digest, re-run by hand after the 5 October crash. Most opened: 4.1, 10, 9, 2.1. |
| 5 October 2026 | 53 | direct 30, LinkedIn 13 (web 9, app 4), Teams 6 | From the 12 October digest. Busiest day 9 October with 11. Most opened: 4.1 and 7.2 (7 each), 2.1, 6.4, 5.3. The 6 October article was posted this week. |
| 12 October 2026 | 25 | direct 15, Teams 4, LinkedIn 3, Bing 1 | From the 19 October digest. No post. Most opened: 7.2 (5), 2.2 (4). |
| 19 October 2026 | 34 | direct 15, LinkedIn 9, Teams 2 | From the 26 October digest. No post. Most opened: 10 (15), 4.1 and 2.1 (7 each). |
| 26 October 2026 | 66 | LinkedIn 49 (web 45, app 4), direct 8, Teams 3, Substack 1 | From the 2 November digest. The best week so far: 36 visitors on 26 October alone, 62 of the 66 on chapter 10. Source: the 25 October feed post with the chapter 4 map, posted about 26 October and logged on 10 November. |
| 2 November 2026 | 15 | direct 10, LinkedIn 3 | From the 9 November digest. No post. Chapter 10 took 11 of the 15. |
| 9 November 2026 | 29 | LinkedIn 22 (web 21, app 1), direct 5, Teams 2 | From the 16 November digest. 14 visitors on 10 November; all 29 opened chapter 10, with 2.1 next at 5. Source: the 10 November feed post with the status board image, confirmed by Rodney on 28 November. |
| 16 November 2026 | 6 | LinkedIn 6, direct 1, github.com 1 | From the 23 November digest. No post. Chapter 10 most opened. The Ignite update went live on 18 November. |
| 23 November 2026 | 11 | LinkedIn 8, direct 2, Bing 1, rodneymhungu.com 1 | From the 30 November digest. No post that week. Chapter 10 most opened (12), then 2.1 (3). |
| 30 November 2026 | 14 | LinkedIn 13, direct 7 | From the 7 December digest, whose referrer counts add to more than its visitor count. No post. Chapter 10 most opened (20). |
| 7 December 2026 | 6 | direct 6 | From the 14 December digest. No post. 2.1 most opened (6), ahead of chapter 10 (4) for the first time. |

## The weekly rotation

One focus a week, in this order, then repeat. Catch-up weeks may do more
than one. The digest names the current focus so nobody has to count.

| # | Focus | What "done" looks like |
|---|---|---|
| 1 | Split a section into its own indexable page | A new `*.html` at the repository root with its own title, description, canonical link and JSON-LD, listed in `sitemap.xml`, linked from the section it came from, rendering status from `a365-data.js`. |
| 2 | Build or extend a lookup table | A table a reader can scan in ten seconds: licence, preview against GA, control to scenario. Every row sourced at the point of use; status rendered from the data block, never typed. |
| 3 | Write the changed-this-week note | Merge the open `learn-drift` pull request, then add one entry to `changes` in `a365-data.js` that says what moved and links the Learn page. If nothing drifted, say so in the digest and skip. |
| 4 | Distribution | A LinkedIn feed post with an image whenever something has moved, with the guide linked once (decided 10 November 2026, replacing the fortnightly article of 21 September; the article is kept for a quarterly piece). The Monday digest carries a ready draft, built from the `changes` entries dated after the last posted update. Drafts live in `distribution/`, one file per post with its cover image. Plus, when there is one, a follow-up to a session audience or an account outreach. Record each in the log with the link and the referrer to expect. |

Every week, whatever the focus: check GoatCounter referrers, not just paths.
A path tells you what people read. A referrer tells you who sent them and
whether they are the reader this guide is for.

## Blockers that only Rodney can clear

1. **GoatCounter token: cleared on 21 September.** The 404 was a bad copy of
   a good token in the GitHub secret. If it recurs: tokens are at
   rodneymhungu.goatcounter.com/user/api; test one with a direct call to
   `/api/v0/me` before saving it with `gh secret set GOATCOUNTER_TOKEN`.
2. **Brave Search key.** Issue #10. Optional, but without it the digest
   never sees public mentions, which is the only distribution feedback loop
   that does not depend on the referrer.

## Out of scope

Decided by Rodney, with the date, so nobody re-opens these by accident.

| Since | Topic | Decision |
|---|---|---|
| 15 December 2026 | FinOps: Agent 365 Cost Management and Business Analytics | Out of scope. Rodney: it is not for security and compliance engineers, but they need to know what it is. The guide keeps one paragraph in 2.1 (what FinOps is, the two products, who they are for, and that a user at a spending limit loses access), the two licence rows in the 2.1 table and the two board rows. No section on spending policies, no 4.1 row, no page of its own. Drift pull requests that touch the usage-based billing or Business Analytics pages need no prose beyond keeping that paragraph and the two board notes true. This replaces the 11 October row below. |
| 21 September 2026 | Microsoft 365 Government Community Cloud (GCC, G7) availability | Out of scope. GCC is a United States programme and this guide's readers are not in it. The service description's "GCC Availability" column is not tracked and chapter 2 carries no GCC caveat. Reopen only if a reader asks for it explicitly, through an issue. Drift pull requests that mention GCC changes can be merged without adding prose. |
| 10 November 2026 | Business use cases for agents (Frontier) | Partly. The Use case classification setting is in 6.4: it is on by default, classifies agent sessions, and an administrator can turn it off, which a compliance engineer needs to know. The adoption, duplication and return-on-investment reporting built on the classifications is out of scope, for the same reason as the Consumption Dashboard. Added by Claude in a pre-merge review; Rodney to confirm or remove. |
| 11 October 2026 | Cost management and the Consumption Dashboard | Replaced on 15 December 2026 by the row above. As decided then: partly. Spending policies (credit caps and model allow-lists per group) are in scope as a chapter 6 section once a Learn page exists; see item 9 above. The Consumption Dashboard's credits-to-value reporting is out of scope: a finance report, not a control a security or compliance engineer deploys. Reopen only if a reader asks. |
| 6 October 2026 | FedRAMP and other US federal authorisations | Out of scope, for the same reason as GCC: the guide is for commercial customers in Europe and worldwide, and no European buyer decides on FedRAMP. The 5 October drift run added a FedRAMP High sentence to 2.1; it was taken out before merging. The drift prompt now names GCC and FedRAMP as out of scope, so future runs note them in CHANGES.md without editing prose. Data residency and the EU Data Boundary stay in 5.6. |

## Log

Newest first. One line per item shipped, with the pull request.

| Date | Focus | Shipped | Evidence |
|---|---|---|---|
| 29 December 2026 | 3 | Rodney switched the weekly verification from shadow to on: from the next run it merges its own verified pull request when `publish_gate.py` prints PUBLISH. Step 0.3 of the runbook now lets a run go ahead when the only pull request in its way is a `needs-rodney` one from a `hold/` branch. | #110, #112 |
| 29 December 2026 | 3 | The four edits held since 22 December, merged on Rodney's word after a second reading on live Learn, review clean. 5.5: Defender discovery covers Linux in preview, forty-three tools, and Linux MCP discovery needs the Insiders-Slow channel. 5.2: the Single Agent Map shows up to fifty connected agents. 5.4: Oracle and OpenAI whole-organisation connections are not fully secretless. 7.5: an MCP firewall rule can be limited to local agent types, in preview. The four changes entries dated 29 December. The decisions #106 left open moved to issue #111. No tier moved. | #106 |
| 29 December 2026 | 3 | Weekly verification of the 28 December drift run (#107), started by the schedule and finished in a session with Rodney after step 0.3 stopped it on #106. The one drafted edit was read on the live Learn support matrix. Kept: 5.5, sixty-eight tools on Windows, with Osaurus and Unsloth Desktop in the table, and fifty-nine on macOS. Corrected: the second statement of the Windows count above the 5.5 tool table, which the drift run left at sixty-six; the Windows Subsystem for Linux count in the same sentence, three to forty-three; the changes entry, extended and dated 29 December. Dropped: none. Left in #106: Linux discovery in 5.5. No tier moved. | #109 |
| 22 December 2026 | 3 | First unattended verification, of the 21 December drift run (#103). Each drafted edit read on the live Learn page. Kept: 5.2, the agent map opens from Agent Map in the left navigation; the board notes on the Shadow AI and Local agents pages. Corrected: 6.3, the count of four rules is attributed to Learn and a changelog aside went; 7.3, the default rule alerts without blocking, and the clause that put agent, user and tool in `BehaviorInfo` went, because Learn keeps them in `BehaviorEntities`; three changes entries reworded. Dropped: none. Moved to #106: the 5.5 edit on Defender discovery for Linux and WSL, which still had a must-fix after two review rounds. No tier moved. | #105 |
| 15 December 2026 | 3 | Four statuses follow Learn's labels, in their own pull request as the guard asks: `registry-sync` GA to preview, `third-party-observability` Frontier to preview, `connected-agent-id` and `dynamic-agent-risk` early preview to preview. Two sentences in 5.4 trimmed to match. None moves to GA. Prepared for Rodney, who decides by merging. | #101 |
| 15 December 2026 | 3 | Drift runs of 30 November, 7 and 14 December reviewed as one, each edit checked on the live Learn page and kept, with nine corrections. 2.1: Learn's sentence says extending Microsoft security features to agents requires Microsoft 365 E7, then that Agent 365 is included in E7 and sold as an add-on; the run had written "E7 or Agent 365". 5.3: the one-hour lag is no longer on Learn and went. 5.4: the sentence saying the badge follows Learn's preview label went, because the guard had put the tier back; the observability page's name and the Frontier wording corrected; changelog asides about what Learn used to say removed. 7.1: the ninety-day retention of detections is no longer on Learn and went; the registry page asks for E7 or Agent 365 to view agent risk where the Entra page asks for E7, and the section now says so. 7.3: the indicator list followed the retired page and now follows Learn's examples by dimension. Review date 15 December. Checked and unchanged: the agent map page, which the run could not reach, loads. No tier moved; four wait on Rodney. | #100, which supersedes #96 |
| 15 December 2026 | 2 | FinOps decided out of scope by Rodney. 2.1 gains one paragraph: what FinOps is, Cost Management and Business Analytics in a sentence each, that both sit with the budget owner, and that a user at a spending limit loses access until the next month. The `business-analytics` board note now gives Learn's condition of 50 Copilot licences. Out of scope table and item 9 updated. | #100 |
| 15 December 2026 | 3 | Entra's what's new, at Rodney's request. 6.6: Agent ID lifecycle policies (three rules, three actions, priority, licence), the default inactivity policy with its 60, 90 and 455 day stages, hard deletion protection and eligible Azure resource roles for agents in PIM. 7.1: Conditional Access policy plans; Dynamic permissions, which has a Learn page, so only Dynamic Conditional Access stays announced direction. Five status rows added: `agent-lifecycle-policies` GA on the November 2026 what's new entry, the other four preview. Six changelog-voice flags from the writing review applied, approved by Rodney. FinOps pages reviewed and not added; the review is at the top of this file. | #100 |
| 15 December 2026 | Images | Dynamic agent risk from Learn. 7.3: the Cloud agents inventory in place of the details pane screenshot, which Learn removed, with three callouts, and the Local agents inventory beside it. 7.1: one agent's risk summary. The 7.3 strip's first label is "Before 22 November". Tenant captures put off to the Christmas design review; the shot list is at the top of this file. Checked in the browser at desktop width. | #100 |
| 29 November 2026 | Images | Stale images, the rest of the 28 November check. 5.1: the registry and overview screenshots replaced with two newer ones from Learn's Agent registry page that show the Connected platforms card under its current name; Learn's own two still say Registry sync. 5.3: the Risk details pane in place of the overview card, which moved to 5.1. 5.4: the SDK diagram removed, since Learn swapped it for an unlabelled one and the chapter 4 map draws the same routes. 6.5: the tools registry in its current layout, with cards by tool type. 5.5: the discovery caption says the capture's title still reads preview. Not replaced: the Shadow AI deck slide (Learn has no screenshot) and the exposure map deck slide (tenant name and AWS account number to confirm). Checked at 375 and 1440 pixels. | this pull request |
| 29 November 2026 | 4 | LinkedIn analytics for the 10 November feed post recorded from Rodney's screenshot, read at about nineteen days: 12 reactions, 1 comment, no reposts, 4 saves, 3 followers gained, 14 clicks to the guide plus 1 on the profile button. Against the 26 October post at two weeks: 43, 7, 5, 30, 19 and 40 plus 3. Members reached: 369 against 2,181 (Rodney, the same day); impressions and the out-of-network share not recorded. Reading: a sixth of the reach, and those reached clicked at twice the rate, 3.8 per cent against 1.8. Differences noted, not separable on two posts: a screenshot of a table against a new diagram, a narrower lead, and paragraphs that went out run together. The 28 November draft now says to check the empty lines after pasting. | `distribution/2026-11-10-linkedin-post.md` |
| 28 November 2026 | 4 | The 10 November feed post logged as posted, about 10 November, with the status board image, on Rodney's word on 28 November. Link and LinkedIn analytics not recorded. GoatCounter, from the 16 November digest: 29 visitors in the week of 9 November against 15 the week before, 22 from LinkedIn, 14 on 10 November, all 29 on chapter 10. Against the 26 October post's week: 66 visitors, 49 from LinkedIn. The article drafted for 9 November is marked not sent. | `distribution/2026-11-10-linkedin-post.md` |
| 28 November 2026 | 4 | Feed post drafted in `distribution/2026-11-28-linkedin-post.md`, 1,225 characters, three changes: the 23 December retirement of the old Copilot Studio onboarding for Defender real-time protection, with blocking settings that do not migrate; the unredacted prompt evidence device setting in Defender for Endpoint runtime protection; the service description's core and premium split. Image: the 7.3 dated strip under a title, `distribution/2026-11-28-linkedin-cover.png`, 1920 by 1080. It repeats nothing from the 10 November post. Not yet posted. Writing review: three notes, none applied. | this pull request |
| 28 November 2026 | Images | Every image checked: the nineteen Learn-sourced ones against their Learn pages by file name, shape and date, and twenty of the forty-two looked at against the guide's text. Fixed in 7.3: the setup checklist screenshot, which showed the retiring Copilot Studio step and which Learn has removed, gives way to a dated strip built in the page (`#fig-rtp-deadline`); the workshop agent page, a design mock with misspelt labels, gives way to Learn's inventory screenshot with the details pane open; Learn's prompt evidence collection screenshot is new. Still to fix: the Registry sync name in the two 5.1 screenshots, the old SDK diagram in 5.4, the replaced tools registry image in 6.5, and the Shadow AI page in 5.5, which needs a capture from Rodney's tenant. The strip's first label, "Until now", and the strip itself need rewording after 23 December. | #91 |
| 28 November 2026 | 2 | A note under the 2.1 licensing table for the Audit and eDiscovery row, which the service description prints as core Yes, premium No: the core column is what a Microsoft cloud subscription already includes, so the capability is there with or without the add-on. Both pages. Plan brought up to date for 18 and 28 November, with the visitor rows for the weeks of 9 and 16 November. | this pull request |
| 28 November 2026 | 3 | Two status moves, by hand, each on its live Learn page: multi-tenant agent management from early preview to preview (its Learn page is titled preview and says public preview), Agent 365 Business Analytics from early preview to Frontier preview (every Business Analytics row in the service description is labelled Frontier public preview). Cost Management stays at early preview. Neither is a move to GA. | #89 |
| 28 November 2026 | 3 | Reviewed the 23 November drift pull request, each of its eleven edits against the live Learn page, and merged it with one review commit. Kept: Copilot Studio onboarding for Defender real-time protection retires on 23 December 2026, blocking settings do not migrate, automatic tenant-level onboarding in public preview from 22 November (7.3); one Intune and Defender profile for agent-native event inspection, network inspection and prompt evidence collection, with prompt evidence sent unredacted and default-on planned, and two preview known issues (7.4); sixty-six Windows tools in the support matrix and the Global Secure Access discovery rewrite (5.5); the multi-tenant Learn page (5.1); the service description's core and premium columns (2.1); the on-behalf-of rule scoped to hosted confidential-client agents (6.8). Corrected: one setup step remains in 7.3, not two; the 7.3 sentence that said the Copilot Studio step had left the Get started page; a single-instance agent ID uses a credential configured on the blueprint (6.8); a sentence about the documentation cut from 7.4; shadow AI sync and the OpenClaw block need E5 or E7 in the premium column too. In `guide.js`, the plan selector's base message no longer says rules work without the add-on, the E5-only row is counted apart, and the six rows of the prerequisites table are no longer counted or greyed as capabilities. Review date 28 November. Not checked again: the pages the drift report listed as needing no edit. | #83, #88 |
| 18 November 2026 | 3 | Two corrections found while checking the Ignite update. 7.4: the Beta Channel step is gone from runtime protection's prerequisites, on the setup page and the July 2026 Defender what's new. 6.5: Learn's tools registry page moved to agent-tools-overview and the guide's links follow. Two changelog entries. | #86 |
| 18 November 2026 | 3 | Ignite 2026 update (announcements of 17 November). Nine capability rows added as early previews, on the Ignite post alone with no Learn page: Entra Agent ID for connected platform agents with secretless authentication, Entra Agent ID for local agents, local agent governance across Intune, Defender and Global Secure Access, Dynamic Agent Risk, Purview detection and blocking of sensitive data in local agents, Business Analytics, Cost Management, multi-tenant agent management and the Action centre. Chapter 2 gains the Ignite licensing paragraph on both pages. No status upgraded: runtime protection stays at preview because the Learn overview and the Defender what's new do not carry the GA the post claims, and the Connected platforms caveats stand. Seven changelog entries; review date 18 November. Writing review: six fixes applied. | #85 |
| 10 November 2026 | Plumbing | Post-first, decided by Rodney on the 26 October result. The digest generates a LinkedIn feed post draft, not an article: plain text, up to four changes of one paragraph each, the two closing lines, under 1,300 characters with room left for the paragraph that names the image. It carries the changes dated after the last posted update, found from the newest `distribution/` file marked `**Status: posted`, so a skipped week loses nothing and no change is posted twice; with nothing new it writes no draft and the digest says so. The article shape is still written every second week for the dev.to cross-post. Rule 4 of the weekly rotation updated to match. | this pull request |
| 10 November 2026 | Structure | Pre-merge review of the status board against how the guide is used: shared in Teams and LinkedIn, steered by the Monday digest. Four additions. A Clear filters control whenever a filter is on (before, a status filter could only be undone by pressing the same segment again). The address bar follows the status and product filters and a Copy link to this view control copies it, so a filtered view can be sent to a customer. Each status or product filter a reader uses is counted once per visit and listed in the digest under "Status board filters used"; what is typed in the find box is never recorded. The hero's latest changes are cut to two lines each. Thirty-four controls with the new 6.4 row. | this pull request |
| 10 November 2026 | Structure | Chapter 10 rebuilt as a status board, on the evidence that it is the landing section (44, 94 and 73 per cent of visitors in the last three digests) and that its table clipped two columns on a phone. A meter counts the controls by status and filters on click; product chips and a find box narrow the list; each row carries a status stripe and a link to the section that explains it, from a new `sec` field on every capability; at 760px and below each row is a card. The same meter sits under the hero with the three newest product changes, the end of chapter 10 lists the five newest and three ways onward, and sections a product change touched in the fortnight before the review date carry an Updated marker and a dot in the contents panel. The board's rows are a static copy written by `check_pages.py --fix`, so crawlers and readers without JavaScript see the statuses; a link can open the board filtered (`?status=preview&product=defender#s10`). Identity unchanged: same type, palette, borders and offset shadows. Rendered at 390, 768 and 1440 in light and dark: no overflow, no script errors, filters, GA only switch and deep link exercised. | this pull request |
| 10 November 2026 | 1 | `changes.html`, the changelog on its own page, built on 21 October and merged now: own title, description, canonical link and JSON-LD, in the sitemap, entries grouped by month and date with an anchor per date. Static copy of the `changes` array, regenerated and checked by `check_pages.py`. | this pull request |
| 10 November 2026 | 3 | Reviewed the 9 November drift pull request against the live pages and merged it into this one. Kept: Connected platforms connect from a fixed set of outbound IP addresses, and a blocked connection can show an authentication error (5.4); Defender for Endpoint finds Visual Studio Code extensions from installed-extension data without a run (5.5). Added: an inventory entry is not proof of use (5.5); Agent 365 SDK 2.0 and the .NET `authToken` change, from the new migration page (5.4). Added in the pre-merge review: use case classification (Frontier), on by default with an opt-out, as a paragraph in 6.4 and a row on the board; its value reporting stays out of scope. Review date 10 November. Writing review on the new prose: two flags in my own sentences reworded before commit (a staged "One does not:" in 5.4, a repeated "Every" opening chapter 10). | #79 and this pull request |
| 10 November 2026 | Plumbing | The drift workflow runs `check_pages.py --fix` before its check, commits `changes.html` and `sitemap.xml`, and reports what still fails in the check's own words. Before, every drift pull request arrived with a stale sitemap and a fixed "chapter 2 differs" line whatever had failed. The prompt tells the model to give a new capability a `sec` and to leave the static copies alone. | this pull request |
| 10 November 2026 | 4 | The 25 October feed post logged as posted, about 26 October, with the chapter 4 map: 3,605 impressions (74% out of network), 2,181 members reached, 43 reactions, 7 comments, 5 reposts, 30 saves, 19 followers gained, 40 clicks to the guide; GoatCounter counted 49 LinkedIn visitors that week, 62 of 66 visitors on chapter 10. Against the 6 October article: 3.7 times the impressions, 3.8 times the visitors, 15 times the saves. The native-post test from 6 October is therefore run and the post won, with the caveat that it also carried a new diagram. Draft and cover restored from the closed pull request #73. A feed post in the same shape drafted for 10 November with the status board as its image; the feed post format added to `distribution/README.md`. | [post](https://lnkd.in/p/eSvCrqWR) |
| 10 November 2026 | 4 | The article for the week of 9 November updated for the 9 November drift and the redesign: discovery sentence corrected, a bullet for the outbound IP addresses (eight bullets), the "Also new" bullet leads with the status board, a second cover rendered from the board. Writing review of the changed passages logged in the file: three Low flags, none applied. | this pull request |
| 6 November 2026 | 4 | LinkedIn article for the week of 9 November drafted in `distribution/2026-11-09-linkedin.md`, replacing the unsent 19 October article and the 25 October native post (#73, closed unposted at Rodney's call). Seven product changes from 11 October to 6 November, curated by hand because the 2 November digest draft covered only its fortnight: Defender for Endpoint discovery GA leads (endpoint, after two identity-led drafts), then runtime protection's supported agents and Intune template, agent-risk Conditional Access needing P2 or E5, Connected platforms observability and its billed queries and audit gap, prompts and responses in Azure agent observability data, duplicate registry entries, and the three kinds of MCP server; the chapter 4 map as the "Also new" bullet and the cover, re-rendered so the discovery badge reads GA. Execution Containers offered as an optional bullet, since it is not on Learn. Not yet posted. Writing review: three low flags; Rodney applied flag 1 (the Researcher and Analyst sentence now names the Manage agents page) and kept 2 and 3. | this pull request |
| 6 November 2026 | 3 | Reviewed and extended the 2 November drift pull request, each edit checked against its live source. Verified and kept: activity metrics scoped to third-party agents (first-party agents report without the licence), the Databricks-managed service principal for Genie, Prompt Shields block events for Copilot Studio recorded as behaviours (7.3 needed no edit). Moved on release-notes evidence: Defender for Endpoint local agent discovery to GA for Windows and macOS (October what's new; WSL and macOS VS Code extension entries stay preview; matrix now 62 Windows, 59 macOS tools). Kept at preview with dated notes: posture risk (XDR what's new still says preview) and runtime protection (Intune's template is GA with a new AI agent runtime inspection setting, the Defender feature is not). Added: the Manage agents page to 6.1 and 6.4 with the creator-shared against organisation-published distinction, Execution Containers GA on Windows with Agent 365 integration still upcoming (7.4), and a two-sentence direction note on Dynamic Permissions, Dynamic Agent Risk, Dynamic Conditional Access and Project Perception (7.1). Deferred: the Action Center, blog-only, no Learn page. Seven changelog entries; review date 6 November. Merged the same day with #77, which adds announcement-feed discovery to the watcher. Writing review: three flags, all applied (a duplication, a narrowed claim, a wrong attribution). | #74, #77 |
| 25 October 2026 | Structure | Chapter 4's Figure 3 rebuilt as a three-band map: the four routes an agent takes into Agent 365 (built in, with the SDK, Connected platforms, on the device), the control plane, and the products that enforce, with status badges on the routes from the data file. The idea came from a community architecture overview by Russell Hockley; the content comes from Learn's Choose an Agent 365 integration option page, now cited in chapter 4. The old hover-pillar SVG and its script and styles are gone. Built as an HTML grid, not SVG, so the text wraps at 390px and the badges use the same spans as the rest of the page; README says so. The top bar carries one name on both pages (the "Agent control atlas" label is gone) and fits a phone in two balanced rows, one row from 621px up. Writing review: one flag applied, "data block" in reader copy. | this pull request |
| 25 October 2026 | 3 | Merged the 19 October drift pull request after checking each edit against the Learn page it cites. Brought up to main first: #71 had changed chapter 2 and 5.4 after it branched, so its 5.4 observability edit was already in and was dropped. Kept: first-party agents cannot be reassigned (6.3). Decisions closed on Learn: 5.1 says one Copilot Studio agent can appear twice; 5.4 gains the read-only model, key-based credentials, deletion reconciliation and the Purview audit log gap for connection actions; 6.5 cites the new MCP server options page and the CLI evaluate step. Work IQ MCP keeps its name, the options page still uses it. Four changelog entries. | #69 |
| 18 October 2026 | 3 | Closed every open decision from the 12 October drift report, each checked on Learn first. 5.4: observability on Connected platforms now covers five platforms (Agentforce and Databricks Genie joined), each connection has a Collect agent observability data switch that is on by default and whose provider queries are billed, and the two Learn pages disagree about older connections, which the guide says; two onboarding walkthroughs (single agent with the Agent 365 CLI, bulk from one CSV with PowerShell) cited. 5.5 and 7.4: the Defender AI agent support matrix is now the source for both Defender columns of the lookup table, with Claude Desktop and two VS Code extensions gaining hooks, ChatGPT and Ollama Desktop gaining network inspection, Antigravity Desktop and Microsoft Scout discovered, and Codex CLI named by the overview but absent from the matrix. 5.6: the Azure agents data-residency page, prompts and responses included, per-platform switch-off. 2.1 and 7.1: agent risk-based Conditional Access needs Entra ID P2 or E5. Review date 18 October. Legibility pass: 5.4 split into shorter paragraphs, two long onboarding sentences split; rendered at 390 and 1440 in light and dark with no overflow and no script errors; no dashes, no US spellings, no broken anchors. Writing review: no flags beyond the two splits. | this branch |
| 18 October 2026 | 3 | Merged the 12 October drift pull request after checking each of its five edits against the live Learn page it cites: the Conditional Access licence notice ("Agent 365 licence will soon be required") is gone from the autonomous agents page, so 2.1 drops the "enforcement is coming" sentence; 5.5 says Defender lists a local agent only after it sees it run and that the list is not a software inventory; 5.6 scopes collection starting at trial or licence to third-party agents and ten named countries; 6.6 access packages grant delegated as well as application permissions; 7.1 says every policy in the Users assignment excludes agent users, and the widget note in guide.js now says the same. Also checked: the Identity Protection page still says its licence requirement is starting soon, so the chapter 7 sentence stands. Sitemap date synced with `check_pages.py --fix`. Writing review: one 5.5 sentence reworded ("observes it active"); changelog entries kept as changelog voice. Open from the drift report, not yet decided: the Connected platforms "Collect agent observability data" setting and its provider charges for 5.4, the new AI agent support matrix page for 7.4 and 5.5, agent risk-based Conditional Access needing P2 or E5 for 2.1 and 7.1, the Azure agents data-residency page for 5.6, and two uncited onboarding pages (CLI and bulk PowerShell). | #67 |
| 18 October 2026 | 4 | Second LinkedIn article, the 28 September and 5 October release note, posted about 11 October from `distribution/2026-10-06-linkedin.md` with an illustrated cover. Logged on 18 October with one week of LinkedIn analytics: 986 impressions (43% out-of-network), 661 reached, 39 article views, 19 reactions, 3 comments, 2 saves, no reposts. The 12 October digest shows the referrer: LinkedIn 13 against 4 the week before, so about one article reader in three reached the guide. This is the baseline for the native-post comparison; do not change the article generator before it. | [post](https://lnkd.in/p/exg_rJiH) |
| 11 October 2026 | 3 | Microsoft's September What's new post (30 September, Tech Community) checked against the guide. Three gaps closed: 6.3 lists the fifth management rule, Apply a template, and the conditions the post adds; 5.3 gains AI mode and 5.4 gains the Azure API Management integration, both as blog-only announcements at the early preview tier until Learn documents them, with a 4.1 row for the gateway. Cost management recorded as a scope decision above. Review date 11 October. | this pull request |
| 11 October 2026 | Plumbing | Three fixes from an outside site review: the eight chapter buttons under the 6.7 and 7.5 videos no longer all jump to the start; the review date, prices and key dates sit in the page text for crawlers and link previews, with `check_pages.py --fix` to rewrite them and a check that fails when they drift; `guide.js` runs each part on its own so one missing element cannot stop the rest. The first run of the new check also caught `dateModified` a day behind and the sitemap two weeks behind. | #61, #62, #63 |
| 6 October 2026 | 3 | Gaps raised by Rodney from a review elsewhere, each checked on Learn first. The guide now uses the current name, Connected platforms, in 2.1, 2.2, 4.1, 5.1, 5.4 and the chapter 10 rows. Corrected the same evening: Microsoft announced the feature as Registry sync (Message Center RM559615, 23 April 2026) and the Learn hub carried that title before being renamed by 5 September; five cited Learn pages still use the old name. 5.4 now says so in one sentence, with the announcement linked, so readers searching for the April name find it. 5.4 gains the observability split: the hub lists Bedrock, Vertex AI and Anthropic, with four coming soon, and the Frontier third-party observability page also lists Agentforce, which the hub does not. New Frontier capability row for third-party agent observability. Writing review: three wording fixes, observability moved to its own paragraph. | this pull request |
| 6 October 2026 | 3 | Closed the two open decisions from the 5 October drift report. 5.4 links all seven registry sync setup pages and says the permission scope varies (Vertex AI requires delete; Bedrock and Oracle are read-only with delete optional), correcting an overgeneralisation added in #51. 6.8 cites the new Create agentic user instances page: admins can create an instance on behalf of a manager. Status left at Frontier; the new page carries no preview notice, but tiers move only on release notes. Writing review: no flags. | #55 and this pull request |
| 6 October 2026 | Writing review | Whole-guide sweep with `pyramid-edit` and `ai-writing-review`, fifteen flags, all applied: 5.5 and 7.2 open on their verdict; 2.1 and 7.4 split into one claim per sentence; the hero names all five enforcing products; 4.1 lists all seven synced platforms; 3 points at 7.1, not 7; GSA spelled out; bare section numbers; "now" and three "matters" removed; the guard analogy in 3 cut. The `ai-writing-review` checklist was refreshed first with current-model tells ("this matters", copula avoidance, changelog voice). Kept as note-only: the short verdict that closes most sections. | this pull request |
| 6 October 2026 | 3 | Merged the 5 October drift pull request after checking each edit against the Learn text it cites: Conditional Access for agents licensing (E7, or Agent 365 with Entra ID P1 or Microsoft 365 E3), the SDK's observability packages deprecated in favour of the Microsoft OpenTelemetry Distro, registry sync scheduling no longer promised. Taken out: the FedRAMP High sentence, now out of scope. Added in review: 5.4 delete rights are optional, from the new per-platform setup pages, and 6.4's setting is now Agent and plugin access. Open decisions from the drift report: link the per-platform pages from 5.4 more fully, the new Create agentic user instances page for 6.8. | #51 |
| 6 October 2026 | Plumbing | The 5 October digest crashed before opening its issue: two guide changelog entries dated 27 September, one without a section, could not be sorted. The article draft now sorts on the date alone. FedRAMP and US government clouds added to Out of scope and to the drift prompt. | this pull request |
| 28 September 2026 | 3 | Merged the 28 September drift pull request after checking each edit against the Learn text it cites: the Risks column covers high, medium and low severity; agent deletion is a soft delete with a thirty-day window for any agent type; AI administrators can activate templates and delete instances; runtime protection deploys from the Defender portal as well as Intune and needs the Beta Channel in preview. Four changelog entries. Writing review: three changelog-voice phrasings removed from 5.3 and 7.4, one rhythm note on the changelog entries kept. Open decisions from the drift report: the 5.3 risk-type table left Learn, a new Activate governance action, and a new third-party agent observability page. | #48 and this pull request |
| 21 September 2026 | 3 | Merged the 21 September drift pull request after checking each claim on the live Learn page: Defender for Endpoint local agent discovery is GA (macOS still preview), Intune has a native Antivirus profile for agent-native runtime protection, Snowflake Cortex joins registry sync. Three changelog entries. Writing review: two "now/still" phrasings removed. | #25 |
| 27 September 2026 | Structure | Pyramid pass over the whole guide, seven flags applied: 5.4 and 6.1 open on their answer; 6.2 custom templates and 7.3 real-time coverage became tables; 5.5 names each tool once and points at the new table; 7.4 says which admin-centre page blocks what; 5.2 closes on a verdict. Writing review: no new flags. | #47 |
| 27 September 2026 | 2 | 5.5 gains "Which surface sees which tool, and which can block it": 13 rows joining the Shadow AI page, the Local agents page, Defender for Endpoint discovery and runtime protection, every cell from its Learn page, closing on two verdicts. Curator email and a mid-week feed post drafted in `distribution/`. | #46 |
| 22 September 2026 | Plumbing | Distribution automation built: IndexNow on every deploy; Bluesky and Mastodon post and dev.to draft on article weeks; "Questions the guide could answer" in the digest. Each needs its credential added as a secret; none added yet except the IndexNow key, which is public. | #43 |
| 22 September 2026 | 4 | Distribution channels researched and ranked in `distribution/CHANNELS.md`: search via IndexNow, a LinkedIn newsletter, Bluesky and Mastodon, dev.to, curator newsletters, Tech Community, Reddit and Q&A answering, awesome lists, user groups. Automation order proposed; nothing built yet. | CHANNELS.md |
| 22 September 2026 | 4 | First LinkedIn article, the 21 September release note, posted at 13:00 with the Defender local agents screenshot as cover. Expect the referrer www.linkedin.com in the 28 September digest, and section opens on 5.5, 7.4, 5.4 and 4.1. | [post](https://www.linkedin.com/posts/rodney-mhungu-18a26434_ive-updated-the-agent-365-field-guide-with-ugcPost-7507888290696491010-FqIJ) |
| 21 September 2026 | Images | Three Defender screenshots replaced with the Learn originals (CC BY 4.0, full resolution, no baked-in callouts): the local agents inventory in 5.5, the Claude Code block and toast and the prompt injection alert in 7.4. The other 27 deck slides stay because no Learn page shows the same view or the Learn version contradicts the prose. Rule: prefer the Learn original where it shows the same view. | #39 |
| 21 September 2026 | Plumbing | Tier changes are now human-only in code, not just in the prompt: `guard_tiers.py` reverts any tier the drift model moves and fails a pull request that moves a tier to GA without a release-notes link. The watcher tracks six product release-notes pages, filtered to lines about agents or MCP. | #36 |
| 21 September 2026 | Correction | Defender for Endpoint local agent discovery back to preview after Rodney caught it against the portal and the release notes. Drift prompt now requires a release-notes GA entry before any tier moves to ga. LinkedIn draft corrected. | #35 |
| 21 September 2026 | Plumbing | The Monday digest now carries a LinkedIn article draft every second week, built from the last fortnight's changelog entries without a model. First one lands 5 October. | #34 |
| 21 September 2026 | Writing review | `ai-writing-review` run over both pages: twelve flags, ten applied (changelog voice in 5.5 from the drift edit, "data block" in reader copy, a contrast rhythm in 4.1, closing verdicts for 6.7 and 7.5, small repetitions), two kept as note-only. | #24 |
| 21 September 2026 | Skim pass | "In a hurry?" line under the hero actions pointing at 4.1, 9 and 10. Four dense paragraphs became tables or a list: purchase prerequisites (2.1), roles by task (2.3), the three Global Secure Access features (5.5), the four Entra Agent ID objects (7.1). Stale worktree copy removed. Brave key surfaced under Action needed in the digest. | #23 |
| 21 September 2026 | 2 | Chapter 4 gains a scenario-to-control table (4.1): fifteen scenarios, each landing on the control, the enforcing product, a status badge rendered from the data, and the section to read. GA only hides the rows you cannot deploy yet. | #22 |
| 21 September 2026 | 1 | Chapter 2 published as its own page, `licensing.html`, with its own title, description, canonical link, card and JSON-LD, listed in the sitemap. Data, styles and behaviour moved to shared files so both pages render from one data object. A build check keeps the two copies identical. | #20 |
| 21 September 2026 | Plan | Tracking issue #21 opened and pinned so the plan is the first thing on the repository page. | #21 |
| 21 September 2026 | 3 | Merged the 14 September drift pull request: Local agents page now detects twenty-three tools and can block some of them. Changelog entry rendered in chapter 10. | #16 |
| 21 September 2026 | Plumbing | Drift pull requests and digest issues are now assigned to Rodney and mention him, so GitHub emails and notifies on every one. The digest lists any drift pull request older than two days, states visitors against the target, and names the week's focus. The previous digest issue is closed when a new one opens. | this pull request |
| 21 September 2026 | Plumbing | This plan written. `.gitattributes` added so Windows and OneDrive stop turning every file into a line-ending diff. | this pull request |

## How an agent picks this up

1. Read this file. Then read the latest issue labelled `digest` and any open
   pull request labelled `learn-drift`.
2. If a drift pull request is open, review it first. The guide's value is
   that every claim traces to Learn; a stale page is worse than a quiet week.
   Merge it if the edit is verified against the Learn page it cites, then log
   the change under focus 3. Since 21 December 2026 a scheduled task does this
   every Tuesday: `CLAUDE.md` holds the rules, `.claude/weekly-verify.md` the
   order of work, and `scripts/README.md` explains the gate and the switch.
3. Take the focus the digest names, or the next one in the rotation table
   after the last logged entry. Do that one thing to "done" as defined above.
4. Add a row to the log with the pull request number. Update "Where we are"
   with the visitor count and referrers from the digest.
5. Never put a token or key in this repository. It is public. Secrets live
   in repository settings and are read by the workflows as environment
   variables; see `scripts/README.md`.
6. Prose follows the [field guide principles](https://github.com/rodneymhungu/field-guide-principles):
   UK spelling, no em or en dashes, status from data, source at the point of
   use, opinion only in numbered field notes.
7. A Learn page dropping "(Preview)" from its title is not a GA signal. Move a
   status to `ga` only when the product's release notes or What's new page say
   GA. Learnt on 21 September 2026: the drift run flipped Defender for Endpoint
   local agent discovery to GA on the title change; the release notes and the
   portal still said preview, and the LinkedIn draft repeated the error.
8. Every change to prose goes through the `ai-writing-review` skill before
   the pull request opens: report the flags, apply the ones the author
   approves, log the ones kept. This includes every distribution draft in
   `distribution/` before it is posted, the digest-generated ones included. Rodney's standing instruction from
   21 September 2026 is to run it on every prose update without being asked.
   In an unattended run (Rodney, 21 December 2026) nobody is there to approve:
   apply the flags that are mechanical and keep the meaning, list the others
   in the pull request, and do not hold a factual correction back for style.
9. The Learn cache starts on 5 September 2026. Before saying a name or
   feature was never Microsoft's, check the Message Center archive at
   mc.merill.net and the page's earlier title. Learnt on 6 October 2026:
   "registry sync" was called the guide's own term for a day; Microsoft had
   announced the feature under that name in April, and five cited Learn
   pages still use it.
10. Status tiers (Rodney, 21 December 2026): an unattended run may move a
    status down when the Learn page carries the lower label. A move up, a
    move to GA, and a new or removed capability wait for Rodney in a pull
    request labelled `needs-rodney`.
