# Interaction as a change of state

For each key action define the trigger, visible change, owner of truth, recovery and focus destination. Pick one interaction that directly advances the task. Remove decoration that delays reading or obscures input.

| Action | Immediate feedback | Interrupted or failed | Accessible path |
|---|---|---|---|
| Filter a catalog | Change rows and count together | Preserve filter and offer reset on empty | Pressed state, keyboard buttons and a quiet live count |
| Select delivery | Reveal pickup location or address as needed | Retain valid fields on error and prevent repeat submit | Associate errors with fields and announce outcome |
| Reorder photos | Show destination and a stable thumbnail | Restore previous order and offer retry | Move earlier/later buttons and announce final position |
| Live label edit | Update just the affected text or crop | Preserve local changes when save fails and show unsaved status | Keep typing focus, provide explicit preview on small screens |
| Open product detail | Preserve list position and filter | Keep a path back on missing item | Give dialog a name, restore focus and support Escape |
| Choose a date | Show selected date with availability | Recheck before confirmation if inventory changes | Offer a list alongside a dense calendar |

## Motion decisions

Use a transition only if it identifies cause, location, continuity or a deliberate narrative beat. Match the pace to the task. Frequent presses need immediate feedback. Optional reveals may be slower and interruptible. Use opacity or transform where sensible. Reserve layout space. Never depend on a transition-end event for data correctness. Repeated clicks, route changes and reduced motion must reach the same final state.

For an expressive gallery let the selected image lead into detail while preserving a static link. For a task list keep row positions stable when an update arrives mid-edit. For a financial confirmation wait for the authoritative response and keep the action idempotent. Do not simulate latency to show a loader.

## Failure rehearsal

Try a rapid second tap, late prior response, navigation during loading, empty input, denied permission and loss of network where relevant. Cancel or ignore stale results. Distinguish no matching items from unavailable data. Confirm focus still exists if a saved-only filter removes the focused row. Ensure touch, keyboard and reduced-motion users have the same outcome.
