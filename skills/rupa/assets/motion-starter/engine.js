// Small helpers for films where every frame is a pure function of time.
// draw(t) must give the same picture for the same t, in any order.
const Motion = (() => {
  const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x))
  const lerp = (a, b, x) => a + (b - a) * x
  // Progress from 0 to 1 of a move that starts at `from` and lasts `length` seconds.
  const part = (t, from, length) => clamp((t - from) / length)
  const ease = {
    out: x => 1 - (1 - x) ** 4,
    snap: x => x >= 1 ? 1 : 1 - 2 ** (-10 * x), // fast start, long settle: words and small parts
    inOut: x => x < .5 ? 8 * x ** 4 : 1 - (-2 * x + 2) ** 4 / 2, // travel and camera
    soft: x => x < .5 ? 2 * x * x : 1 - (-2 * x + 2) ** 2 / 2, // drifting
    in: x => x ** 3, // leaving
    spring: (x, k = 1.6) => x <= 0 ? 0 : x >= 1 ? 1 : 1 + (k + 1) * (x - 1) ** 3 + k * (x - 1) ** 2,
    pulse: x => Math.sin(Math.PI * clamp(x)) // there and back: presses
  }
  // keys(t, [[time, value], [time, value, easing used to reach it], ...])
  const keys = (t, list) => {
    if (t <= list[0][0]) return list[0][1]
    for (let i = 1; i < list.length; i++) {
      const [end, value, curve = ease.inOut] = list[i], [start, before] = list[i - 1]
      if (t < end) return lerp(before, value, curve((t - start) / (end - start)))
    }
    return list.at(-1)[1]
  }
  // Repeatable randomness. Math.random() would change the film on every render.
  const seeded = (i, salt = 1) => { const x = Math.sin(i * 127.1 + salt * 311.7) * 43758.5453; return x - Math.floor(x) }
  const css = (node, values) => { for (const key in values) node.style[key] = values[key] }
  const show = (node, on) => { node.style.display = on ? '' : 'none'; return on }

  // Words that climb in one after another and leave faster than they came.
  // Mark a word for emphasis with a leading *. Style it through the `em` element.
  const words = (node, lines, t, from, to, {gap = .09, rise = 110, step = 26, slide = 46, tilt = 5, blur = 16} = {}) => {
    if (!show(node, t >= from && t <= to + .45)) return false
    const id = lines.join('\n')
    if (node.dataset.words !== id) {
      node.dataset.words = id
      node.replaceChildren(...lines.map(line => {
        const row = document.createElement('div')
        row.append(...line.split(/(?<= )/).map(word => {
          const box = document.createElement('span')
          css(box, {display: 'inline-block', whiteSpace: 'pre'})
          const strong = word.startsWith('*')
          const target = strong ? box.appendChild(document.createElement('em')) : box
          target.textContent = strong ? word.slice(1) : word
          return box
        }))
        return row
      }))
    }
    node.querySelectorAll('span').forEach((box, i) => {
      const start = from + i * gap, enter = ease.snap(part(t, start, .75)), leave = ease.in(part(t, to + i * .03, .32))
      const soft = (1 - part(t, start, .32)) * blur + leave * blur
      css(box, {
        transform: `translate(${(1 - enter) * slide}px, ${(1 - enter) * (rise + i * step) - leave * 90}px) rotate(${(1 - enter) * tilt}deg)`,
        opacity: part(t, start, .2) * (1 - leave), filter: soft > .2 ? `blur(${soft}px)` : 'none'
      })
    })
    return true
  }
  return {clamp, lerp, part, ease, keys, seeded, css, show, words}
})()
