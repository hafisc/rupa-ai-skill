() => {
  // Evaluate once per state in an authorized test page. Return structural hints only.
  const issues = []
  const ids = new Set()
  const path = node => {
    const parts = []
    for (let el = node; el && el.parentElement; el = el.parentElement) {
      const index = Array.prototype.indexOf.call(el.parentElement.children, el) + 1
      parts.unshift(el.localName + ':nth-child(' + index + ')')
    }
    return parts.join(' > ')
  }
  const flag = (node, code) => issues.push({ code, selector: path(node) })
  const text = value => Boolean(value && value.trim())
  const named = el =>
    text(el.getAttribute('aria-label')) || text(el.title) ||
    (el.getAttribute('aria-labelledby') || '').split(/\s+/).some(id =>
      id && text(document.getElementById(id)?.textContent)) ||
    Array.from(el.labels || []).some(label => text(label.textContent)) ||
    text(el.innerText) || text(el.querySelector('img[alt]')?.alt) ||
    el.matches('input[type=submit],input[type=reset],input[type=button]')
  for (const node of document.querySelectorAll('[id]')) {
    if (node.id && ids.has(node.id)) flag(node, 'duplicate-id')
    ids.add(node.id)
  }
  const controls = 'button,a[href],input,select,textarea,[role=button]'
  for (const node of document.querySelectorAll('img,' + controls)) {
    const rect = node.getBoundingClientRect()
    const style = getComputedStyle(node)
    if (!rect.width || !rect.height || style.visibility !== 'visible') continue
    if (node.localName === 'img') {
      if (node.complete && !node.naturalWidth) flag(node, 'broken-image')
      if (!node.hasAttribute('alt')) flag(node, 'missing-alt')
      continue
    }
    if (!named(node)) flag(node, 'name-review')
    const targets = [node, ...Array.from(node.labels || [])]
    if (!targets.some(target => {
      const box = target.getBoundingClientRect()
      return box.width >= 24 && box.height >= 24
    })) flag(node, 'small-target')
    if (node.matches('button,a,[role=button]') &&
        ((/hidden|clip/.test(style.overflowX) && node.scrollWidth > node.clientWidth + 1) ||
         (/hidden|clip/.test(style.overflowY) && node.scrollHeight > node.clientHeight + 1))) {
      flag(node, 'clipped-control')
    }
  }
  // Before scrolling, a fixed or sticky bar must not sit on the main heading.
  const barred = el => {
    for (; el; el = el.parentElement) if (/fixed|sticky/.test(getComputedStyle(el).position)) return true
    return false
  }
  for (const node of scrollY ? [] : document.querySelectorAll('h1')) {
    const range = document.createRange()
    range.selectNodeContents(node)
    if (Array.from(range.getClientRects()).some(r => [0.1, 0.5, 0.9].some(x => [0.3, 0.7].some(y => {
      const hit = document.elementFromPoint(r.left + r.width * x, r.top + r.height * y)
      return hit && !node.contains(hit) && !hit.contains(node) && barred(hit)
    })))) flag(node, 'covered-heading')
  }
  // The hidden attribute loses to any display rule, so a control that should be absent stays on screen.
  for (const node of document.querySelectorAll('[hidden]:not([hidden="until-found"])')) {
    if (node.getClientRects().length && !node.parentElement.closest('[hidden]')) flag(node, 'hidden-but-shown')
  }
  // Large letters, tails included, must not land on other words. Tight line height is the usual cause.
  const loose = el => { for (; el; el = el.parentElement) { const s = getComputedStyle(el); if (/fixed|sticky/.test(s.position) || Number(s.opacity) < 0.1) return true } return false }
  const words = Array.from(document.body?.querySelectorAll('*') || []).slice(0, 4000).map(el => {
    const box = el.getBoundingClientRect(), own = Array.from(el.childNodes).filter(n => n.nodeType === 3 && text(n.data))
    if (!own.length || box.width < 2 || box.height < 2 || el.closest('svg,select,option') || getComputedStyle(el).visibility !== 'visible' || loose(el)) return null
    const lines = own.flatMap(n => { const r = document.createRange(); r.selectNodeContents(n); return Array.from(r.getClientRects()) })
    return { el, own, lines, size: parseFloat(getComputedStyle(el).fontSize) }
  }).filter(Boolean)
  const pen = document.createElement('canvas').getContext('2d')
  const meets = (a, b) => a.left < b.right - 1 && a.right > b.left + 1 && a.top < b.bottom - 1 && a.bottom > b.top + 1
  for (const big of words.filter(w => w.size >= 28)) {
    // The middle of each line is where letters without tails live.
    const near = words.filter(w => w !== big && !w.el.contains(big.el) && !big.el.contains(w.el)).map(w => ({ el: w.el, cores: w.lines.map(r => (
      { left: r.left, right: r.right, top: r.top + r.height * 0.3, bottom: r.bottom - r.height * 0.28 })).filter(c => big.lines.some(l => meets(l, c))) })).filter(w => w.cores.length)
    if (!near.length) continue
    const style = getComputedStyle(big.el), marks = []
    pen.font = `${style.fontStyle} ${style.fontWeight} ${style.fontSize} ${style.fontFamily}`
    for (const node of big.own) for (let i = 0; i < Math.min(node.length, 200); i++) {
      if (!text(node.data[i])) continue
      const range = document.createRange()
      range.setStart(node, i)
      range.setEnd(node, i + 1)
      const box = range.getBoundingClientRect(), ink = pen.measureText(style.textTransform === 'uppercase' ? node.data[i].toUpperCase() : node.data[i])
      const base = box.bottom - ink.fontBoundingBoxDescent
      marks.push({ left: box.left, right: box.right, top: base - ink.actualBoundingBoxAscent, bottom: base + ink.actualBoundingBoxDescent })
    }
    for (const { el, cores } of near) if (cores.some(core => marks.some(mark => meets(mark, core))) && !issues.some(i => i.code === 'overlapping-text' && i.selector === path(el))) flag(el, 'overlapping-text')
  }
  const root = document.documentElement
  return { width: root.clientWidth, overflow: Math.max(0, root.scrollWidth - root.clientWidth), issues }
}
