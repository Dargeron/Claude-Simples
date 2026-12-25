#!/usr/bin/env python3
"""Pack web/ into one HTML file that plays by double-clicking it.

Browsers refuse to load a page's own files from disk (file://), so everything the
game fetches is embedded and served by a small stand-in for fetch() and <img src>.

    python3 tools/web_single.py web build/Simples.html
"""
import base64, json, mimetypes, pathlib, re, sys

src, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
b64 = lambda p: base64.b64encode(p.read_bytes()).decode()
TYPES = {'.glb': 'model/gltf-binary', '.bin': 'application/octet-stream', '.webp': 'image/webp',
         '.mp3': 'audio/mpeg', '.json': 'application/json', '.ttf': 'font/ttf'}
kind = lambda p: TYPES.get(p.suffix) or mimetypes.guess_type(p.name)[0] or 'application/octet-stream'

files = {p.relative_to(src).as_posix(): [kind(p), b64(p)]
         for d in ('props', 'sets', 'snd') for p in sorted((src / d).rglob('*')) if p.is_file()}
css = re.sub(r'url\((fonts/[^)]+)\)', lambda m: f'url(data:font/ttf;base64,{b64(src / m[1])})',
             (src / 'style.css').read_text())
js = (src / 'game.js').read_text().replace('</script', '<\\/script')

shim = '''(() => {
  const F = JSON.parse(document.getElementById('files').textContent);
  const find = u => { const m = /(?:^|\\/)((?:props|sets|snd)\\/[^?#]+)/.exec(String(u)); return m && F[m[1]]; };
  const real = window.fetch.bind(window);
  window.fetch = (r, o) => {
    const f = find(r && r.url || r);
    if (!f) return real(r, o);
    const s = atob(f[1]), a = new Uint8Array(s.length);
    for (let i = 0; i < s.length; i++) a[i] = s.charCodeAt(i);
    return Promise.resolve(new Response(a, { status: 200, headers: { 'Content-Type': f[0] } }));
  };
  const d = Object.getOwnPropertyDescriptor(HTMLImageElement.prototype, 'src');
  Object.defineProperty(HTMLImageElement.prototype, 'src', { ...d, set(u) {
    const f = find(u); d.set.call(this, f ? `data:${f[0]};base64,${f[1]}` : u); } });
})();'''

html = (src / 'index.html').read_text()
def swap(old, new):
    global html
    assert html.count(old) == 1, f'web/index.html changed: expected one {old}'
    html = html.replace(old, new)
swap('<link rel="stylesheet" href="style.css">', f'<style>{css}</style>')
swap('<script src="game.js"></script>',
     f'<script type="application/json" id="files">{json.dumps(files)}</script>'
     f'<script>{shim}</script><script>{js}</script>')
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(html)
print(out, f'{out.stat().st_size / 1e6:.1f} MB, {len(files)} files inside')
