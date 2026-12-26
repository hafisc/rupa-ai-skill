# Make a motion graphic

For promo videos, app introductions, reels and animated posts that end as a video file. For movement inside a website or app read [motion](motion.md) instead.

The method was taken apart from HaloTamu, a 36-second vertical film for a wedding invitation service. Reuse the method. The moon, the serif and the gold belong to that brand. A new project gets its own idea from [expression](expression.md).

## Why that film holds attention

**Nothing is cut. Something is always handed over.** The last object of one scene becomes the first object of the next:

greeting "Halo, Bu Ratna / Om Budi / Sarah" → the name slot lands on "Tamu" and the two words join as the logo → the camera falls into the letter o → the hole is a moon → the moon is the cover of an invitation → the cover is a phone screen → the phone spins, and each time its back faces us the design changes → the Publish button becomes the link → the link sends threads to eight guests → the guests are pulled into one card → the card's dust forms a QR code → the scan flips it into "Selamat datang" → the background closes back to the logo.

Every handover also explains the product. Watching the objects is reading the pitch.

**The first two seconds ask a question.** Names swap faster and faster (0.50, 0.40, 0.36, 0.34 seconds apart), then stop on the brand. Speed creates tension, the stop releases it.

**One headline per idea, two to four words.** It arrives, stays about a second, leaves faster than it came.

**The product is the real one.** Screens were captured from the live demo at three times size. No invented interface.

**Sound and picture share one clock.** Every hit is a constant in the animation file, so moving a scene moves its sound.

## 1 Write the chain first

Fill this in before any code. If a row has no object to hand over, the scenes are slides.

| Time | What the viewer learns | Object on stage | Becomes | Words | Sound |
|---|---|---|---|---|---|

- 15 seconds holds 3 or 4 ideas, 30 to 40 seconds holds 6 to 8. Cut ideas before cutting time.
- Hook inside 2 seconds, product visible by 5, one action at the end held for at least 2 seconds with the address readable.
- Plan three strong moments. Around them keep movement calm, or nothing stands out.
- Good handovers: a letter's hole becomes a window, a button becomes the result it creates, a turn hides a swap, a color floods out from the thing just touched, many parts gather into one, one splits into many.
- Get the real logo, screens, photographs and fonts, with the right to use them. Never fake reviews, user counts or features. Label sample data if it could be read as fact.

## 2 Set the clock

Pick a tempo, then place the big moments on beats. At 100 BPM one beat is 0.6 s. Write moments as named constants (`TURN = 4.8`) and derive everything else from them.

| Move | Start from |
|---|---|
| Word enters | 0.75 s, fast start and long settle, words 0.07–0.16 s apart, each a little lower than the last |
| Word leaves | 0.3 s, accelerating |
| Object travels or camera moves | 0.7–1.3 s, slow at both ends |
| Tile or badge pops | 0.5 s with a small overshoot |
| Full turn that hides a swap | 0.85 s, swap exactly when the back faces the camera |
| Color flood | 0.75 s, growing from the touched point |
| Button press | 0.25 s, shrink 7% and return, ripple after |
| Rest | Something breathes very slightly, 1–2% or a few pixels |

Change the numbers with the character of the brand. A bank does not bounce. A toy shop may.

Reading time decides the minimum: about 0.3 s per word plus half a second, judged on a phone by someone who has not seen the text.

## 3 Build it as a function of time

Copy assets/motion-starter into the project. Its test pattern shows the structure and is not a design. The rule that makes everything else work: `draw(t)` sets the whole picture from `t` alone. No CSS transitions, no timers, no `Math.random()`, no memory of the previous frame. Then any frame can be opened directly, rendered in any order and compared after a change.

engine.js gives you `part` (progress of one move), `keys` (a value through several moments), `ease`, `seeded` (repeatable randomness), `show` and `words`. HTML, SVG, canvas and 3D CSS all work on the same stage.

Open index.html#play through a local server to watch it, or `#t=4.8` to stand on one moment.

If the project already uses Remotion, After Effects or another tool, keep it. The chain, the clock and the checks still apply.

## 4 Look at stills, then sheets

From the project folder, with Playwright installed there and ffmpeg on PATH or in FFMPEG:

```sh
node RUPA/scripts/render-motion.mjs . photo 0.4 2.6 4.8
node RUPA/scripts/render-motion.mjs . sheet 0.5
node RUPA/scripts/render-motion.mjs . cues
python RUPA/scripts/motion_sound.py cues.json sound.wav
node RUPA/scripts/render-motion.mjs . video --fps 30 --blur 8 --sound sound.wav
```

`sheet` puts one frame every half second on a single page. Read it like a comic:

- Can you retell the story from the sheet alone?
- Is any frame empty, or caught between two scenes with nothing to look at?
- Is each headline fully visible in at least two neighboring frames?
- Are three frames in a row almost the same? Tighten there.
- Is important text clear of the top tenth and bottom fifth, where vertical apps place their own buttons?

Look at stills at full size for blurred type, broken edges and wrong spelling. Fix on stills. Rendering the full film is the last step.

`--blur 8` averages several moments per frame, like a camera shutter. List the fastest moves in `window.fast` so they get the full number and calm parts stay cheap. Without blur, quick turns flicker.

## 5 Sound

Half of the quality people feel is sound. motion_sound.py synthesizes simple effects from the cue list: whoosh, pop, click, key, thud, chime, rise. Match weight to size, and let repeated items climb in pitch (eight guests, eight rising notes) so the ear hears progress.

- For music use a track the user has licensed or made, passed as `--music`. It dips under the effects on its own. Do not take songs from the internet or from a reference video.
- Take the instrument color from the subject. HaloTamu used tones in the spirit of a gamelan because the invitation was Javanese.
- Check on a phone speaker, which drops nearly everything below 250 Hz. Then check with sound off, since many people watch that way. Both must work.

## 6 Before delivery

1. Watch once at normal speed without stopping, then once muted.
2. Read every word aloud. Check names, prices and the address against the source.
3. Confirm size, duration, frame rate and that the audio ends with the picture.
4. Avoid more than three flashes in a second.
5. Export per channel by moving the layout, not by cropping: 9:16, 1:1 or 4:5, 16:9.
6. Deliver the video together with the source folder, so next month's change takes minutes.

## Reference videos

When the user supplies examples, note what each one does with time: first image, number of scenes, how scenes connect, where it speeds up, how text enters, where the sound lands. Take one or two of those decisions. Leave their footage, music, characters and layout alone.
