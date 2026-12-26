# Interaction recipes

Eleven small builds seen in some form on strong sites, rewritten from scratch without libraries. Each works with a keyboard, with reduced motion and when the newer CSS is missing. The RUPA repository runs every block below in Chromium. Change the shapes, timing and copy to fit the idea. Pasting two of them unchanged into one page produces a new kind of template.

Pick one as the page's memorable moment. Spend the remaining effort on type, content and states.

| Need | Recipe |
|---|---|
| A name and one great picture | 1 Window |
| A strong word and no picture | 2 Floor type |
| Variants that feel different | 3 Repaint |
| A process that has an order | 4 Pinned steps |
| A list people open and leave | 5 Grow into detail |
| One value to tune by hand | 6 Dial |
| An object to celebrate | 7 Ring |
| A choice that should be felt | 8 Flood |
| A few chapters, each with its own color | 9 Plates |
| A sentence worth hearing | 10 Spoken line |
| One product, several things to say | 11 Held object |

Scroll-driven CSS became available in all major engines in late 2026, so older browsers still need the static state. Every block starts from that state and adds movement inside `@supports`. When a project already has GSAP or Motion, use it and keep the same fallbacks.

## 1 Window

The name splits around a window that opens as you scroll. On a phone the words sit above and below it.

```html
<section class="window">
  <div class="stage">
    <h1><span>Rumah</span> <span>Senja</span></h1>
    <img src="photo.jpg" alt="Teras kayu menghadap sawah saat matahari turun" width="1600" height="1000">
  </div>
</section>
<style>
  .window .stage { position: relative; height: 100svh; overflow: clip; }
  .window img { width: 100%; height: 100%; object-fit: cover; clip-path: inset(22% 8% round 9rem); }
  .window h1 { position: absolute; inset: 6% 5%; z-index: 1; margin: 0; display: flex; flex-direction: column;
    justify-content: space-between; font-size: min(15vw, 13rem); line-height: .85; pointer-events: none; }
  .window h1 span:last-child { align-self: end; }
  @media (min-width: 800px) {
    .window img { clip-path: inset(12% 30% round 14rem); }
    .window h1 { inset: 0 3%; flex-direction: row; align-items: center; font-size: min(13vw, 13rem); }
    .window h1 span:last-child { align-self: center; }
  }
  @supports (animation-timeline: view()) {
    @media (prefers-reduced-motion: no-preference) {
      .window { height: 200svh; view-timeline: --window; }
      .window .stage { position: sticky; top: 0; }
      .window img { animation: widen linear both; animation-timeline: --window; animation-range: contain 0% contain 90%; }
      @keyframes widen { to { clip-path: inset(0 0 round 0rem); } }
    }
  }
</style>
```

Check the words against the opened picture, because they end up on top of it. Choose a photo with calm sides or fade the words as it opens.

## 2 Floor type

One word fills the exact width and stands on the bottom edge. Measuring beats guessing a vw value, since every word and font has its own width.

```html
<header class="floor"><p>Bengkel keramik, Kasongan</p><h1 data-fit>Tanah liat</h1></header>
<style>
  .floor { box-sizing: border-box; min-height: 100svh; display: flex; flex-direction: column; justify-content: space-between; padding: 1.25rem; overflow: clip; }
  .floor h1 { margin: 0; font-size: 14vw; line-height: .8; white-space: nowrap; width: max-content; }
</style>
<script>
  for (const el of document.querySelectorAll('[data-fit]')) {
    const fit = () => {
      const box = getComputedStyle(el.parentElement)
      const room = el.parentElement.clientWidth - parseFloat(box.paddingLeft) - parseFloat(box.paddingRight)
      const size = parseFloat(getComputedStyle(el).fontSize)
      el.style.fontSize = size * room / el.getBoundingClientRect().width + 'px'
    }
    document.fonts.ready.then(fit)
    new ResizeObserver(fit).observe(el.parentElement)
  }
</script>
```

Keep it to one short word or name. A translated or user-written title needs wrapping text instead.

## 3 Repaint

Choosing a variant changes the whole room. Real radio buttons give keyboard support and state for free.

