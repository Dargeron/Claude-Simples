// The Windows wrapper: one full-screen window, no menus, the game served from its own folder.
const { app, BrowserWindow, protocol, net, ipcMain } = require('electron')
const path = require('node:path'), fs = require('node:fs'), { pathToFileURL } = require('node:url')

app.commandLine.appendSwitch('force_high_performance_gpu')
app.commandLine.appendSwitch('autoplay-policy', 'no-user-gesture-required')
// "standard" gives the game a stable origin, so its save (localStorage) is kept between runs.
protocol.registerSchemesAsPrivileged([{ scheme: 'simples', privileges: { standard: true, secure: true, supportFetchAPI: true, stream: true } }])

if (!app.requestSingleInstanceLock()) app.quit()
else app.whenReady().then(() => {
  const root = path.join(__dirname, 'game')
  protocol.handle('simples', q => {
    const p = path.normalize(path.join(root, decodeURIComponent(new URL(q.url).pathname)))
    if (p !== root + path.sep && !p.startsWith(root + path.sep)) return new Response('', { status: 403 })
    return net.fetch(pathToFileURL(p.endsWith(path.sep) ? p + 'index.html' : p).toString())
  })
  const w = new BrowserWindow({ width: 1600, height: 900, fullscreen: true, backgroundColor: '#000000', autoHideMenuBar: true, title: 'Simples', icon: path.join(__dirname, 'icon.png'), webPreferences: { preload: path.join(__dirname, 'preload.cjs') } })
  w.removeMenu()
  ipcMain.on('quit', () => app.quit())
  ipcMain.on('fullscreen', () => w.setFullScreen(!w.isFullScreen()))
  w.webContents.on('before-input-event', (e, i) => {
    if (i.type === 'keyDown' && (i.key === 'F11' || (i.alt && i.key === 'Enter'))) { w.setFullScreen(!w.isFullScreen()); e.preventDefault() }
  })
  if (process.env.SIMPLES_LOG) w.webContents.on('console-message', e => fs.appendFileSync(process.env.SIMPLES_LOG, (e.message || '') + '\n'))
  w.loadURL('simples://game/index.html')
})
app.on('window-all-closed', () => app.quit())
