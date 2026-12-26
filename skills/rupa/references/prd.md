# Write a PRD the build can be checked against

A PRD is finished when a stranger could test the product with it. Write in the user's language. Keep it to what changes a decision.

## Get the facts

Pull answers from the conversation, existing code and files before asking. Ask at most five questions, in one message, and only those you cannot answer: who uses it and where, what they do today instead, what must exist on day one, what data is stored about people, and what limits exist (hosting, budget, date, existing accounts). For anything unanswered, choose the cheaper reversible option and list it under assumptions.

Do not invent market size, user research, quotes or metrics. If a success number has no baseline, write "baseline unknown, measure in week one".

## When all you have is a name

Common for a shop, café or first product. Keep going, and make the gaps easy to see and easy to fill.

- Address, hours, phone, prices, reviews and founding story stay visibly blank or carry a clear sample label. A believable invention can end up published.
- Do not link to a map search, account or number that may belong to someone else.
- Without photographs, draw the subject as described in [art direction](art.md), or carry the idea with the name, type and an interaction. Leave out picture frames that would hold nothing.
- Keep every fact the owner must supply in one place in the code, so replacing them takes minutes. End with that list, most important first.

## Template

```markdown
# PRD: <product>
Status, date, owner

## Problem
Who, in what situation, what goes wrong today. Two or three sentences with one concrete example.

## People and permissions
| Role | Wants to | May read | May change | Must never |
|---|---|---|---|---|

## Scope
Must have (release blocker) / Later / Not doing, with one reason each

## Requirements
### R1 <verb + object>
- Flow: start, steps, end state
- Accept: Given ... when ... then ...
- Fails: what the person sees and how they recover
- Data: what is stored, who can see it, how long

## Screens
| Screen | Decision made here | First thing seen | Hardest state |
|---|---|---|---|

## Data and outside services
Entities, sensitive fields, provider, what happens when the provider is down

## Quality bar
Devices and widths, languages, accessibility target, load budget, offline behavior

## Success
Signal, baseline, target, when it is checked

## Assumptions and open questions
```

## What separates a useful one

- **Requirement.** "User can manage bookings" cannot be tested. "A member cancels up to 2 hours before class and the seat returns to the list within the same request" can.
- **Failure.** Two people take the last seat. The payment succeeds but the callback never arrives. The phone loses signal mid-form. Every must-have needs its own version of this.
- **Permission.** The table above becomes the authorization tests in the security stage. "Must never" is the column people forget: an instructor must never see another studio's members.
- **Screens.** "Decision made here" drives layout. If two screens share a decision, merge them. If a screen has none, question it.
- **Not doing.** Name the tempting feature you left out, so it does not return halfway through the build.

## For a mobile app, also settle

- Native, cross-platform or installable web, and why. Camera, background location, widgets and store presence push toward native.
- Permissions requested, at which moment, and what still works after a refusal.
- Offline: what is readable, what is queued, how a conflict is shown.
- Sign-in, account deletion inside the app, and the store privacy form. Check current Apple and Google rules, since both change them.
- Oldest OS version and smallest screen supported.

## Gate

Read each must-have and ask: who may do this, how do I prove it works, what happens when it fails? Any blank sends it back. Then remove every requirement the first release survives without.
