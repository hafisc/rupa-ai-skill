// Render a motion-starter project. Reads and writes only inside PROJECT, serves it on 127.0.0.1 while running.
//   node render-motion.mjs PROJECT photo 0.4 2.6        stills to out/photo
//   node render-motion.mjs PROJECT sheet [seconds]      one frame every N seconds on a page, out/sheet.jpg
//   node render-motion.mjs PROJECT cues                 cue list to cues.json
//   node render-motion.mjs PROJECT video [--fps 30] [--blur 8] [--workers 3] [--sound sound.wav] [--name film]
// Needs playwright in PROJECT (or NODE_PATH) and, for video, ffmpeg on PATH or in FFMPEG. CHROMIUM_PATH picks another browser.
import {execFileSync, spawn} from 'node:child_process'
import fs from 'node:fs'
import http from 'node:http'
import {createRequire} from 'node:module'
import path from 'node:path'

const [folder, mode, ...rest] = process.argv.slice(2)
const stop = message => { console.error(message); process.exit(1) }
if (!folder || !['photo', 'sheet', 'cues', 'video'].includes(mode)) stop('Usage: render-motion.mjs PROJECT photo|sheet|cues|video')
const root = fs.realpathSync(folder), out = path.join(root, 'out')
const option = (name, fallback) => { const i = rest.indexOf('--' + name); return i < 0 ? fallback : rest[i + 1] }
const count = (name, fallback, max) => {
  const n = Number(option(name, fallback))
  return Number.isInteger(n) && n > 0 && n <= max ? n : stop(`--${name} expects a whole number from 1 to ${max}`)
}
let chromium
try { ({chromium} = createRequire(path.join(root, 'package.json'))('playwright')) }
catch { stop('Install playwright in the project first: npm install playwright') }

const types = {html: 'text/html', js: 'text/javascript', mjs: 'text/javascript', css: 'text/css', json: 'application/json', svg: 'image/svg+xml',
  png: 'image/png', jpg: 'image/jpeg', webp: 'image/webp', woff2: 'font/woff2', mp4: 'video/mp4'}
const server = http.createServer((request, response) => {
  let file
  try { file = fs.realpathSync(path.join(root, decodeURIComponent(new URL(request.url, 'http://x').pathname))) } catch { file = '' }
  if (!file.startsWith(root + path.sep) || !fs.statSync(file).isFile()) return response.writeHead(404).end()
  response.writeHead(200, {'content-type': types[path.extname(file).slice(1)] || 'application/octet-stream'})
  fs.createReadStream(file).pipe(response)
})
await new Promise(done => server.listen(0, '127.0.0.1', done))
const address = `http://127.0.0.1:${server.address().port}/index.html`

async function open() {
  let browser
  for (const channel of [undefined, 'chrome', 'msedge']) {
    try { browser = await chromium.launch({channel, executablePath: process.env.CHROMIUM_PATH || undefined, args: ['--force-color-profile=srgb']}); break } catch (error) { if (channel === 'msedge') throw error }
  }
  const page = await browser.newPage()
  const trouble = []
  page.on('pageerror', error => trouble.push(error.message))
  page.on('response', reply => { if (reply.status() >= 400 && !reply.url().endsWith('favicon.ico')) trouble.push('missing ' + reply.url()) })
  await page.goto(address)
  const info = await page.evaluate(async () => { await window.ready; return {stage: window.STAGE, length: window.LENGTH, cues: window.cues || [], fast: window.fast || []} })
    .catch(error => stop('The scene did not start: ' + (trouble[0] || error.message)))
  if (!info.stage || !info.length || trouble.length) stop(trouble.join('\n') || 'scene.js must set window.STAGE and window.LENGTH')
  await page.setViewportSize(info.stage)
  const session = await page.context().newCDPSession(page)
  const shoot = async t => {
    await page.evaluate(t => { window.draw(t); return new Promise(r => requestAnimationFrame(() => r())) }, t)
    if (trouble.length) stop(`At ${t}s: ${trouble[0]}`)
    const shot = await session.send('Page.captureScreenshot', {format: 'jpeg', quality: 93, optimizeForSpeed: true})
    return Buffer.from(shot.data, 'base64')
  }
  return {browser, page, info, shoot}
}
const first = await open(), {info} = first
const inside = t => Math.min(info.length - 1e-6, Math.max(0, t))

