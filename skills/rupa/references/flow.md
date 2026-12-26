# From idea to release

Use this for a new product, a large feature or any request that starts with "bikin aplikasi" or "build me a site" without a spec. A small fix skips it. Each stage leaves something the next one reads, and each has a gate. The gate exists because a mistake caught one stage later costs a rewrite: a missing role in the PRD becomes a missing permission check in production.

| Stage | Produce | Read | Gate before moving on |
|---|---|---|---|
| 1 Define | docs/PRD.md | [prd](prd.md) | Every must-have has an acceptance check, an owner role and a failure case |
| 2 Design | docs/DESIGN.md, one built representative screen | [expression](expression.md), [web](studies.md) or [mobile](studies-mobile.md) studies, [patterns](patterns.md) | The idea fits this product only, and the hardest state is drawn, not just the happy one |
| 3 Plan | docs/ARCHITECTURE.md, ordered slices | [stacks](stacks.md), [engineering](engineering.md) | Each slice is usable on its own and names its data, permission and test |
| 4 Build | Working slices, one at a time | [recipes](recipes.md), [system](system.md), [mobile](mobile.md) | The slice runs end to end, including its error and empty state |
| 5 Secure | docs/SECURITY.md | [security](security.md) | Threat table filled, scanner findings resolved or explained, denied access tested |
| 6 Verify | Test results and screenshots | [quality](quality.md), [rubric](rubric.md) | PRD checks pass on real widths or devices, no open blocker |
| 7 Release | Release notes, rollback step | [memory](memory.md) | Someone other than the author can deploy and undo it |

Security is a stage and also a habit. Decide roles in stage 1, trust boundaries in stage 3 and write the check in the same change as the feature in stage 4. Stage 5 then confirms instead of discovering.

## Scale it to the work

- **One page or a landing site.** Write the PRD and the design decision as about ten lines each inside the conversation. Skip architecture and separate files in docs. Stage 5 covers forms, third-party scripts, headers and dependencies.
- **App that lives on one device, without accounts or a server.** One short note covers the PRD, the design decision and the no-server part of [security](security.md). Skip architecture. Spend the time on the hardest state, backup and real use on a phone.
- **App with accounts or shared data.** Run all seven stages. Keep each document under two pages.
- **Existing product.** Read what exists first and write only the missing decision. Never regenerate a PRD over one the team already uses.

## How to run it

1. Say which stage you are in and what already exists. Continue from there. If the user hands over a finished PRD, check it against the gate and start at design.
2. Decide reversible details yourself and note them as assumptions. Ask only when an answer changes scope, cost, legal exposure or stored data. Put those questions together, once.
3. At a gate, show evidence: the file, the screenshot, the command and its output. A gate without evidence is not passed. If the user wants to skip one, skip it and record the risk in one line.
4. When something found late contradicts an earlier document, fix that document in the same change. A stale PRD misleads the next session.

## Slices, not layers

Order the work by what a person can finish. For a class booking app the first slice is "see Saturday's open seats and book one", with its table, permission, screen and test. Building every table, then every endpoint, then every screen hides integration problems until the end.

Put the riskiest assumption in the first slice. Payment provider, offline sync, a 3D scene on a mid-range phone: prove it before polishing anything around it.
