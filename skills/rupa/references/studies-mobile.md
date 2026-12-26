# Mobile app studies

Observed from the apps' own store screenshots in December 2026, plus Apple's notes on its [2026 Design Awards](https://developer.apple.com/design/awards/). Screenshots show composition and states chosen by the maker. They do not prove gesture feel, speed or accessibility. Install the app or watch a recording before claiming those.

| App | What the screen does | What transfers |
|---|---|---|
| [Transit](https://apps.apple.com/us/app/transit-subway-bus-times/id498151501) departures | Every line is a full-width band in its official color, route at left, minutes huge at right. No card, no gap | When the world already has a color code, use it as the layout |
| [Tide Guide](https://apps.apple.com/us/app/tide-guide-charts-tables/id1406371071) tides | One curve owns the lower half. The dot is now. The background follows the sky through the day | Let the main chart be the screen, not a widget on it |
| [Moonlitt](https://apps.apple.com/us/app/moonlitt-moon-phase-tracker/id6444718902) moon | The moon sits on its path above your position. The calendar is a grid of real phases | Replace the date cell's dot with the thing itself |
| [grug](https://apps.apple.com/us/app/grug/id6751649802) daily thought | Everything is drawn in one shaky line, including the status bar, on one flat color that differs between entries | One material, applied with total commitment |
| [(Not Boring) Camera](https://apps.apple.com/us/app/not-boring-camera/id6737783441) | Focus is a chunky toothed ring around the subject. The body is a toy you recolor | A control shaped like its real tool explains itself |
| [(Not Boring) Weather](https://apps.apple.com/us/app/not-boring-weather/id1531063436) | Weather is a small 3D set. Below it, a readout with dotted leaders and a scrubber | Stage on top, instrument below |
| [Structured](https://apps.apple.com/us/app/structured-daily-planner-todo/id1499198946) planner | The day is a vertical line. Each task is a capsule as tall as it is long | Duration drawn as length removes mental arithmetic |
| [Gentler Streak](https://apps.apple.com/us/app/gentler-streak-workout-tracker/id1576857102) fitness | A face says how today is before any number does. Effort sits inside a green safe band | Verdict first, evidence second. Rest counts |
| [The Outsiders](https://apps.apple.com/us/app/the-outsiders-fitness-tracker/id6751584800) training | From the same studio as Gentler Streak, yet black, magenta and wide heavy type. Weeks are rows of dots sized by load | Same maker, same data, opposite audience, different world |
| [Flighty](https://apps.apple.com/us/app/flighty-live-flight-tracker/id1358823008) flights | Map above, sheet below. The lock screen shows airport codes, gate and minutes left | Decide what matters with the phone locked, then design inward |
| [Things](https://apps.apple.com/us/app/things-3/id904237743) tasks | White, one blue, tiny colored glyphs, no boxes around rows. New items land where the button is dropped | Restraint needs perfect alignment to work |
| [Opal](https://apps.apple.com/us/app/opal-screen-time-control/id1497465230) focus | A block screen with one icon and one sentence. Leaving costs a small puzzle | Friction can be the feature. Say why it is there |
| [Copilot Money](https://apps.apple.com/us/app/copilot-track-budget-money/id1447330651) budget | Amount left first, then the few transactions that need a decision | Open on what needs action, not on totals |
| [Crouton](https://apps.apple.com/us/app/crouton-recipe-manager/id1461650987) cooking | One step per screen in large text. Tapping "45 seconds" inside the sentence starts a timer | Make words in the content the control |
| [Duolingo](https://apps.apple.com/us/app/duolingo-learn-languages/id570060128) learning | One question, thick-bottomed tiles that look pressable, progress and exit at the top | Depth only on what can be pressed |
| [Guitar Wiz](https://apps.apple.com/us/app/guitar-wiz-tuner-chords/id6740015002) practice | A dial you can read from a music stand, the whole tuner screen tinted by state. Apple cites spoken finger guidance | Design for the distance and the busy hands |
| [Bears Gratitude](https://apps.apple.com/us/app/bears-gratitude/id6443609622) journal | Each section is a single hue in several strengths, with hand-drawn bears | One hue per place helps people know where they are |
| [Katha Room](https://apps.apple.com/us/app/indian-audio-stories-for-kids/id6463834306) audio stories | Covers drawn in Indian folk styles, large play action, works from the lock screen | Commission from the culture you serve. Do not imitate it |
| [Gojek](https://apps.apple.com/id/app/gojek/id944875099) Indonesian services | Price and wait time decide between two rows, each with a loud named tag. The map keeps the route visible above | Local wit in the label, plain comparison in the row |

## Patterns worth stealing

1. **One subject per screen.** The curve, the moon, the ring, the face. Name yours before drawing any chrome.
2. **The data is the decoration.** None of these needs a gradient blob, because the content already has a shape.
3. **Type does two jobs.** One very large figure and one small label size carry most screens. Middle sizes are rare.
4. **The lower half is for hands.** Primary actions, sheets and scrubbers sit there. Reading sits above.
5. **State repaints the room.** In tune, delayed, rested, blocked: the whole screen says it, along with words.
6. **Outside the app counts.** Widget, lock screen, watch and notification are where many of these are used most. Specify them in the PRD if they matter.

## Common AI mobile output, and the repair

| Default | Repair |
|---|---|
| "Good morning, Name" with an avatar and a bell | Open on the thing that changed since last time |
| Gradient summary card, then a 2×2 grid of icon tiles, then a list | Pick the one that matters and give it half the screen |
| Five tabs because five fits | Tabs for places people return to daily. The rest goes inside |
| Every row is a rounded card with a shadow | Rows, a hairline or space. Keep cards for things that move |
| A website squeezed to 390px | Native navigation, sheets, back gesture, keyboard and text scaling, see [mobile](mobile.md) |
