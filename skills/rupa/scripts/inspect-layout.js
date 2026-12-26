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
  const root = document.documentElement
  return { width: root.clientWidth, overflow: Math.max(0, root.scrollWidth - root.clientWidth), issues }
}
