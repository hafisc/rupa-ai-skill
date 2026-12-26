// Contract read by render-motion.mjs: STAGE, LENGTH, draw(t), cues, fast, ready.
const {lerp, part, ease, keys, css, words} = Motion
const at = id => document.getElementById(id)

const STAGE = {width: 1080, height: 1920}, LENGTH = 4
// Name every important moment once. Picture and sound both read these.
const DROP = .3, OPEN = 1.6, FILL = 2.9

function draw(t) {
  // One object handed from scene to scene: dot, then bar, then the whole background.
  const fall = ease.spring(part(t, DROP, .6)), open = ease.inOut(part(t, OPEN, .7)), fill = ease.inOut(part(t, FILL, .75))
  const width = lerp(lerp(160, 920, open), 2600, fill), height = lerp(160, 2600, fill)
  css(at('piece'), {
    width: width + 'px', height: height + 'px', left: 540 - width / 2 + 'px',
    top: keys(t, [[0, -300], [DROP, -300], [DROP + .6, 960, () => fall], [FILL, 960]]) - height / 2 + 'px',
    borderRadius: lerp(80, 0, fill) + 'px'
  })
  at('title').style.color = t > FILL + .3 ? '#fff' : '#111'
  words(at('title'), ['One object'], t, DROP + .2, OPEN - .2) ||
    words(at('title'), ['changes *shape'], t, OPEN + .1, FILL) ||
    words(at('title'), ['and carries', 'the *story'], t, FILL + .45, 99)
}

// Sounds: whoosh, pop, click, key, thud, chime, rise. Optional: length, gain, step (scale note), pan.
const cues = [
  {sound: 'whoosh', at: DROP, length: .5}, {sound: 'thud', at: DROP + .45},
  {sound: 'whoosh', at: OPEN, length: .7}, {sound: 'chime', at: OPEN + .6, step: 2},
  {sound: 'rise', at: FILL - .6, length: .6}, {sound: 'thud', at: FILL + .4}, {sound: 'chime', at: FILL + .5, step: 5}
]
const fast = [[OPEN, OPEN + .7], [FILL, FILL + .75]] // moments that need full motion blur
const ready = document.fonts.ready.then(() => Promise.all([...document.images].map(i => i.decode())))
Object.assign(window, {STAGE, LENGTH, draw, cues, fast, ready})

const spot = location.hash.match(/^#t=([\d.]+)/)
ready.then(() => {
  draw(spot ? Number(spot[1]) : 0)
  if (location.hash === '#play') {
    const start = performance.now()
    ;(function loop() { draw((performance.now() - start) / 1000 % LENGTH); requestAnimationFrame(loop) })()
  }
})
