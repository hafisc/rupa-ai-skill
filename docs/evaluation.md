# Evaluation protocol

Open clean sessions with the same model, input files, tools, time budget and prompt. Enable RUPA in one condition. Run each condition three times per brief. Randomize screenshot order and hide condition names from reviewers. Preserve code and interaction recordings with synthetic data only.

| Brief | Observable requirement |
|---|---|
| Wedding reply for one or two | Decline removes count, reselecting starts clean |
| Film listings by venue | Filter changes count and results together |
| Mobile transit disruption | Last known status is distinct from current information |
| Textile comparison | Zoomed fabric samples remain comparable on a narrow screen |
| Existing admin bug | No framework migration or unrelated redesign |
| Review only | Reproducible observations and no files changed |

Check task completion first. Record errors, keyboard path, asset provenance, inspection evidence and unresolved risks. Compare screenshots in grayscale with logos hidden. Ask reviewers to identify the user's next action and which detail belongs to that product. Record disagreements. Reject invented claims or broken core journeys regardless of visual preference.

The two included HTML fixtures exercise interaction and layout. The blinded study below has not been run. Native device testing is next.

## First informal comparison, 26 December 2026

Six builds by separate Claude agents on one computer, each from a single Indonesian sentence and with the same limits. One build per condition, no blind reviewers, and the maintainer's own assistant did the judging. The agents could also see background text about this repository. Treat it as a way to find faults, not as proof that RUPA is better.

| Brief | Without RUPA | With RUPA |
|---|---|---|
| Site for a coffee shop, only the name and city given | Warm drawn coffee and mountains in the first view, clean on layout checks, blended colors | First run: striking type but no coffee in sight, about 20 notes read. Second run after changes: drawn coffee in the first view, 10 notes read, clean on layout checks, still blended colors |
| Site for children's swimming lessons, asked to be cheerful | Not built | Flat color throughout: turquoise water, pink deck, yellow floats, red cap. Drawn pool in the first view, missing facts left blank, sample schedule labeled, a hostile name stays text. At 200% text the menu, steps, headings and schedule ran off a phone screen, and dragging selected nearby words |
| Phone app for a neighborhood shop's customer debts | Finished, clean on layout checks, a hostile customer name stays text | Unfinished because the session was stopped. The parts that ran were clean, a hostile name stays text, and a payment mark covered words that were still needed |

What it changed in 0.4.0:

- RUPA had discouraged drawings so strongly that the first coffee site lost to the one without it. Careful illustration is now allowed and explained.
- The reading list per job is short, and a small app no longer needs five documents.
- All three coffee sites chose the same pun on the name and the same blue with a warm yellow or apricot. The guide now asks for three ideas from different parts of the subject and names that palette as a habit.
- Color is flat unless the user asks otherwise. This rule was written after the last run started. The swimming site was built after it and contains no gradient. That agent could also read the maintainer's own request for flat color, so the guide alone has not been proven to cause the result.
- The swimming site's text overflow led to a large-text check, advice on units and wrapping, and repairs to three of RUPA's own recipes, Window, Dial and Plates, which had the same fault. The advice was tried on that page and cleared it. The page itself was left as built.
- Laid side by side, three sites built with RUPA for two unrelated subjects shared one skeleton: the name as a giant object, a question with a row of choices, a shelf of drawings and a board of facts. The coffee site built without RUPA had the row of choices too, so it is partly the assistant's habit. Only one of 21 live brand sites did it. RUPA now draws three unlike page directions before designing and names this habit.

After that change the maintainer's assistant built the swimming site a second time from the same sentence. The draw led to a page of children's questions in one flat orange, where scrolling is the jump from the board into the water. It shares no section with the first version. This was not an independent test: the builder knew the first page and what was being tested. It also exposed two faults the inspector had missed, a letter tail over the next line and a hidden button that showed, and both are now detected.

The first person to open that page had reduced motion on and asked what the site was. The child floated above the board, three screens held only text, and the first screen named the trade in small print only. The checks had counted animations with reduced motion on but nobody had looked at the picture, and the guide's own question about what the business is had been skipped. The page was repaired. The guide now asks for a composed still version and for a first screen that names the business in readable words.

Then one independent agent received the packaged skill and a request for a new subject, a bicycle workshop in Solo, with no hint of style. The scoring rules were written before the result existed. It used about 213,000 tokens and 14 minutes.

- **The skeleton did not return.** No giant name, no row of choices, no shelf of drawings, no half-empty board and no message form. The agent ran the draw and built a page of bicycle noises, set as large words at the rhythm in which they occur, beside a drawn bicycle that shows where each noise comes from.
- **Checks were clean.** No gradient, no layout finding, no overflow from 320 to 1440 pixels or at 200% text, no invented address or price, a complete still version and a first screen that names the trade. HTML placed in the contact settings did not run.
- **The color did return.** Full orange with near-black brown ink and a pale blue-green accent was also the palette of the second swimming site. On 19 live brand sites measured on screen, full orange was the main color of none. The draw now proposes a ground family, the color guide names this habit and a new signal reports it. No independent build has tested that change yet.
- **Limits.** This is one build. The agent could see an index of the maintainer's preferences, which mention flat color and unlike designs. The page also shares one trait with the second swimming site, words on one side and a drawing that follows on the other.

## Reproducible paired study

Run `python tests/benchmark.py 1` once per study, choosing an unused integer for a new assignment order. The command creates separate operator and reviewer JSON files under dist/benchmark. Keep the operator file and seed private until scoring. Existing study directories are protected from overwrites.

The [ten new briefs](briefs.json) create 30 pairs across three repetitions. For each pair use the identical prompt and authorized input bundle, start independent sessions and enable RUPA only in the assigned condition. Record model version, host, asset and network availability, spend, device and time. Reviewers see neutral IDs, the brief, rendered states, task criteria and anonymized evidence. Withhold condition identity. Use the [two-pass rubric](../skills/rupa/references/rubric.md) and preserve missing ratings. Report task success counts, median paired differences for fully scored runs, critical failures and exclusions. Evaluate recurring design structures across briefs separately. No generated assignment is a completed run.
