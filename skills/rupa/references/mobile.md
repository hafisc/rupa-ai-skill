# Design for a hand, a keyboard or a pointer

Start with the setting. A tablet in a kitchen, a phone on a moving train and a desk editor deserve different interaction budgets.

- Web invitation: wide view may pair a portrait and schedule. On a phone show names, time and directions early. Offer an RSVP jump and preserve a draft through errors. Avoid a pinned bar over the last field.
- Admin workspace: keep comparable values aligned in desktop rows. On phones prioritize identity and status, then open a detail route that restores query and scroll on Back. Retain a scrollable table where cross-column comparison is essential.
- Native editor: group controls by tool and keep the canvas stable while panels change. Respect platform navigation, system back, safe areas, text scaling, screen readers and gesture conflicts. Explain permissions at point of use and provide denial recovery.
- Touch: target comfortable hit areas (aim around 44 CSS px or platform guidance). Pair drag, swipe and hover with labelled controls. Keep destructive actions separate. Confirm irreversible actions or offer undo.
- Handle keyboard intrusion, orientation, lost connectivity, slow responses and interrupted sessions. Do not cache sensitive drafts without an appropriate storage policy. Prevent duplicate sends on retry.
- Track focus across dialogs and navigation. Preserve essential feedback with reduced motion. Keep a visible alternative to sound or haptics.

Use actual platform components when implementing native apps. A narrow browser preview demonstrates responsive layout only. Record emulator, device and OS separately when tested.