```html
<form class="flavors">
  <fieldset>
    <legend>Rasa</legend>
    <label><input type="radio" name="flavor" value="pandan" checked> Pandan</label>
    <label><input type="radio" name="flavor" value="jahe"> Jahe merah</label>
    <label><input type="radio" name="flavor" value="rosela"> Rosela</label>
  </fieldset>
</form>
<style>
  @property --field { syntax: '<color>'; inherits: true; initial-value: #c9dd9a; }
  @property --ink { syntax: '<color>'; inherits: true; initial-value: #17330f; }
  body { background: var(--field); color: var(--ink); }
  body:has([value=jahe]:checked) { --field: #7a1f12; --ink: #ffe3c2; }
  body:has([value=rosela]:checked) { --field: #f2a7bd; --ink: #4a0a22; }
  .flavors label { display: inline-flex; gap: .5rem; align-items: center; min-height: 44px; padding-inline: 1rem; }
  @media (prefers-reduced-motion: no-preference) { body { transition: --field .5s, --ink .5s; } }
</style>
```

Check text contrast in every world, including halfway through the change. Swap the product image and price along with the color.

## 4 Pinned steps

A picture stays while the steps pass. The text is ordinary content in reading order, so nothing is lost without the effect.

```html
<section class="steps">
  <figure><div class="kiln" role="img" aria-label="Suhu tungku naik sesuai langkah"></div></figure>
  <ol>
    <li><h3>Biskuit, 900°C</h3><p>Tanah menjadi keras tetapi masih menyerap air.</p></li>
    <li><h3>Glasir</h3><p>Lapisan kaca disapukan setelah badan dingin.</p></li>
    <li><h3>Bakar kedua, 1.240°C</h3><p>Glasir meleleh lalu mengunci permukaan.</p></li>
  </ol>
</section>
<style>
  .steps { display: grid; gap: 2rem; }
  .steps figure { margin: 0; position: sticky; top: 0; height: 40svh; }
  .steps ol { margin: 0; padding: 0; list-style: none; }
  .steps li { min-height: 60svh; padding: 1.5rem; }
  .kiln { height: 100%; background: #6b2b12; }
  @media (min-width: 800px) { .steps { grid-template-columns: 1fr 1fr; } .steps figure { height: 100svh; } .steps li { min-height: 100svh; display: grid; align-content: center; } }
  @supports (animation-timeline: view()) {
    .steps { view-timeline: --steps; }
    .kiln { animation: heat linear both; animation-timeline: --steps; animation-range: contain 0% contain 100%; }
    @keyframes heat { from { background: #33302e; } 50% { background: #b5380f; } to { background: #ffb347; } }
  }
</style>
```

A color change tied to scroll is safe for reduced motion. If your version moves or zooms, put it behind the same media query as recipe 1.

## 5 Grow into detail

The picture you tapped becomes the picture on the next screen, and Back returns to the same row.

```html
<ul class="list">
  <li><button data-open="1"><img src="photo.jpg" alt="" width="160" height="120"> Mangkuk kobalt</button></li>
  <li><button data-open="2"><img src="photo.jpg" alt="" width="160" height="120"> Piring abu</button></li>
</ul>
<article class="detail" hidden><button data-back>Kembali</button><img src="photo.jpg" alt="" width="800" height="600"><h2 tabindex="-1"></h2></article>
<style>.detail img { width: 100%; height: auto; } ::view-transition-group(piece) { animation-duration: .32s; }</style>
<script>
  const list = document.querySelector('.list'), detail = document.querySelector('.detail')
  const calm = matchMedia('(prefers-reduced-motion: reduce)')
  const swap = change => document.startViewTransition && !calm.matches
    ? document.startViewTransition(change).updateCallbackDone : Promise.resolve(change())
  let source = null
  const show = async id => {
    const from = source, next = id && list.querySelector(`[data-open="${id}"]`)
    const thumb = (next || from)?.querySelector('img')
    if (next && thumb) thumb.style.viewTransitionName = 'piece'
    if (!next) detail.querySelector('img').style.viewTransitionName = 'piece'
    await swap(() => {
      if (thumb) thumb.style.viewTransitionName = next ? '' : 'piece'
      detail.querySelector('img').style.viewTransitionName = next ? 'piece' : ''
      if (next) detail.querySelector('h2').textContent = next.textContent.trim()
      list.hidden = Boolean(next); detail.hidden = !next
    })
    source = next || null
    if (next) detail.querySelector('h2').focus()
    else if (from) { from.focus(); setTimeout(() => { thumb.style.viewTransitionName = '' }, 400) }
  }
  list.addEventListener('click', e => {
    const item = e.target.closest('[data-open]')
    if (item) { history.pushState({id: item.dataset.open}, ''); show(item.dataset.open) }
  })
  detail.querySelector('[data-back]').addEventListener('click', () => history.back())
  addEventListener('popstate', e => show(e.state?.id))
</script>
```

