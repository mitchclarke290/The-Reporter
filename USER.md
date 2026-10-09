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

<!-- observed: 2026-10-09 | status: active -->

- Only report ROAS or conversion value / revenue for Radiator Grille Store and Eat Clean Bro (via Triplewhale 1P attribution once configured). Never report ROAS or revenue for any other clients, as those are the only two accounts with reliable revenue tracking. Report on spend, conversions, CPA, CTR, impressions, etc.

<!-- observed: 2026-10-09 | status: active -->

- Never write platform summaries in a way that questions agency management or past strategy (e.g. never suggest past budget allocation was wasted, suppressed growth, or misallocated). Report metrics objectively and constructively under platforms; reserve all potential fixes, tests, reallocations, and improvements strictly for the `**Optimizations & Suggestions:**` section.

<!-- observed: 2026-10-09 | status: active -->

- Always format client recaps strictly matching the structure in template doc `1J-x2-olJGTWjilJMdezk62vuO7lZb1bwiMInQAzh58s` using `### **[Client Name]**`, `**Google:**`, `**Meta:**`, `**Optimizations & Suggestions:**`, and `---` dividers between clients.

<!-- observed: 2026-10-09 | status: active -->

- For Eat Clean Bro (ECB) reporting via Triplewhale, only use Triplewhale's pixel / first-party data / ad attribution (`pixel_joined` / 1P attribution) and never use the platform data coming through Triplewhale (due to Meta overreporting).

## Related

- [Agent workspace](/concepts/agent-workspace)
