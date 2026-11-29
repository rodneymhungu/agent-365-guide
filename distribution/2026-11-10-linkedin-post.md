# LinkedIn feed post, 10 November 2026

**Status: posted, about 10 November 2026.** Rodney confirmed on 28 November
that it went out and sent LinkedIn's analytics on 29 November (see
Performance, below); the post's own link is not recorded. The same shape as the 26 October feed post,
which outperformed the 6 October article on every measure (see
`2026-10-25-linkedin-post.md`). It carries the four strongest changes from
the article drafted in `2026-11-09-linkedin.md`; post one or the other, not
both. The post went out, so the article did not.

## Pick this up in three steps

1. Merge the 10 November pull request first and wait for the site to deploy.
   The post says "the status board below" and its link lands on chapter 10,
   which is only a board once that merge is live.
2. LinkedIn, Start a post. Paste the body below as it is. Add the image
   `distribution/2026-11-09-linkedin-cover-board.png`: the status board
   rendered from the page at 1920 by 1080, light theme. The image is not
   optional; the 26 October post's diagram is the likeliest reason it
   travelled.
3. When it is live, tell Claude "posted, <url>", which fills the Posted line
   below and the focus 4 row in `PLAN.md`.

Posted: about 10 November 2026, as a feed post with the status board image.
Link not recorded; LinkedIn showed "2w" on 29 November. Two differences from
the body below, both seen in Rodney's screenshot of the live post: the opening
line reads "Four things changed" where the draft says "moved", and the
paragraphs run on without an empty line between them, except before the last
line. The post's link to the guide was shortened by LinkedIn to
https://lnkd.in/erSHfpD5, the same short link as the 26 October post.
The 16 November digest counted 22 LinkedIn visitors in the week of 9 November,
14 visitors on 10 November alone, all 29 of the week on chapter 10.

Built 10 November 2026 from the `changes` entries dated 6 to 10 November.
Left for the article or the changelog: the provider-billed observability
switch and the Purview audit gap (both in the 26 October post), the agent-risk
licence (same), Execution Containers and the Dynamic announcements (not on
Learn), the Manage agents page, the Databricks Genie service principal, the
activity-metrics scope and SDK 2.0.

Characters: 1276.

---

## Body

Updated: the Agent 365 field guide for security and compliance engineers. Four things moved on Microsoft Learn in the last fortnight.

Defender for Endpoint local agent discovery is generally available on Windows and macOS. Its support matrix lists sixty-two tools on Windows and fifty-nine on macOS. The WSL and macOS VS Code extension entries stay in preview.

An inventory entry is not proof of use. Most tools are listed once their process runs, and VS Code extensions are found from installed-extension data even if they never run.

Intune's policy template for Defender runtime protection is generally available. The feature it deploys is still in preview.

Connected platforms reach each source platform from a fixed set of outbound IP addresses. If the platform restricts network access and you have not allowed them, the connection fails with an authentication error, even when the credentials are correct.

Also new to the guide: the status board below. Every control with its status today, filtered by status or product, each linked to the section that explains it.

Every claim links to Learn. Status badges follow Microsoft's release notes, checked every Monday.

See what changed and what you can deploy today: https://rodneymhungu.github.io/agent-365-guide/#s10

---

## Writing review, 10 November 2026

Checklist T1 to T19. Verdict: reads as human. The opening and the two closing
lines are the format and exempt. No dashes, no US spellings. None applied;
the default is keep.

1. Note only. "An inventory entry is not proof of use." A negation as an
   opener (T4 cousin, Low). It is the finding, and the next sentence gives
   the reason, so it reads as a claim, not a flourish.
2. Note only. "is still in preview" and "stay in preview" in adjacent
   paragraphs (T19, T13, Low). In a release note the status is the point.
3. Checked, no flag. Paragraphs run 16 to 39 words with one 8-word sentence;
   enough variation (T2).

## Performance, read 29 November 2026

LinkedIn post analytics about nineteen days after posting, from Rodney's
screenshot, beside the 26 October feed post read at about two weeks. The
screenshot starts below the top of the analytics page, so impressions and the
out-of-network share are not in it; Rodney gave members reached, 369, the same
day.
The guide's own count is from the 16 November and 2 November digests.

| Measure | Feed post, 10 November | Feed post, 26 October |
|---|---|---|
| Impressions | not captured | 3,605 |
| Out-of-network share | not captured | 74% |
| Members reached | 369 | 2,181 |
| Reactions | 12 | 43 |
| Comments | 1 | 7 |
| Reposts | 0 | 5 |
| Saves | 4 | 30 |
| Sends on LinkedIn | 0 | 4 |
| Followers gained | 3 | 19 |
| Profile viewers from the post | 1 | 12 |
| Clicks through to the guide, per LinkedIn | 14, plus 1 on the profile's custom button | 40, plus 3 |
| Guide visitors with a LinkedIn referrer that week (GoatCounter) | 22 | 49 |
| Guide visitors that week, all sources | 29 | 66 |

Reading: about a third of the 26 October post on reactions and clicks, less
on the measures that spread a post: no reposts against 5, 4 saves against 30,
3 followers against 19. Reach is the gap, not interest. The post reached 369
members against 2,181, about a sixth. Of those it reached, 3.8 per cent
clicked through (14 of 369) against 1.8 per cent in October (40 of 2,181), and
3.3 per cent reacted against 2.0. Fewer people were shown it, and those who
were responded at about twice the rate. With no reposts, it most likely stayed
inside Rodney's own network, where the readers are the ones who already know
the guide; the out-of-network share would confirm that. It still beat every
week without a post (3 to 9 LinkedIn visitors) and the 6 October article (13
visitors on 661 reached).

What differed, none of it separable on two posts:

1. The image. October's was a new diagram, the chapter 4 map; this one was a
   screenshot of a table. 30 saves against 4 fits a diagram being worth
   keeping and a screenshot not.
2. The lead. October opened on a licence a Conditional Access policy needs,
   which touches every tenant. This one opened on a general availability
   notice for one Defender feature.
3. The layout. This post went out with its paragraphs run together. Whether
   the October post kept its empty lines is not recorded.
4. Chance, and the day and hour, neither recorded for either post.

Two posts are two data points. October may be the high one as easily as this
is the low one; the third post is what starts to show which. Still missing
for this post: impressions, the out-of-network share and the post's link.