In a framework, use its router and give each item a real URL. The two rules that matter: only one element holds the name at a time, and focus follows the content.

## 6 Dial

A ring you turn, which is also a slider for a keyboard or screen reader.

```html
<div class="dial" role="slider" tabindex="0" aria-label="Suhu seduh" aria-valuemin="80" aria-valuemax="100" aria-valuenow="92" aria-valuetext="92 derajat"><output>92°</output></div>
<style>
  .dial { --turn: 0deg; width: min(14rem, 100%); aspect-ratio: 1; border-radius: 50%; display: grid; place-items: center; touch-action: none; user-select: none; -webkit-user-select: none; cursor: grab;
    background: repeating-conic-gradient(from var(--turn), #1d1d1b 0 3deg, #e8b21c 3deg 12deg); }
  .dial output { width: 74%; aspect-ratio: 1; border-radius: 50%; display: grid; place-items: center; background: #1d1d1b; color: #fff; font-size: 3rem; font-variant-numeric: tabular-nums; }
  .dial:focus-visible { outline: 3px solid #0b57d0; outline-offset: 4px; }
</style>
<script>
  const dial = document.querySelector('.dial'), min = 80, max = 100, perStep = 12
  let value = 92, last = null, carry = 0
  const set = n => {
    value = Math.min(max, Math.max(min, n))
    dial.setAttribute('aria-valuenow', value)
    dial.setAttribute('aria-valuetext', value + ' derajat')
    dial.querySelector('output').textContent = value + '°'
    dial.style.setProperty('--turn', (value - min) * perStep + 'deg')
  }
  const angle = e => { const b = dial.getBoundingClientRect(); return Math.atan2(e.clientY - b.top - b.height / 2, e.clientX - b.left - b.width / 2) * 180 / Math.PI }
  dial.addEventListener('pointerdown', e => { dial.setPointerCapture(e.pointerId); last = angle(e); carry = 0 })
  dial.addEventListener('pointermove', e => {
    if (last === null) return
    const now = angle(e); let d = now - last
    if (d > 180) d -= 360; if (d < -180) d += 360
    carry += d; last = now
    const steps = Math.trunc(carry / perStep)
    if (steps) { carry -= steps * perStep; set(value + steps) }
  })
  for (const type of ['pointerup', 'pointercancel']) dial.addEventListener(type, () => { last = null })
  dial.addEventListener('keydown', e => {
    const move = {ArrowUp: 1, ArrowRight: 1, ArrowDown: -1, ArrowLeft: -1, PageUp: 5, PageDown: -5}[e.key]
    if (move) set(value + move)
    else if (e.key === 'Home') set(min)
    else if (e.key === 'End') set(max)
    else return
    e.preventDefault()
  })
  set(value)
</script>
```

On a phone, turning a ring near the screen edge fights the back gesture. Keep it central and offer plus and minus buttons for precise values.

## 7 Ring

Words run round an object and turn with the scroll. The same words exist as normal text for people and search engines.

```html
<figure class="ring">
  <svg viewBox="0 0 400 400" aria-hidden="true">
    <defs><path id="rim" d="M200 200m-160 0a160 160 0 1 1 320 0a160 160 0 1 1 -320 0"/></defs>
    <text textLength="990"><textPath href="#rim">dipetik pagi, dimasak siang, ditutup rapat sebelum malam, </textPath></text>
  </svg>
  <img src="photo.jpg" alt="Selai nanas dalam toples kaca" width="600" height="600">
  <figcaption>Dipetik pagi, dimasak siang, ditutup rapat sebelum malam.</figcaption>
</figure>
<style>
  .ring { position: relative; width: min(90vw, 34rem); margin: auto; overflow: clip; }
  .ring svg { display: block; width: 100%; font-size: 28px; }
  .ring img { position: absolute; left: 22%; top: 22%; width: 56%; height: auto; aspect-ratio: 1; object-fit: cover; border-radius: 50%; }
  @supports (animation-timeline: view()) {
    @media (prefers-reduced-motion: no-preference) {
      .ring { view-timeline: --ring; }
      .ring svg { animation: turn linear both; animation-timeline: --ring; }
      @keyframes turn { from { rotate: -40deg; } to { rotate: 40deg; } }
    }
  }
</style>
```

