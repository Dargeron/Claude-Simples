const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const [dir, ...names] = process.argv.slice(2);
  const css = fs.readFileSync(dir + '/fonts/all.css', 'utf8');
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1600, height: 1600 } });
  for (const n of names) {
    const svg = fs.readFileSync(`${dir}/out/${n}.svg`, 'utf8');
    const size = svg.match(/<svg[^>]*width="(\d+)" height="(\d+)"/);   // each drawing sets its own page size
    await p.setViewportSize({ width: +size[1], height: +size[2] });
    fs.writeFileSync(`${dir}/page.html`, `<!doctype html><html><head><style>${css} html,body{margin:0}</style></head><body>${svg}</body></html>`);
    await p.goto('file://' + dir + '/page.html');
    await p.evaluate(() => document.fonts.ready);
    await p.waitForTimeout(300);
    await p.screenshot({ path: `${dir}/out/${n}.png` });
    console.log('shot', n);
  }
  await b.close();
})();