if (mode === 'photo') {
  const times = rest.map(Number)
  if (!times.length || times.some(Number.isNaN)) stop('Give one or more times in seconds')
  fs.mkdirSync(path.join(out, 'photo'), {recursive: true})
  for (const t of times) fs.writeFileSync(path.join(out, 'photo', t.toFixed(2).padStart(6, '0') + '.jpg'), await first.shoot(inside(t)))
  console.log(times.length, 'stills in out/photo')
}
if (mode === 'cues') {
  fs.writeFileSync(path.join(root, 'cues.json'), JSON.stringify({length: info.length, cues: info.cues}, null, 1))
  console.log(info.cues.length, 'cues in cues.json')
}
if (mode === 'sheet') {
  const gap = Number(rest[0]) || .5, frames = []
  for (let t = 0; t < info.length; t += gap) frames.push({t, data: (await first.shoot(inside(t))).toString('base64')})
  const page = await first.browser.newPage({viewport: {width: 1600, height: 900}})
  const columns = info.stage.width > info.stage.height ? 4 : 8
  await page.setContent(`<style>body{margin:0;background:#fff;font:14px sans-serif;display:grid;align-content:start;grid-template-columns:repeat(${columns},1fr);gap:8px;padding:8px}img{width:100%;display:block}</style>` +
    frames.map(f => `<div>${f.t.toFixed(2)}s<img src="data:image/jpeg;base64,${f.data}"></div>`).join(''))
  await page.evaluate(() => Promise.all([...document.images].map(i => i.decode())))
  fs.mkdirSync(out, {recursive: true})
  await page.screenshot({path: path.join(out, 'sheet.jpg'), type: 'jpeg', quality: 85, fullPage: true})
  console.log(frames.length, 'frames in out/sheet.jpg')
}
if (mode === 'video') {
  const ffmpeg = process.env.FFMPEG || 'ffmpeg', fps = count('fps', 30, 120), blur = count('blur', 1, 32), workers = count('workers', 3, 8)
  const name = option('name', 'film'), sound = option('sound')
  if (!/^[\w-]+$/.test(name)) stop('--name uses letters, numbers, - and _')
  try { execFileSync(ffmpeg, ['-version'], {stdio: 'ignore'}) } catch { stop('ffmpeg not found. Put it on PATH or set FFMPEG to its full path') }
  if (sound && !fs.existsSync(path.resolve(root, sound))) stop('Sound file not found: ' + sound)
  const total = Math.round(info.length * fps), parts = Math.min(total, workers * 3), started = Date.now()
  const work = path.join(out, 'parts')
  fs.mkdirSync(work, {recursive: true})
  const range = i => [Math.round(i * total / parts), Math.round((i + 1) * total / parts)]
  const file = i => path.join(work, `${name}-${i}.mp4`)
  // Calm frames need fewer unique samples. Repeating them keeps the average correct.
  const samples = t => info.fast.some(([a, b]) => t >= a && t <= b) ? blur : Math.max(1, Math.ceil(blur / 4))
  let next = 0, finished = 0
  await Promise.all(Array.from({length: Math.min(workers, parts)}, async (_, w) => {
    const view = w ? await open() : first
    while (next < parts) {
      const i = next++, [from, to] = range(i)
      const average = blur > 1 ? `tmix=frames=${blur},select='eq(mod(n,${blur}),${blur - 1})',setpts=N/${fps}/TB,` : ''
      const encoder = spawn(ffmpeg, ['-v', 'error', '-y', '-f', 'image2pipe', '-c:v', 'mjpeg', '-framerate', String(fps * blur), '-i', '-', '-vf',
        average + 'scale=in_color_matrix=bt601:in_range=pc:out_color_matrix=bt709:out_range=tv,format=yuv420p', '-r', String(fps), '-c:v', 'libx264',
        '-preset', 'veryfast', '-crf', '14', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', file(i)], {stdio: ['pipe', 'inherit', 'inherit']})
      const closed = new Promise((ok, no) => encoder.on('close', code => code ? no(Error('ffmpeg stopped with ' + code)) : ok()))
      for (let f = from; f < to; f++) {
        const every = blur / Math.min(blur, samples(f / fps))
        let last = -1, image
        for (let s = 0; s < blur; s++) {
          const pick = Math.floor(s / every)
          // The shutter stays open for just over half a frame, like a film camera.
          if (pick !== last) { image = await view.shoot(inside((f + pick * every / blur * .55) / fps)); last = pick }
          if (!encoder.stdin.write(image)) await new Promise(r => encoder.stdin.once('drain', r))
        }
      }
      encoder.stdin.end()
      await closed
      console.log(`part ${++finished}/${parts}, ${Math.round((Date.now() - started) / 1000)}s`)
    }
    if (w) await view.browser.close()
  }))
  const list = path.join(work, `${name}.txt`), film = path.join(out, name + '.mp4')
  fs.writeFileSync(list, Array.from({length: parts}, (_, i) => `file '${name}-${i}.mp4'`).join('\n'))
  const audio = sound ? ['-i', path.resolve(root, sound), '-map', '0:v', '-map', '1:a', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000', '-c:a', 'aac', '-b:a', '192k', '-t', String(info.length)] : []
  execFileSync(ffmpeg, ['-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', list, ...audio, '-c:v', 'copy', '-movflags', '+faststart', film])
  console.log(`${total} frames, ${info.length}s, ${film}`)
}
await first.browser.close()
server.close()
