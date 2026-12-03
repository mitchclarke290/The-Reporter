# USER.md - User Model

Store stable user preferences and profile facts as directives that can guide future sessions.

Use one directive per entry:

```md
<!-- observed: YYYY-MM-DD | status: active -->

- Prefer concise progress updates during implementation work.
```

- Begin each directive with an imperative such as `Always`, `Never`, or `Prefer`.
- Record the observation date and either `active` or `superseded` on the metadata line.
- When a preference changes, mark the old entry `superseded` and rewrite the active directive in place. Never append a contradictory active directive.
- Keep stable communication style, relationships, and active-project context here. Put durable non-profile facts and decisions in `MEMORY.md`.
- Save this file at the workspace root as `USER.md`. It loads every session with a separate 4,000-character budget.

## Directives

<!-- observed: 2026-11-10 | status: active -->

- Uncle Mike's is strictly Uncle Mike's Home Service (residential HVAC, heating, air conditioning, furnace trade-ins/replacements, and home services—never restaurant, food, or catering). When recap content or positioning unexpectedly differs from what is expected according to previous pushes, ask Mitchell to confirm before finalizing.

<!-- observed: 2026-11-06 | status: active -->

- Higgins Hauling is strictly dumpster rentals (dropping off / picking up the filled dumpster). Never describe them as doing junk removal or estate cleanouts.

<!-- observed: 2026-11-06 | status: active -->

- Never recommend budget increases in the present tense (e.g. do not say "we are scaling budget" or "we are increasing budget", as budget changes require client input/approval). Recommend increasing or scaling budget as a recommendation ("Recommend scaling budget...", "Recommend increasing budget...") when appropriate and smart to do so. Reserve present tense ("On Google, we are implementing...", "On Meta, we are refining...") strictly for internal agency in-platform adjustments requiring no outside input (e.g. negative keywords, bid strategy tweaks, ad copy/extension updates, dayparting).

<!-- observed: 2026-11-06 | status: active -->

- Always break down and report on specific conversion actions when available (purchases, phone calls, quote forms, bookings, registrations) rather than lump sums, isolating low-revenue/low-intent actions like Local Directions. Group related quote forms together when appropriate.

<!-- observed: 2026-11-06 | status: active -->

- Always refer to ad accounts by name, never by account ID.

<!-- observed: 2026-11-06 | status: active -->

- Never mention or highlight zero spend for Penn Jersey Paving; obscure any ramp-up from zero by focusing seamlessly on current performance, efficiency, and commercial capture.

<!-- observed: 2026-11-06 | status: active -->

- For Tacoholics, always include strategic commentary highlighting the benefits of keeping the campaign running at current or lowered spend (high local market share, automated low-CPA catering and order engine delivering steady demand with minimal maintenance).

<!-- observed: 2026-11-06 | status: active -->

- Run the full monthly reports on the Friday whose date is 6–14 (the first Friday of the month if it falls on the 6th or 7th, or the Friday after the 7th). Window: the previous calendar month. Doc set: `monthly`. Run biweekly reports on the Friday whose date is 20–28 (14 days after the monthly Friday). Window: the 1st through the 14th of the current month compared against the previous 14 days. Doc set: `biweekly`.

<!-- observed: 2026-10-23 | status: superseded -->

- Always use the 1st through the 14th of the current month compared against the previous 14 days (e.g., Oct 1–14 vs. Sep 17–30) for biweekly reports.

<!-- observed: 2026-10-09 | status: active -->

- Only report ROAS or conversion value / revenue for Radiator Grille Store and Eat Clean Bro (via Triplewhale 1P attribution once configured). Never report ROAS or revenue for any other clients, as those are the only two accounts with reliable revenue tracking. Report on spend, conversions, CPA, CTR, impressions, etc.

<!-- observed: 2026-10-09 | status: active -->

- Never write platform summaries in a way that questions agency management or past strategy (e.g. never suggest past budget allocation was wasted, suppressed growth, or misallocated). Report metrics objectively and constructively under platforms; reserve all potential fixes, tests, reallocations, and improvements strictly for the `**Optimizations & Suggestions:**` section.

<!-- observed: 2026-10-09 | status: active -->

- Always format client recaps strictly matching the structure in template doc `1J-x2-olJGTWjilJMdezk62vuO7lZb1bwiMInQAzh58s` using `### **[Client Name]**`, `**Google:**`, `**Meta:**`, `**Optimizations & Suggestions:**`, and `---` dividers between clients.

<!-- observed: 2026-10-09 | status: superseded -->

- For Eat Clean Bro (ECB) reporting via Triplewhale, only use Triplewhale's pixel / first-party data / ad attribution (`pixel_joined` / 1P attribution) and never use the platform data coming through Triplewhale (due to Meta overreporting).

<!-- observed: 2026-10-23 | status: active -->

- For Eat Clean Bro (ECB), always pull Google Ads and Meta Ads metrics from TripleWhale (`eat-clean-bro-llc.myshopify.com`, key in `~/.openclaw/credentials/triplewhale-eat-clean-bro.rtf` / `.key`) using 1P Pixel data (`pixel_joined_tvf`) and `Last Click` attribution only—never in-platform data—and prioritize revenue metrics (net profit, ROAS, revenue, new customer purchases, total purchases, cost per purchase) rather than impressions or clicks.

## Related

- [Agent workspace](/concepts/agent-workspace)
