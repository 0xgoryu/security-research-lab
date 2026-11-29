# Pre-submission gates

A draft does not move until every gate passes, in this order:

1. **Scope** — target verified under the brief's in-scope heading, live
   deployment address confirmed.
2. **Reproduction** — local/fork PoC passes twice; a control run fails the
   honest way.
3. **Seven questions** — Is it in scope? Is it reachable with user input?
   Is the impact real and quantified? Is it a duplicate? Is the severity
   honest? Could a stranger reproduce it from the draft alone? Is proof
   sufficient without touching anyone else's assets?
4. **Dedupe** — two independent passes, verdict recorded.
5. **Severity** — CVSS scored from the actual impact, never inflated.
6. **Humanise** — draft reads like a person wrote it; no filler, no
   inflated language.
7. **Human review** — a person reads the final text before anything is
   submitted, and submission happens only on an explicit go.
