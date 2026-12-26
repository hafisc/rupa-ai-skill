# Choose a structure from the decision

Before choosing styles, sketch two candidate reading orders in words or rough layouts. Change at least two of first visible object, navigation, spatial relationship, and primary interaction. Keep content and requirements constant. A new palette alone fails this test.

## Draw before you choose

An assistant left alone reaches for the same page every time, whatever the subject. Three sites built with this guide, two for a coffee shop and one for a swimming school, came out with one skeleton: the name as a giant object, a question answered with a row of choices, a shelf of drawn things, a board of facts, all on stacked color bands. Each looked fine alone. Together they were a template.

So let something outside your own taste make the first proposal. Run `python3 scripts/draw_directions.py "the user's sentence and the name"`. It draws three unlike directions from the tables below, always the same three for the same words. Without Python, count the letters in the name, start at that row in each table, wrapping round, and take every fifth row for the second and third.

1. Write the page you would have made anyway in one line. That is the control, not a candidate.
2. Read each draw against what this visitor came to do. Replace one part that fights the subject and say why. If two parts fight it, drop the draw.
3. Describe the two best in a sentence each and pick one. Choosing the control is allowed only when you can name what it does for this visitor that neither draw can.

### Page form

| Form | Fits when |
|---|---|
| One screen: everything needed fits a single composed view, no scrolling | Few facts, one action |
| Letter: one column written by a person, the action sits inside a sentence | Trust in the owner decides |
| Index: a long plain list of real items that drives one picture | Many comparable things |
| Next date first: the nearest real slot is the headline and the rest follows by time | Classes, events, visits |
| Plan of the place: a map, floor or route is the navigation | Going there is the point |
| Picture essay: images at honest, unequal sizes with short captions | Real photographs exist |
| Close to far: one object seen from detail to whole as the page goes on | One product or craft |
| Questions: what people really ask, in the order they ask it | Doubt stops people |
| One day: the work from first task to last, by the clock | The process earns the price |
| Two sides: one half stays, the other moves | Constant thing beside changing thing |
| Catalog wall: small consistent pictures, tight labels, no introduction | People know what they want |
| Tool first: the search, sum or booking fills the first view and works | One question brings everybody |
| Trade paper: the real document of this work, such as a ticket, slip, score or form | The document is known by heart |
| Sideways strip: a sequence that runs across, with buttons and a normal order in the code | A journey, line or scale |

### What is largest in the first view

| Largest thing | Watch for |
|---|---|
| A person doing the work | Never a stranger from stock |
| One number with its unit | It must be true |
| A full sentence, set large | It must be worth reading |
| An object cropped so close that it becomes a shape | Still recognizable |
| The place at a certain hour | Light and weather agree |
| A list, with no headline above it | First row carries the page |
| Empty field with small exact type | The emptiness needs an edge or a color |
| The customer's own words or request | Only if real, else write it as a question |
| A sign, label or stamp used in this trade | Letters stay readable |
| The name, set as a word and not turned into a toy | Short names only |

### Color spread

| Spread | How |
|---|---|
| One field for the whole page | Sections part by space and scale, not by color. A held picture may sit on a second step of it |
| Plain ground, color only in the things shown | The objects are the palette |
| Deep ground throughout | Tinted by the subject |
| One break | Two fields, changed exactly once, where the subject changes |
| Picture edge to edge | Type on a solid plate or a calm area |
| Colored type on a quiet ground | Large letters carry the color |

### Ground family

A color, brand or mood the user named always wins over this row. Otherwise find one true thing in this business that has the drawn color and take the exact shade from it. If nothing true has it, use the family of the next draw. See [color](color.md).

| Ground | Often true of |
|---|---|
| White, with the color only in what is shown | Products or photographs that carry the page |
| Pale and cool: sky, ice, mint | Water, enamel, clean rooms, copy paper |
| Pale pink or lilac | Cloth, sweets, soap, evening light |
| Full yellow | Signs, tape, raincoats, ripe fruit |
| Fresh green or lime | Leaves, sports floors, plastic baskets |
| Deep green | Blackboards, old shutters, card tables |
| Full blue | Workwear, tarpaulin, ink, enamel signs |
| Deep blue or petrol | Night, indigo cloth, uniforms |
| Full red | Lacquer, stamps, seals, toolboxes |
| Wine or plum | Syrup, leather, velvet, old book cloth |
| Near black with a tint | Rubber, iron, stages, night work |
| Cool grey | Concrete, steel, workshop floors |
| Clay, orange or brown | The assistant's own habit. Keep it only when the exact thing can be named |

### Main gesture

| Gesture | Good for |
|---|---|
| Read, then write or call | Services built on trust |
| Look along and stop | Collections and pictures |
| Compare two side by side | Choosing between few things |
| Pick a date or seat | Limited places |
| Type a few words | Search, names, messages |
| Move one thing by hand | A size, distance or mix that is felt |
| Open and go back | Many small stories |
| Nothing but scroll | The order itself persuades |

## Same industry, different needs

| Context | Start with | Defining behavior | On a phone |
|---|---|---|---|
| Museum visitor on site | Current floor and exhibit location | Select an accessible route | Keep the next turn legible offline |
| Museum member exploring at home | Curated objects and curatorial notes | Compare related pieces | Keep context while zooming |
| Restaurant guest with allergies | Ingredients and allergen notes | Filter dishes and confirm with staff | Keep warnings visible when expanding a dish |
| Restaurant owner managing tables | Occupancy and expected release times | Move or join reservations | Keep party size and conflicts together |
| Textile buyer comparing weaves | Two fabric crops at matching scale | Link zoom and carry selection into order | Switch samples at fixed magnification |
| Textile archive researcher | Index by region, material and period | Deep link to a record and provenance | Restore filters on return |
| Cashier reconciling a shift | Expected and counted totals, then discrepancies | Open a variance beside its transaction | Put discrepancy and correction together |
| Owner watching several shops | Exceptions by location and reporting period | Compare the same interval across locations | Keep period and units visible when drilling down |
| Ceramics studio booking classes | Next available dates and seats | Select a session before requesting contact details | Keep chosen date visible above the keyboard |
| Ceramic artist showing a body of work | Sequence of pieces at deliberate scales | Open dimensions, process and availability | Keep captions with images and offer a list |
| Rail passenger transferring | Next platform, walking time and freshness | Update gate changes without moving primary actions | Surface stale information before route detail |
| Trip planner weighing routes | Journey duration, transfers and price in rows | Compare departures against the same constraints | Pin selected journey while browsing alternatives |

Use these as contrasts. Never infer a mandatory theme from an industry. For an unfamiliar domain identify the artifact the user already understands, such as a seating plan or dispatch board. Carry over the relationship that makes it useful. Drop decorative imitation.

## Decision example

A warehouse operator needs to correct 80 product labels. Repeating a large package mockup consumes comparison space. Use an editable index with one synchronized preview. On a phone, open a focused editor and return to the same row. For a designer adjusting one label’s print margins, give the preview more room than the controls.

## Reject weak directions

Discard candidates that depend on unavailable media, hide the main action, require hover on touch devices or violate the existing product language. Prefer the one that exposes the hard decision soonest. If both resemble a generic marketing page, replace the hero with actual usable content and evaluate again. Preserve an expressive introduction when discovery itself is the product.