Clipping matters: the corners of a turning square stick out and create sideways scrolling on a phone.

## 8 Flood

The new color spreads from the thing just touched and stops at a hard edge. It gives flat color drama without a blend. The browser holds a picture of the old page, so every letter keeps the right ink on its own side of the edge.

```html
<form class="flood">
  <fieldset>
    <legend>Sambal hari ini</legend>
    <label><input type="radio" name="sambal" value="terasi" checked> Terasi</label>
    <label><input type="radio" name="sambal" value="matah"> Matah</label>
    <label><input type="radio" name="sambal" value="ijo"> Ijo</label>
  </fieldset>
</form>
<style>
  .flood { --field: #c8321f; --ink: #ffe9d6; box-sizing: border-box; min-height: 80svh; padding: 2rem; background: var(--field); color: var(--ink); }
  .flood[data-world=matah], .flood:not([data-world]):has([value=matah]:checked) { --field: #f3dfc8; --ink: #5a1230; }
  .flood[data-world=ijo], .flood:not([data-world]):has([value=ijo]:checked) { --field: #8fb93e; --ink: #16290a; }
  .flood fieldset { margin: 0; padding: 0; border: 0; }
  .flood legend { font-size: min(11vw, 7rem); line-height: 1; margin-bottom: 1.5rem; }
  .flood label { display: inline-flex; gap: .5rem; align-items: center; min-height: 44px; padding-inline-end: 1.5rem; }
  ::view-transition-old(root), ::view-transition-new(root) { animation: none; mix-blend-mode: normal; }
  ::view-transition-new(root) { animation: flood .65s cubic-bezier(.22, 1, .36, 1); }
  @keyframes flood { from { clip-path: circle(0 at var(--x) var(--y)); } to { clip-path: circle(150vmax at var(--x) var(--y)); } }
</style>
<script>
  const flood = document.querySelector('.flood'), calm = matchMedia('(prefers-reduced-motion: reduce)')
  const paint = () => { flood.dataset.world = flood.querySelector(':checked').value }
  paint()
  flood.addEventListener('change', event => {
    const box = event.target.getBoundingClientRect(), root = document.documentElement.style
    root.setProperty('--x', box.x + box.width / 2 + 'px')
    root.setProperty('--y', box.y + box.height / 2 + 'px')
    if (!document.startViewTransition || calm.matches) return paint()
    document.startViewTransition(paint)
  })
</script>
```

The rules on `root` apply to every view transition on the page. When you also use recipe 5, set a class on the html element for the length of the flood and scope them to it.

## 9 Plates

Each chapter is one flat color that slides over the last. It is only sticky positioning, so there is no script to fail and the scroll stays natural.

```html
<section class="plates">
  <article><h3>Pagi</h3><p>Bubur, telur setengah matang, teh tawar. Mulai 05.30.</p></article>
  <article><h3>Siang</h3><p>Nasi campur dengan tiga lauk pilihanmu. Mulai 10.00.</p></article>
  <article><h3>Malam</h3><p>Sate dan sup sampai arangnya habis. Mulai 18.00.</p></article>
</section>
<style>
  .plates article { box-sizing: border-box; min-height: 100svh; padding: 1.5rem; display: grid; align-content: space-between; }
  .plates h3 { margin: 0; font-size: min(22vw, 20rem); line-height: .85; }
  .plates p { margin: 0; max-width: 24ch; font-size: 1.375rem; }
  .plates article:nth-child(1) { background: #f6c445; color: #3f2300; }
  .plates article:nth-child(2) { background: #e2583a; color: #2b0703; }
  .plates article:nth-child(3) { background: #1f2b24; color: #f6d9a8; }
  @media (min-height: 34rem) and (prefers-reduced-motion: no-preference) { .plates article { position: sticky; top: 0; } }
</style>
```

A sticky plate taller than the screen hides its own last lines. The height condition uses rem, so it switches off on short screens and for people with large text. Keep each plate to what fits, or leave it unpinned.

## 10 Spoken line

One sentence that is read aloud by the scroll. Each word takes its full ink as it is reached. The waiting ink is already readable, so nobody has to wait for the text.

