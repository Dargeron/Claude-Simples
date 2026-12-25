// Makes the game's own menus fit a Windows game: a way to quit, and "Full screen" acting on the real window.
const { ipcRenderer } = require('electron')

const quitButton = () => {
  const b = document.createElement('button')
  b.className = 'btn alt quit-app'; b.textContent = 'Quit'
  return b
}
const fit = () => {
  const begin = document.querySelector('#ui .title .btn')
  if (begin && !document.querySelector('.title .quit-app')) begin.parentElement.append(quitButton())
  const fs = document.querySelector('#ui .sheet .btn.fs')
  if (fs && !fs.parentElement.querySelector('.quit-app')) fs.after(quitButton())
}
window.addEventListener('DOMContentLoaded', () => {
  fit()
  new MutationObserver(fit).observe(document.body, { childList: true, subtree: true })
})
// Capture, so the page's own full-screen handler doesn't run as well.
window.addEventListener('click', e => {
  const b = e.target.closest?.('.btn.fs, .btn.quit-app')
  if (!b) return
  e.stopImmediatePropagation(); e.preventDefault(); b.blur()
  ipcRenderer.send(b.classList.contains('fs') ? 'fullscreen' : 'quit')
}, true)
