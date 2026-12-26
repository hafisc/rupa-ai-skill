(input) => {
  // Measure the visual decisions on a rendered page. Works on a reference site or on your own build.
  // Read-only: no requests, writes or storage. Returns numbers and font names, never page copy.
  // Options: expressive (true for campaign or brand pages), gradient (true when the user asked for one),
  // limit (maximum elements read).
  const options = input || {} // Python Playwright passes null when no argument is given
  const limit = options.limit || 6000
  const vw = innerWidth, vh = innerHeight
  const root = document.documentElement
  const round = (n, d = 0) => Number(n.toFixed(d))
  const add = (map, key, n) => map.set(key, (map.get(key) || 0) + n)
  const top = (map, count = 6) => {
    const total = [...map.values()].reduce((a, b) => a + b, 0) || 1
    return [...map].sort((a, b) => b[1] - a[1]).slice(0, count)
      .map(([value, n]) => ({value, share: round(100 * n / total)}))
  }
  // Canvas normalises every CSS color syntax, including oklch and color-mix, to sRGB bytes.
  const pen = Object.assign(document.createElement('canvas'), {width: 1, height: 1})
    .getContext('2d', {willReadFrequently: true})
  const cache = new Map()
  const rgba = css => {
    if (!cache.has(css)) {
      pen.clearRect(0, 0, 1, 1)
      pen.fillStyle = '#000'
      pen.fillStyle = css
      pen.fillRect(0, 0, 1, 1)
      cache.set(css, [...pen.getImageData(0, 0, 1, 1).data])
    }
    return cache.get(css)
  }
  const hex = c => '#' + c.slice(0, 3).map(n => n.toString(16).padStart(2, '0')).join('')
  const hsl = ([r, g, b]) => {
    r /= 255; g /= 255; b /= 255
    const max = Math.max(r, g, b), min = Math.min(r, g, b), d = max - min, l = (max + min) / 2
    const h = !d ? 0 : max === r ? ((g - b) / d + 6) % 6 : max === g ? (b - r) / d + 2 : (r - g) / d + 4
    return {h: h * 60, s: d ? d / (1 - Math.abs(2 * l - 1)) : 0, l, chroma: d}
  }
  const luminance = c => {
    const [r, g, b] = c.slice(0, 3).map(n => (n /= 255) <= 0.04045 ? n / 12.92 : ((n + 0.055) / 1.055) ** 2.4)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b
  }
  const contrast = (a, b) => {
    const [hi, lo] = [luminance(a), luminance(b)].sort((x, y) => y - x)
    return (hi + 0.05) / (lo + 0.05)
  }
  // Stripes and checks with hard stops are patterns. A blend is two colors with distance between them.
  const blends = image => (image.match(/gradient\((?:[^()]|\((?:[^()]|\([^()]*\))*\))*\)/g) || []).some(one => {
    const stops = [...one.matchAll(/((?:rgba?|oklch|oklab|lab|lch|color)\([^)]*\))([^,)]*)/g)]
      .map(m => ({color: m[1], at: (m[2].includes('(') ? [m[2].trim()] : m[2].trim().split(/\s+/)).filter(Boolean)}))
    return stops.some((stop, i) => {
      const next = stops[i + 1]
      if (!next || next.color === stop.color) return false
      const from = stop.at[stop.at.length - 1], to = next.at[0]
      if (!from || !to) return true
      const unit = x => x.replace(/^[-+\d.e]+/i, '')
      return from !== to && !(unit(from) === unit(to) && parseFloat(to) - parseFloat(from) <= 1)
    })
  })
  const blendedPaint = value => {
    const id = /^url\(["']?#([^"')]+)/.exec(value || '')
    const source = id && document.getElementById(id[1])
    if (!source || !/Gradient$/.test(source.tagName)) return false
    const owner = source.querySelector('stop') ? source : document.querySelector(source.getAttribute('href') || 'none') || source
    const stops = [...owner.querySelectorAll('stop')].map(n => {
      const s = getComputedStyle(n)
      return {color: s.stopColor + s.stopOpacity, at: n.offset.baseVal}
    })
    return stops.some((stop, i) => i && stop.color !== stops[i - 1].color && stop.at - stops[i - 1].at > 0.01)
  }
  // The solid color behind an element, or null when a picture, a blend or transparency makes it unknowable here.
  const backdrop = node => {
    for (let n = node; n; n = n.parentElement) {
      const s = getComputedStyle(n), paint = rgba(s.backgroundColor)
      if (s.backgroundImage !== 'none' || Number(s.opacity) < 1 || s.mixBlendMode !== 'normal') return null
      if (paint[3] > 250) return paint
      if (paint[3] > 4 || /absolute|fixed/.test(s.position)) return null
    }
    return [255, 255, 255, 255]
  }
  const family = s => s.fontFamily.split(',')[0].replace(/["']/g, '').trim()

  const fonts = new Map(), sizes = new Map(), inks = new Map(), fields = new Map(), radii = new Map()
  const aligns = new Map(), tracks = new Map()
  let display = null, gradientText = 0, blurred = 0, shadows = 0, eyebrows = 0, headings = 0
  let pills = 0, controls = 0, arrows = 0, sticky = 0, stripes = 0, boxes = 0, italicAccent = 0, mono = 0, chars = 0
  let gradients = 0, looping = 0, violet = 0, violetControls = 0
  const pairs = new Map(), texts = [], layers = [], spots = {left: 0, center: 0, right: 0, other: 0}
  const isViolet = ([r, g, b]) => b > 150 && b - g > 60 && r > 70 && b > r && r - g > -10
  const seen = Array.from(document.body?.querySelectorAll('*') || []).slice(0, limit)
  const drawn = new Set()
  for (const node of seen) {
    const box = node.getBoundingClientRect()
    if (box.width < 2 || box.height < 2) continue
    const s = getComputedStyle(node)
    if (s.visibility === 'hidden' || s.display === 'none') continue
    const own = [...node.childNodes].filter(n => n.nodeType === 3).map(n => n.data.trim()).join('')
    const size = parseFloat(s.fontSize)
    const clip = s.webkitBackgroundClip === 'text' || s.backgroundClip === 'text'
    if (own) {
      chars += own.length
      add(fonts, family(s), own.length)
      add(sizes, round(size), own.length)
      add(inks, hex(rgba(s.color)), own.length)
      add(aligns, s.textAlign === 'center' ? 'center' : 'edge', own.length)
      if (/mono|courier|consol/i.test(s.fontFamily.split(',')[0])) mono += own.length
      if (clip && s.backgroundImage.includes('gradient')) gradientText++
      const ink = rgba(s.color), behind = !clip && ink[3] > 250 && !node.closest('[disabled],[aria-disabled="true"],[aria-hidden="true"],svg') && backdrop(node)
      if (behind) {
        const large = size >= 24 || (size >= 18.66 && Number(s.fontWeight) >= 700)
        texts.push({node, x: box.x + box.width / 2, y: box.y + box.height / 2, key: hex(ink) + hex(behind) + large, pair: {ink: hex(ink), ground: hex(behind), ratio: round(contrast(ink, behind), 2), px: round(size), needs: large ? 3 : 4.5}})
      }
      if (own.length > 1 && size >= vw * 0.028) {
        const range = document.createRange()
        range.selectNodeContents([...node.childNodes].find(n => n.nodeType === 3 && n.data.trim()))
        const line = range.getBoundingClientRect(), mid = (line.left + line.right) / 2 / vw
        spots[line.left < vw * 0.12 && mid < 0.45 ? 'left' : Math.abs(mid - 0.5) < 0.06 ? 'center' : mid > 0.55 ? 'right' : 'other']++
      }
      if (/[→↗➔➜]\s*$/.test(own) && node.closest('a,button')) arrows++
      if (own.length > 1 && (!display || size > display.px)) display = {
        px: round(size), vw: round(100 * size / vw, 1), family: family(s), weight: s.fontWeight,
        serif: /(^|,)\s*serif\s*$/.test(s.fontFamily), lineHeight: round(parseFloat(s.lineHeight) / size || 0, 2),
        tracking: round((parseFloat(s.letterSpacing) || 0) / size, 3), transform: s.textTransform
      }
    }
    if (/^H[12]$/.test(node.tagName)) {
      headings++
      const before = node.previousElementSibling
      if (before) {
        const b = getComputedStyle(before), t = before.textContent.trim()
        const small = parseFloat(b.fontSize) <= Math.max(16, size * 0.5)
        if (t && t.length < 48 && small && (b.textTransform === 'uppercase' || parseFloat(b.borderRadius) > 99 ||
            /mono/i.test(b.fontFamily) || (t === t.toUpperCase() && /[A-Z]/.test(t)))) eyebrows++
      }
      const accent = [...node.querySelectorAll('em,i,span')].some(n => {
        const e = getComputedStyle(n), t = n.textContent.trim().length
        return t > 1 && t < node.textContent.trim().length * 0.6 && e.fontStyle === 'italic' && s.fontStyle !== 'italic'
      })
      if (accent) italicAccent++
    }
    const paint = rgba(s.backgroundColor)
    const area = Math.min(box.width, vw) * Math.min(box.height, vh * 2)
    if (paint[3] > 200) add(fields, hex(paint), area)
    if (paint[3] > 4 || s.backgroundImage !== 'none' || node.matches('img,video,canvas,svg')) layers.push({node, box})
    // Patterns, pseudo-elements and drawings carry color too. Without them a woven or illustrated page looks one-colored.
    for (const skin of [s, getComputedStyle(node, '::before'), getComputedStyle(node, '::after')]) {
      if (skin !== s && skin.content === 'none') continue
      if (skin !== s) drawn.add(hex(rgba(skin.backgroundColor)))
      if (blends(skin.backgroundImage) || blends(skin.borderImageSource)) gradients++
      for (const c of skin.backgroundImage.match(/(?:rgba?|oklch|oklab|lab|lch|color)\([^)]*\)/g) || []) drawn.add(hex(rgba(c)))
    }
    if (node instanceof SVGGeometryElement && !/^(none|url)/.test(s.fill)) drawn.add(hex(rgba(s.fill)))
    if (node instanceof SVGElement && (blendedPaint(s.fill) || blendedPaint(s.stroke))) gradients++
    if (s.backgroundImage.includes('gradient')) {
      if ((s.backgroundImage.match(/(?:rgba?|oklch|oklab|lab|lch|color)\([^)]*\)/g) || []).some(c => isViolet(rgba(c)))) violet++
    }
    if (s.backdropFilter && s.backdropFilter !== 'none') blurred++
    const shadow = s.boxShadow !== 'none'
    if (shadow) shadows++
    const radius = parseFloat(s.borderTopLeftRadius) || 0
    const border = parseFloat(s.borderTopWidth) || 0
    const left = parseFloat(s.borderLeftWidth) || 0
    if (left >= 2 && left > border * 1.9 && box.height > 40) stripes++
    if (s.position === 'sticky') sticky++
    if (s.animationIterationCount === 'infinite' && s.animationName !== 'none') looping++
    if (node.matches('button,[role="button"],a')) {
      const solid = paint[3] > 40 || border > 0
      if (solid && box.height > 20 && box.height < 90) {
        controls++
        if (paint[3] > 200 && isViolet(paint)) violetControls++
        if (radius >= box.height / 2 - 1) pills++
      }
    } else if (box.width > 140 && box.height > 90 && (radius > 0 || shadow || border > 0)) {
      boxes++
      add(radii, round(radius), 1)
    }
  }
  // Runs of three or more sibling blocks with the same size and structure.
  let twinRows = 0
  for (const parent of seen) {
    const kids = [...parent.children].filter(k => k.getBoundingClientRect().height > 90)
    if (kids.length < 3 || kids.length > 6) continue
    const a = kids.map(k => k.getBoundingClientRect())
    const shape = kids.map(k => [...k.children].map(c => c.tagName).join())
    const same = a.every(r => Math.abs(r.width - a[0].width) < 3 && Math.abs(r.top - a[0].top) < 3)
    if (same && a[0].width < vw * 0.45 && shape.every(x => x === shape[0] && x)) twinRows++
  }
  const ground = fields.size ? [...fields].sort((a, b) => b[1] - a[1])[0][0] : null
  const back = [document.body, root].map(n => n && rgba(getComputedStyle(n).backgroundColor)).find(c => c && c[3] > 200)
  const canvasColor = back ? hex(back) : ground || '#ffffff'
  const tone = hsl(canvasColor.match(/\w\w/g).map(x => parseInt(x, 16)))
  const accents = [...new Map([...fields, ...inks, ...[...drawn].map(c => [c])]).keys()]
    .map(value => ({value, ...hsl(value.match(/\w\w/g).map(x => parseInt(x, 16)))}))
    .filter(c => c.chroma > 0.25 && c.l > 0.12 && c.l < 0.92)
  const name = display ? display.family : ''
  const lead = top(fonts, 1)[0]?.value || ''
  const plain = /^(inter|roboto|arial|helvetica|open sans|poppins|system-ui|-apple-system|segoe ui|geist|instrument sans)\b/i
  const vogue = /^(playfair|instrument serif|fraunces|cormorant|dm serif|newsreader|lora)/i
  const share = (n, of) => of ? round(100 * n / of) : 0

  const signals = []
  const flag = (code, value) => signals.push({code, value})
  if (plain.test(name) && plain.test(lead)) flag('default-sans-throughout', name)
  if (gradients && !options.gradient) flag('unasked-gradient', gradients)
  if (violet) flag('violet-gradient', violet)
  if (violetControls) flag('violet-controls', violetControls)
  if (gradientText) flag('gradient-text', gradientText)
  // A weak pair counts only when nothing else is painted at that spot, such as a photograph beside the text in the markup.
  for (const {node, x, y, key, pair} of texts) {
    if (pairs.has(key)) continue
    const other = pair.ratio < pair.needs && layers.some(l => l.box.left <= x && l.box.right >= x && l.box.top <= y &&
      l.box.bottom >= y && !l.node.contains(node) && !node.contains(l.node))
    if (!other) pairs.set(key, pair)
  }
  const weak = [...pairs.values()].filter(p => p.ratio < p.needs).sort((a, b) => a.ratio - b.ratio)
  if (weak.length) flag('weak-contrast', weak.length)
  const cream = tone.l > 0.9 && tone.l < 0.995 && tone.h > 25 && tone.h < 65 && tone.chroma > 0.012
  const clay = accents.some(c => c.h > 8 && c.h < 32 && c.s > 0.35 && c.l > 0.35 && c.l < 0.7)
  if (cream && (vogue.test(name) || (display?.serif && clay))) flag('cream-serif-clay', canvasColor)
  if (tone.l < 0.12 && accents.length && accents.length <= 3 && accents.some(c => c.s > 0.7)) flag('dark-single-neon', canvasColor)
  if (italicAccent) flag('italic-accent-word', italicAccent)
  if (headings > 2 && eyebrows / headings > 0.4) flag('eyebrow-habit', share(eyebrows, headings))
  if (controls > 3 && pills / controls > 0.8) flag('all-pills', share(pills, controls))
  if (twinRows > 1) flag('twin-card-rows', twinRows)
  if (boxes > 8 && radii.size && top(radii, 1)[0].share > 85 && top(radii, 1)[0].value > 6) flag('one-radius-boxes', top(radii, 1)[0].value)
  if (blurred > 2) flag('glass-panels', blurred)
  if (stripes > 1) flag('accent-stripes', stripes)
  if (arrows > 3) flag('arrow-suffixes', arrows)
  if (chars && mono / chars > 0.12 && !/mono/i.test(lead)) flag('mono-as-decoration', share(mono, chars))
  if (aligns.get('center') / (chars || 1) > 0.6) flag('mostly-centered', share(aligns.get('center'), chars))
  // Habits of assistant-built pages: every large line starts in one place, and a small quiz greets each visitor.
  const lines = spots.left + spots.center + spots.right + spots.other, most = Math.max(spots.left, spots.center, spots.right)
  if (vw > 1000 && lines > 4 && most / lines > 0.75) flag('one-heading-spot', share(most, lines))
  const early = [...document.querySelectorAll('[role=radiogroup],[role=tablist],input[type=range]')].concat(
    [...document.querySelectorAll('input[type=radio]')].filter((n, i, all) => all.filter(o => o.name === n.name).length > 2))
    .filter(n => n.getClientRects().length && n.getBoundingClientRect().top + scrollY < vh * 2)
  if (options.expressive && early.length) flag('early-picker', early.length)
  const body = inks.size ? hsl(top(inks, 1)[0].value.match(/\w\w/g).map(x => parseInt(x, 16))) : null
  if (options.expressive && tone.h > 10 && tone.h < 42 && tone.s > 0.6 && tone.l > 0.4 && tone.l < 0.75 &&
      body && body.l < 0.2 && body.chroma > 0.03 && body.h < 45) flag('habit-orange', canvasColor)
  // Small type beside a large picture or drawn lettering is a composition, not a lack of nerve.
  const pictured = seen.some(n => {
    if (!n.matches('svg,img,canvas,video')) return false
    const box = n.getBoundingClientRect()
    return box.width > vw * 0.25 && box.height > vh * 0.3 && box.top < vh * 0.7
  })
  if (options.expressive && !pictured && display && display.vw < 5 && vw > 1000) flag('timid-display', display.px)

  const src = Array.from(document.scripts).map(n => n.src).join(' ')
  const lib = {
    gsap: !!window.gsap || /gsap|ScrollTrigger/i.test(src), lenis: !!window.Lenis || root.classList.contains('lenis') || /lenis/i.test(src),
    three: !!window.__THREE__ || /three(\.module|\.min)?\.js/i.test(src), lottie: !!window.lottie || /lottie/i.test(src),
    rive: /rive/i.test(src), barba: !!window.barba, webflow: !!window.Webflow, framer: /framer/i.test(src)
  }
  return {
    viewport: [vw, vh], screens: round(root.scrollHeight / vh, 1), nodes: seen.length,
    type: {display, families: top(fonts), sizes: top(sizes, 8), centered: share(aligns.get('center') || 0, chars)},
    color: {canvas: canvasColor, fields: top(fields), inks: top(inks, 5), accents: accents.slice(0, 6).map(c => c.value),
            pairs: [...pairs.values()].sort((a, b) => a.ratio / a.needs - b.ratio / b.needs).slice(0, 6)},
    shape: {boxes, radii: top(radii, 4), controls, pills, shadows, blurred, gradients},
    layout: {headings, eyebrows, twinRows, sticky, spots},
    media: {images: document.images.length, videos: document.querySelectorAll('video').length,
            canvases: document.querySelectorAll('canvas').length, svgs: document.querySelectorAll('svg').length},
    motion: {looping, running: document.getAnimations ? document.getAnimations().length : null,
             libraries: Object.keys(lib).filter(key => lib[key])},
    signals
  }
}
