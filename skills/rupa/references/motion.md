# Motion and interactive experience

For tested page interactions see [recipes](recipes.md). For a film that ends as a video file see [motion graphic](motion-graphic.md).

Start by naming what the movement explains. If removing it improves understanding, remove it. Define trigger, changed property, interruption, completion, reduced-motion alternative and input equivalent before adding dependencies.

| Need | Smallest likely tool | Failure and fallback |
|---|---|---|
| Button confirmation or accordion | CSS state transition | Text and expanded state update immediately |
| Interruptible image reveal | Web Animations API | Cancel old animation, final image initially visible without scripts |
| Shared item across routes | Platform transitions or existing Motion library | Restore focus, URL and scroll without animation |
| Scroll-driven editorial sequence or parallax | Native scroll timeline where supported, GSAP for coordinated scenes | Preserve natural scroll and readable document order |
| Drag with reorder | Platform gestures or existing motion library | Keys, move controls, undo and announced position |
| Authored illustration | Rive for interactive state, Lottie for playback | Rights-cleared poster frame and equivalent text |
| Inspectable 3D product | Three.js or React Three Fiber in an appropriate stack | Static angles, accessible specs, load on demand |
| Expressive pointer or text | Optional enhancement on fine pointers | Native cursor for controls, full text read once, no hover dependency |
| Content loading | Reserved geometry or skeleton | No fabricated progress, announce actual outcome |

Use a short response for frequent feedback. Start near 120–180 ms for state changes and 200–320 ms for panel continuity, then judge at interaction speed. Let gestures track the hand. Avoid staggered waits on critical paths. Prefer transform and opacity when appropriate. Keep layout ownership clear. Reserve space for late assets. Avoid continuous work offscreen, remove listeners on teardown and release heavy scene resources.

## Flat color moves well

A hard edge is easy to follow, so flat pages can be lively without blends, glows or blur. Pick one or two of these and repeat them with meaning.

| Move | How | Use it for |
|---|---|---|
| Flood | A field grows from the touched point, [recipe 8](recipes.md) | Choosing a variant, entering a mode |
| Cover | A plate slides over the last one, [recipe 9](recipes.md) | Chapters, times of day, steps |
| Wipe | clip-path reveals along a straight or subject-shaped edge | A picture or headline arriving once |
| Press | 2px down, the sharp offset shadow shrinks by the same amount | Every tap |
| Step | `steps(4)` between drawn poses | Steam, a wink, a flag, a character |
| Drift | One cut-out object moves a few pixels with scroll | Depth between flat layers |
| Stamp | Scale from 1.15 to 1 in about 180 ms, no bounce | Paid, saved, done |

Speeds read from 17 live brand sites in December 2026: hover and state changes mostly ran 0.15 to 0.4 s, and the entrances that were running took 0.65 to 1.25 s. Curves that start fast and settle slowly, such as `cubic-bezier(.22, 1, .36, 1)`, were common. Slow loops of 20 s and more stayed in the background. Wise puts a pause button on its moving coins. Anything that moves for more than five seconds needs one.

## Calm, interruption and cost

On reduced motion remove travel, zoom, parallax and autoplay. Preserve meaning with immediate state changes. Respect system settings on native devices. Avoid scroll hijacking, forced intros and auto-playing sound. Test rapid reversal, interruption, Back, background/resume, slow hardware, keyboard and touch. Pause or skip persistent animation. Verify vendor terms, bundle cost and installed version before adding a library.
