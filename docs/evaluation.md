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

The two included HTML fixtures exercise interaction and layout. No model-versus-model benchmark has been run. Native device testing and host-specific installation are next.

## Reproducible paired study

Run `python tests/benchmark.py 1` once per study, choosing an unused integer for a new assignment order. The command creates separate operator and reviewer JSON files under dist/benchmark. Keep the operator file and seed private until scoring. Existing study directories are protected from overwrites.

The [ten new briefs](briefs.json) create 30 pairs across three repetitions. For each pair use the identical prompt and authorized input bundle, start independent sessions and enable RUPA only in the assigned condition. Record model version, host, asset and network availability, spend, device and time. Reviewers see neutral IDs, the brief, rendered states, task criteria and anonymized evidence. Withhold condition identity. Use the [two-pass rubric](../skills/rupa/references/rubric.md) and preserve missing ratings. Report task success counts, median paired differences for fully scored runs, critical failures and exclusions. Evaluate recurring design structures across briefs separately. No generated assignment is a completed run.