```html
<section class="spoken">
  <p><span style="--i:0">Kami</span> <span style="--i:1">menjahit</span> <span style="--i:2">satu</span> <span style="--i:3">jaket</span> <span style="--i:4">untuk</span> <span style="--i:5">satu</span> <span style="--i:6">orang,</span> <span style="--i:7">lalu</span> <span style="--i:8">menyimpan</span> <span style="--i:9">polanya.</span></p>
</section>
<style>
  .spoken { background: #f3c9d3; color: #4a0f24; }
  .spoken p { margin: 0; padding: 18vh 5vw; max-width: 14ch; font-size: min(11vw, 8rem); line-height: 1; }
  @supports (animation-timeline: view()) {
    @media (prefers-reduced-motion: no-preference) {
      .spoken { height: 220svh; view-timeline: --spoken; }
      .spoken p { position: sticky; top: 0; }
      .spoken span { animation: ink linear both; animation-timeline: --spoken;
        animation-range: contain calc(var(--i) * 8%) contain calc(var(--i) * 8% + 6%); }
      @keyframes ink { from { color: #b2566f; } }
    }
  }
</style>
```

Use it for a sentence worth hearing, once. Ten to fifteen words is the limit. If the owner would not say it aloud, set it as plain text.

## 11 Held object

One thing stays in the middle while flat fields pass behind it and the words beside it change. The edge of each field does the animating, so it works without a script or new CSS.

```html
<section class="held">
  <div class="thing"><svg viewBox="0 0 200 200" role="img" aria-label="Gasing kayu dilihat dari atas"><circle cx="100" cy="100" r="96" fill="#7a3b12"/><circle cx="100" cy="100" r="78" fill="#d98a2b"/><path d="M100 22a78 78 0 0 1 67.5 39L100 100zM167.5 139A78 78 0 0 1 100 178V100zM32.5 139A78 78 0 0 1 32.5 61L100 100z" fill="#7a3b12"/><circle cx="100" cy="100" r="26" fill="#f6dfb4"/><circle cx="100" cy="100" r="9" fill="#7a3b12"/></svg></div>
  <article><h3>Dibubut</h3><p>Kayu sawo dari pohon tua, diputar pelan sampai bulat.</p></article>
  <article><h3>Ditimbang</h3><p>Pakunya digeser sampai gasing berdiri tanpa goyang.</p></article>
  <article><h3>Dilempar</h3><p>Talinya dua depa. Putaran terlama kami empat menit.</p></article>
</section>
<style>
  .held .thing { position: sticky; top: 0; z-index: 1; height: 100svh; margin-bottom: -100svh; display: grid; place-items: center; pointer-events: none; }
  .held .thing svg { width: min(34vw, 62svh); }
  .held article { box-sizing: border-box; min-height: 100svh; padding: 2rem 4vw; display: grid; align-items: center; gap: 1rem; grid-template-columns: minmax(0, 1fr) min(34vw, 62svh) minmax(0, 1fr); }
  .held h3 { margin: 0; font-size: min(5.5vw, 5rem); line-height: 1; }
  .held p { margin: 0; grid-column: 3; max-width: 22ch; font-size: 1.25rem; line-height: 1.4; }
  .held article:nth-of-type(1) { background: #bfe0d2; color: #12382b; }
  .held article:nth-of-type(2) { background: #f0b7a4; color: #4b1407; }
  .held article:nth-of-type(3) { background: #1b3a5c; color: #e4eef7; }
  @media (max-width: 700px) {
    .held .thing { height: 50svh; margin-bottom: -50svh; }
    .held .thing svg { width: min(64vw, 40svh); }
    .held article { padding: 52svh 1.25rem 2rem; grid-template-columns: minmax(0, 1fr); align-content: start; }
    .held h3 { font-size: min(13vw, 4rem); }
    .held p { grid-column: 1; }
  }
  @supports (animation-timeline: view()) {
    @media (prefers-reduced-motion: no-preference) {
      .held { view-timeline: --held; }
      .held svg { animation: spin linear both; animation-timeline: --held; }
      @keyframes spin { to { rotate: 1turn; } }
    }
  }
</style>
```

The object needs an outline that reads on every field, so test it against each color. Let it do what the real thing does as it moves: a top turns, a kettle does not.

## Before you ship any of them

- Load the page with scripts off and with reduced motion on. The content and the action must still be there.
- Double the text size on a phone width. Anything you drag must not select the words around it, so give the whole track `user-select: none`.
- Scroll fast, scroll back, resize halfway, press Back twice.
- Try it on a slow phone. If a frame drops there, make the effect smaller before making it cleverer.
- Ask what someone would describe to a friend. If the answer is "it fades in", the moment is missing.
