# LinkedIn feed post, 28 November 2026

**Status: draft, not posted.** The feed post shape that has been the default
since 10 November (see `README.md`). It leads with the one change that has a
deadline, and its image is the dated strip added to 7.3 on 28 November.

## Pick this up in three steps

1. LinkedIn, Start a post. Paste the body below as it is. Add the image
   `distribution/2026-11-28-linkedin-cover.png`: the 7.3 strip under a title,
   rendered at 1920 by 1080 from the page's own markup and styles, light
   theme. The image is not optional; it is part of the format.
2. Alt text for the image: "Timeline for Copilot Studio real-time protection
   in Microsoft Defender. Until now, old onboarding. 22 November 2026,
   automatic onboarding starts. Before 23 December, switch the old onboarding
   off, then re-create and enable blocking rules. 23 December 2026, old
   onboarding retires and blocking settings do not migrate. After that, an
   agent covered by an enabled blocking rule has matching tool calls blocked;
   an agent without one runs in audit mode."
3. When it is live, tell Claude "posted, <url>", which fills the Posted line
   below and the focus 4 row in `PLAN.md`.

Posted:

Built 28 November 2026 from the `changes` entries dated 18 and 28 November.

It assumes the 10 November post went out, which is not confirmed: that file is
still marked draft, but the 16 November digest shows 22 LinkedIn visitors in
the week of 9 November, all on chapter 10. So this post repeats nothing from
it. If the 10 November post never went out, its four changes (discovery GA,
inventory is not proof of use, the Intune template, the outbound IP addresses)
are still unposted: post that one first, or mark it superseded.

Left for the next post or the changelog: multi-tenant agent management in
public preview and its licence terms, the two runtime protection known issues
(an alert that says blocked in Audit mode, Claude Code in Block mode), the
sixty-six Windows tools in the support matrix, the Global Secure Access
discovery rewrite, the on-behalf-of scoping in 6.8, the Beta Channel step
leaving runtime protection's prerequisites, and the Ignite announcements with
no Learn page (Entra Agent ID for local and connected agents, Dynamic Agent
Risk, Purview for local agents, the Action centre). Not for a post at all: the
tools page rename and the runtime protection GA wording, which are about the
documentation, not the product.

The link follows the format and lands on the status board. The strip itself
is at `#fig-rtp-deadline` and the section at `#s7-3`, if you would sooner send
readers straight to the deadline.

Characters: 1225 of 1,300.

---

## Body

Updated: the Agent 365 field guide for security and compliance engineers. Three things moved on Microsoft Learn since the last update.

Defender real-time protection for Copilot Studio agents: the old onboarding retires on 23 December 2026 and blocking settings do not migrate. Re-create and enable your blocking rules before then, or those agents run in audit mode: alerts, nothing blocked. Preview.

Defender for Endpoint runtime protection has a device setting for prompt evidence. Switched on, it sends prompts and tool calls to the cloud unredacted, and they can appear in alerts. It is off by default today; a coming platform release turns it on. Preview.

Microsoft's service description splits Agent 365 into core and premium capabilities. Rules-based lifecycle automation needs Agent 365 or E7. Tenant-wide tool controls and usage insights for Microsoft agents do not.

Also new to the guide: the timeline below. The dates for the Copilot Studio change, and what happens to an agent with and without a blocking rule.

Every claim links to Learn. Status badges follow Microsoft's release notes, checked every Monday.

See what changed and what you can deploy today: https://rodneymhungu.github.io/agent-365-guide/#s10

---

## Writing review, 28 November 2026

Checklist T1 to T19. Verdict: reads as human. The opening and the two closing
lines are the format and exempt. No dashes, no US spellings. None applied; the
default is keep.

1. Note only. "Preview." closes two paragraphs running (T13, Low). The format
   asks for status as its own short sentence, and both capabilities are in
   preview.
2. Note only. The first paragraph and the "Also new" paragraph both name the
   Copilot Studio change (T13, Low). The second one has to name the image, and
   the image is the first paragraph's subject.
3. Low. "It is off by default today; a coming platform release turns it on."
   "today" is changelog voice (T19). In a release note the timing is the
   point. Suggested only if you want it tighter: "It is off by default; a
   coming platform release turns it on."
4. Checked, no flag. Paragraphs run 30 to 44 words, with fragments of one and
   three words; enough variation (T2).
