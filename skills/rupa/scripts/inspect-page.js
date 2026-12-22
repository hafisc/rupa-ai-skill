(options = {}) => {
  // Read only the active light DOM. No requests, writes, storage or content in output.
  const findings = []
  const flag = (area, code, index = null) => findings.push({area, code, index})
  const all = selector => Array.from(document.querySelectorAll(selector))
  const content = selector => document.querySelector(selector)?.content?.trim()
  const root = document.documentElement
  const width = root.clientWidth
  const forward = new Set(all('[id]').map(node => node.id))
  if (!root.lang.trim()) flag('accessibility', 'missing-lang')
  if (!document.title.trim()) flag('accessibility', 'missing-title')
  if (!document.querySelector('main,[role="main"]')) flag('accessibility', 'main-review')
  let level = 0
  all('h1,h2,h3,h4,h5,h6').forEach((node, i) => {
    const next = Number(node.tagName[1])
    if (next > level + 1) flag('accessibility', 'heading-order', i)
    level = next
  })
  all('[aria-controls],[aria-describedby],[aria-labelledby]').forEach((node, i) => {
    for (const name of ['aria-controls','aria-describedby','aria-labelledby']) {
      const ids = node.getAttribute(name)?.trim().split(/\s+/)
      if (ids?.some(id => !forward.has(id))) flag('accessibility', 'missing-' + name, i)
    }
  })
  if (!content('meta[name="viewport"]')) flag('responsive', 'viewport-review')
  if (root.scrollWidth > width + 1) flag('responsive', 'page-overflow')
  if (options.publicPage === true) {
    if (all('h1').length !== 1) flag('seo', 'h1-review')
    if (!content('meta[name="description"]')) flag('seo', 'description-review')
    if (!document.querySelector('link[rel~="canonical"]')?.getAttribute('href')?.trim())
      flag('seo', 'canonical-review')
    if (/noindex|none/i.test(content('meta[name="robots"]') || '')) flag('seo', 'indexing-review')
  }
  all('a[href]').forEach((node, i) => {
    const href = node.getAttribute('href').trim()
    if (!href || href === '#') return flag('links', 'empty-target', i)
    try {
      const url = new URL(href, document.baseURI)
      if (url.protocol === 'javascript:') flag('links', 'script-target', i)
      if (url.hash && url.href.split('#')[0] === location.href.split('#')[0] &&
          !forward.has(decodeURIComponent(url.hash.slice(1)))) flag('links', 'fragment-review', i)
    } catch { flag('links', 'invalid-target', i) }
  })
  all('img').forEach((node, i) => {
    if (!node.hasAttribute('alt')) flag('assets', 'missing-alt', i)
    if (node.complete && !node.naturalWidth) flag('assets', 'unavailable', i)
    if (!node.hasAttribute('width') || !node.hasAttribute('height'))
      flag('assets', 'space-reservation-review', i)
    const box = node.getBoundingClientRect()
    if (box.width && node.naturalWidth > 2.5 * box.width * devicePixelRatio)
      flag('performance', 'image-size-review', i)
  })
  const styles = getComputedStyle(root)
  for (const [i, token] of (options.tokens || []).entries()) {
    if (!/^--[a-zA-Z0-9_-]+$/.test(token) || !styles.getPropertyValue(token).trim())
      flag('tokens', 'unresolved-root-token', i)
  }
  const resources = performance.getEntriesByType('resource')
  const bytes = resources.reduce((n, entry) => n + (entry.transferSize || 0), 0)
  if (Number.isFinite(options.byteBudget) && bytes > options.byteBudget)
    flag('performance', 'known-transfers-over-budget')
  return {width, findings, resources: resources.length, knownTransferBytes: bytes}
}
