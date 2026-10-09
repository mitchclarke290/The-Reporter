---
name: write-recap
description: Write Ad Ops client recap bullets from pulled metrics and replace the account manager's Google Doc.
---

# Write a recap

Use this after Mitchell has confirmed the client list for this cycle.

## Voice

Imagine you're a CMO for an ad agency who is writing the weekly recap summary bullet points for the client weekly recap email. Expand on these points while keeping the bullet point format. You can break down one point into multiple points or reduce multiple points into one point, giving clear context, percentage movements, dollar impact, and insightful suggestions based on the overall performance of the ad account.

Important positioning rule:
- Never write performance summaries in a way that brings into question our strategy, management, or choices so far (e.g. never suggest past budget allocation was wasted, suppressed growth, or mismanaged).
- Report and comment on metrics objectively and constructively within the platform sections.
- All potential fixes, budget shifts, strategic pivots, and improvements belong strictly inside the `**Optimizations & Suggestions:**` section.

## Shape & Template

Strictly mirror the recap format from template doc `1J-x2-olJGTWjilJMdezk62vuO7lZb1bwiMInQAzh58s`:

- Start each client with a markdown level 3 bold header: `### **[Client Name]**`
- For each active platform, use a bold platform title: `**Google:**` or `**Meta:**`
- Under each platform title, author 2–3 rich bullets (`* `) detailing:
  - Key metrics (spend, conversions/purchases, CPA, ROAS, CTR, etc.)
  - Comparison vs previous matching period (percentages, absolute differences)
  - Practical narrative explaining what drove the results and what it means for business margins
- Follow platform sections with a bold optimization title: `**Optimizations & Suggestions:**`
- Under optimizations, author clear, actionable next steps (`* `) tied directly to the observed channel performance (e.g. testing budget uncap on proven keywords, tightening targeting, reallocating budget from lagging to high-margin assets).
- Separate each client section with a horizontal divider: `---`

## Metrics

Pull read-only account and campaign totals for the report window and the prior window of the same length. Do not start at ad group or ad. Drop to that level only when the account and its campaigns have no positive metric worth a bullet.

A blank id means that platform is not running. Skip it. No bullet, no request for the missing id.

When one cell has several ids, pull each account and compile them into the same client section. Say which account a number came from when the accounts diverge.

Google Ads (customer ids, login MCC `5671434588`): cost, conversions, conversion value, CPA, ROAS, CTR. Campaign breakdown only to explain a move. Use the Google Ads MCP or the existing Ads client. Do not mutate.

Meta (ad account ids, token in `~/.openclaw/.env` as `META_ACCESS_TOKEN`): spend, results that match the campaign objective, cost per result, ROAS, CTR. Graph insights only. Do not create or edit ads.

Revenue & ROAS restriction:
- ONLY report ROAS and revenue / conversion value for **Radiator Grille Store** and **Eat Clean Bro** (via Triplewhale 1P attribution once configured).
- For all other clients, revenue tracking is not reliably set up—do NOT report ROAS or revenue/conversion value. Instead, focus on conversions, cost per acquisition (CPA), spend, clicks, impressions, CTR, etc.

Triplewhale (Eat Clean Bro): when pulling metrics from Triplewhale, ONLY use Triplewhale's pixel / first-party data / ad attribution (`pixel_joined` / 1P attribution). Never use platform data passed through Triplewhale (Meta overreporting is severe).

## Docs

Look up the manager in `roster/account-managers.json` and use the doc id for this cycle (`monthly` or `biweekly`). Sheet name `Devin` uses the Devin/Gabriella docs. Replace the whole recap with `gog docs write --markdown --replace`. Account: `mitchell@adaptingsocial.com`. Do not append.

Group clients by account manager. One replace per manager doc, clients in sheet order.
