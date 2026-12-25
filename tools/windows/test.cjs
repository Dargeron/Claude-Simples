// node test.cjs <Simples.exe> <screenshot dir>: starts the real app, plays past the opening, uses the menus, quits, and
// starts again to see that the save is still there. Exits 1 if anything is wrong. Needs playwright.
const { _electron } = require('playwright'), path = require('node:path'), fs = require('node:fs'), os = require('node:os')
const exe = path.resolve(process.argv[2]), out = path.resolve(process.argv[3]); fs.mkdirSync(out, { recursive: true })
const args = ['--enable-unsafe-swiftshader', '--user-data-dir=' + fs.mkdtempSync(path.join(os.tmpdir(), 'simples-')), ...process.argv.slice(4)]
const errors = [], must = (ok, what) => { console.log(ok ? 'ok  ' : 'FAIL', what); if (!ok) process.exitCode = 1 }
const start = async () => {
  const app = await _electron.launch({ executablePath: exe, args, timeout: 60000 }), page = await app.firstWindow()
  page.on('pageerror', e => errors.push(e.message))
  // A small window: test machines have no graphics card.
  await app.evaluate(({ BrowserWindow }) => { const w = BrowserWindow.getAllWindows()[0]; w.setFullScreen(false); w.setSize(640, 400) })
  await page.waitForSelector('.title .btn', { timeout: 60000 })
  return { app, page }
}
const labels = (p, s) => p.$$eval(s, b => b.map(x => x.textContent))
const saved = p => p.evaluate(() => Object.keys(localStorage))
const press = (p, s) => p.evaluate(s => document.querySelector(s).click(), s)
const shot = (p, n) => p.screenshot({ path: path.join(out, n + '.png'), timeout: 30000 }).catch(e => console.log('no screenshot', n, e.message.split('\n')[0]))

;(async () => {
  let { app, page } = await start()
  must((await labels(page, '.title .btn')).join() === 'Begin,Quit', 'the title has Begin and Quit')
  await shot(page, 'title')
  await page.evaluate(() => { window.__SPEED = 6 })
  await press(page, '.title .btn')
  for (let i = 0; i < 60 && !await page.$('.sheet .fs'); i++) {
    await page.evaluate(() => document.querySelector('[aria-label="Settings (Esc)"]')?.click())
    await page.waitForTimeout(1000)
  }
  await shot(page, 'settings')
  must((await labels(page, '.sheet .btn')).includes('Quit'), 'Settings has Quit')
  const full = () => app.evaluate(({ BrowserWindow }) => BrowserWindow.getAllWindows()[0].isFullScreen())
  const before = await full(); await press(page, '.sheet .fs'); await page.waitForTimeout(2000)
  must(await full() !== before, '"Full screen" changes the window')
  must((await saved(page)).includes('simples.herbal'), 'the game saved')
  const closed = app.waitForEvent('close', { timeout: 20000 }); press(page, '.sheet .quit-app').catch(() => {}); await closed
  must(true, 'Quit closes the game')
  ;({ app, page } = await start())
  must((await saved(page)).includes('simples.herbal'), 'the save survives a restart')
  console.log('     title now:', (await labels(page, '.title .btn')).join(', '))
  await app.close()
  must(!errors.length, 'no script errors ' + errors.join(' | '))
})().catch(e => { console.log('FAIL', e.message); process.exit(1) })
