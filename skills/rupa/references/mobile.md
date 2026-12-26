# Design for a hand, a keyboard or a pointer

Start with the setting. A tablet in a kitchen, a phone on a moving train and a desk editor deserve different interaction budgets. Look at [mobile studies](studies-mobile.md) for how strong apps spend theirs. For a website read only "Compose for the phone" and "Gesture, feedback and keyboard". The rest is about apps.

## Decide what kind of phone product this is

| Kind | Fits when | Watch for |
|---|---|---|
| Responsive web | People arrive from search or a link, use it now and then | Browser bars, no reliable background work |
| Installable web app | Repeat use, one codebase, light device access | Limited push and storage on some systems. Verify current support |
| Cross-platform app (Flutter, React Native) | Both stores, shared logic, custom look | Each platform still needs its own back, sheet, text and permission behavior |
| Native (SwiftUI, Compose) | Widgets, live updates, camera, health, heavy motion | Two codebases, two release cycles |

Record the choice and the reason in the PRD. A website placed in a wrapper is still a website.

## Compose for the phone, do not shrink the desktop

- Name one subject per screen and give it about half the height. The rest supports it.
- Reading above, acting below. Put the main action, sheets and scrubbers where a thumb rests. Keep destructive actions away from it.
- Reorder for the setting. Field service on a wide screen pairs the job queue with route details. On a phone it shows the next stop, contact and check-in first.
- Keep comparable values aligned in desktop rows. On phones lead with identity and status, then open a detail route that restores query and scroll on Back. Keep a scrollable table where comparing columns is the point.
- Bottom tabs are for places people return to daily, usually three to five. Everything else lives inside them.
- Type: body near 16–17, one very large figure or title, one small label size. Check the layout at the largest accessibility text size, where rows must wrap or stack.

## Speak the platform's language

| | iOS | Android |
|---|---|---|
| Back | Edge swipe and top-left title of the previous screen | System back gesture everywhere, with predictive preview |
| Comfortable target | 44×44 pt | 48×48 dp |
| Short choices | Action sheet, menu from the control | Bottom sheet, menu |
| Text scaling | Dynamic Type | sp units, non-linear scaling at large sizes |
| Edges | Safe areas, home indicator, Dynamic Island | Edge-to-edge insets, cutouts, gesture bar |

The brand lives in color, type, illustration, sound, haptics and the main object. Navigation, text fields, selection and permission dialogs stay native, because people already know them. Check the current [Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/) and [Material guidance](https://m3.material.io/) for the versions you target.

## Gesture, feedback and keyboard

- Let gestures track the finger, then settle with the finger's speed. Give every swipe, drag and long press a visible control that does the same.
- Haptics confirm a moment that matters: a dial tick, a completed check-in. Vibrating on every tap is noise. Never use sound or haptics as the only signal.
- Keep the active field and the submit action above the keyboard. Choose the right keyboard type, autofill hint and return key. Preserve what was typed through interruptions.
- Pressed state appears immediately. If the answer takes longer than about a second, say what is happening. Prefer undo to a confirmation dialog where the action can be reversed.

## States a phone always meets

No signal, slow signal, signal returning mid-send, app killed while typing, call or lock during a flow, permission refused, permission revoked in settings, low storage, old app version, long local names, text at 200%, one hand, bright sun, dark room, a cheap device with 60 Hz and little memory.

- Show saved content first with the time it was saved, then refresh. Queue safe actions and label them as waiting. Prevent duplicate sends on retry.
- Ask for a permission at the moment it is useful, say why in one line and keep the app usable after a refusal.
- Do not store sensitive drafts without a policy. Storage, links and screens follow the mobile part of [security](security.md).

## Outside the app

A notification, widget, live activity or watch view may be the most used screen. Give each one fact and at most one action, and open the exact matching place in the app. Send only notifications the person asked for, with a way to choose which.

## Prove it

Test in this order and record which one you reached: resized browser, emulator, real mid-range Android phone, real iPhone. A narrow browser shows responsive layout only. It says nothing about gestures, keyboard, haptics, frame rate or store review. Before release run VoiceOver and TalkBack through the main task, measure cold start and scrolling on the slowest supported phone, and test account deletion.
