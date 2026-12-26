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

On reduced motion remove travel, zoom, parallax and autoplay. Preserve meaning with immediate state changes. Respect system settings on native devices. Avoid scroll hijacking, forced intros and auto-playing sound. Test rapid reversal, interruption, Back, background/resume, slow hardware, keyboard and touch. Pause or skip persistent animation. Verify vendor terms, bundle cost and installed version before adding a library.
