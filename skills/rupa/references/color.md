# Color that belongs to the job

Color is flat by default. A gradient appears only when the user asks for one or an existing brand already owns one.

## 1 Start from what was asked

- **A named color, hex or brand.** Use it exactly and give it the largest or most visible job. If text cannot be read on it, change the ink and keep the color.
- **A mood.** "Ceria", "mewah", "kalem" and "islami" are not palettes. Write the mood as three objects from this subject, then take colors from those objects.
- **Nothing.** Take color from evidence: the product, its wrapper, an ingredient, a tool, a uniform, a sign, the building, the paper it is written on. Wood, clay, rubber, tea, skin and rust are all warm, so this step alone keeps ending in orange and brown. Write down at least two things that are not warm before choosing.

Then name the color everyone would reach for. It is not forbidden, but it needs a reason beyond the trade itself.

| Subject | First reach | Look at |
|---|---|---|
| Coffee | Brown on cream, or blue with apricot or yellow as the escape | This shop's jar lids, kettle, tiles, sign, roast bag |
| Clinic | Teal and white | Uniform, medicine strip, queue ticket |
| Money, cashier | Navy, emerald | Banknotes, receipt copies, price tags, market crates |
| Food | Red and orange | The dish, its leaf or paper, the plate |
| Children | Every primary at once | One toy, the chalk, that school's uniform |
| Beauty | Blush and beige | Pigment, ingredient, packaging |
| Nature | Leaf green | Soil, seed, rust, sea, one named plant |
| Software, AI | Violet to blue, black with one neon | The thing the software handles |
| Wedding | Sage, blush, gold | The cloth the couple will wear |
| Repair, workshop | Orange or yellow with black | The floor, chalk marks, the tool roll, an enamel sign |

One first reach comes back whatever the subject: a full warm orange field, near-black brown ink and a pale blue-green accent. A swimming school and a bicycle workshop built with this guide both came out that way. On 19 live brand sites measured on screen, full orange was the main color of none. `scripts/draw_directions.py` therefore proposes a ground family with every direction, see [directions](directions.md). It is a counterweight to habit and never overrules a color the user named.

## 2 Build the combination

Three to five colors, each with one job: ground, ink, second field, signal, and perhaps paper.

1. **Ground.** Choose it first, at full strength, pale or deep. It covers the most and sets the temperature.
2. **Ink from the ground.** Take the ground's own hue and push it nearly to black, or nearly to white on a deep ground. Forest on lime, brown on yellow, plum on lilac. This one habit makes a bright page look chosen. Plain black on a bright color is the second choice.
3. **Second field.** Give it a relation you can say aloud: a step of the same family, a neighbor, or an opposite on a much smaller area.
4. **Signal.** One color that only means "act here". Do not use it as decoration elsewhere.

Then tune the set:

- One color shouts. If two are at full strength, separate them by lightness, or put ink or paper between them. Red on green or blue at equal lightness vibrates.
- Two muted colors of the same lightness turn to mud. Push one lighter, darker or stronger.
- Make the areas unequal. Write the split, for example 65 ground, 20 second field, 10 ink, 5 signal. Equal shares look like a swatch book.
- Tint greys toward the ground. Neutral grey beside a warm field looks dirty.
- A tool keeps a plain ground so that status colors keep their meaning. Give the identity to one field, the ink and the signal.
- Several products or categories can each own a plate: one flat ground with its own ink. Keep the frame around them quiet.

## 3 Flat, and still deep

These all count as gradients: linear, radial and conic blends, mesh and aurora backgrounds, colored glows, blurred blobs, gradient text, borders and buttons, a fade into the background and blended fills inside an SVG file. A subtle one still counts. Stripes, checks and plaids with hard stops are patterns. A photograph keeps its natural light.

| The urge | The flat answer |
|---|---|
| The first view feels empty | Larger type, a real object, or a second field with a hard edge |
| A card needs depth | A field one step lighter or darker, an overlap, or an offset shadow with a sharp edge |
| Text sits on a photograph | A solid plate, or a crop with a calm area |
| A button feels dead | One color step on hover, a 2px press on tap |
| Sections run together | A hard edge, a shape from the subject, or a full change of ground |
| A drawing looks thin | Two or three steps of one hue with a clean border between light and shadow. In SVG, two stops at the same offset give that edge |
| Loading | A flat block whose opacity pulses |
| Heat, level or amount | Four or five named steps |

**When the user does ask for a gradient,** make it good. Use one, in one place, between neighboring hues, mixed in oklch so the middle does not turn grey. Skip violet to blue unless they named it. Check text at the weakest point, and leave everything else flat.

## 4 Look before you commit

1. Put the palette on the real first screen, not on swatches. Try the same layout with a pale, a full and a deep ground. Choose the one that fits the request, not the safest.
2. Turn it grey. Text, fields and the main action must still separate.
3. Check each text and ground pair, including hover, selected, disabled, error and dark theme. Ordinary text needs 4.5:1, large text 3:1.
4. Never let hue alone carry meaning. Add a word, shape or position.
5. Compare with earlier work in this folder and with the habit above. A new project needs a different ground and a different pair. An empty folder proves nothing, so ask whether this ground would suit three other trades equally well.
6. Run scripts/measure-design.js, see [automation](automation.md). Answer `unasked-gradient`, `violet-controls`, `habit-orange` and `weak-contrast` before going on. It cannot see inside image files, so search your own SVG files for "Gradient" too.

Record each color as name, value, source, job and share. "Rosela, from the syrup, second field, 20%" stays consistent longer than accent-2. If the source column is empty, the color was a habit.

For combinations on real sites, see the flat color table in [web studies](studies.md). They show relations. Do not lift their values.
