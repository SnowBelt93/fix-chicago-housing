// Loads the real housing simulator in headless Chromium and runs every scenario in methods_scen.js through its own code,
// writing tools/housing/methods_model.json for methods.py. The page's script is an IIFE, so the route below adds one
// line, window.__ev, that evaluates code inside it, and turns three constants into vars so the sensitivity runs can change them.
// Needs: a local server for the repo on :8765 (any static server works), and deck.gl's bundle from npm
// (npm pack deck.gl@9.3.11 && tar xzf deck.gl-9.3.11.tgz; set DECK to the extracted package/dist.min.js).
// Run: DECK=/path/to/dist.min.js node tools/housing/methods_run.cjs
const {chromium} = require(process.env.PW || 'playwright'); const fs = require('fs');
const path = require('path'), HERE = __dirname, ROOT = path.resolve(HERE, '../..'), DECK = process.env.DECK;
(async () => {
  const b = await chromium.launch({args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader']});
  const c = await b.newContext({viewport: {width: 1200, height: 800}}); const p = await c.newPage();
  p.on('pageerror', e => console.log('ERR', e.message));
  await p.route('https://unpkg.com/deck.gl@9.3.11/dist.min.js', r => r.fulfill({contentType: 'application/javascript', body: fs.readFileSync(DECK, 'utf8')}));
  await p.route(/fonts\.(googleapis|gstatic)|maplibre|openfreemap|cloudflareinsights/, r => r.fulfill({status: 200, body: ''}));
  await p.route('http://localhost:8765/housing/?qa=1', async r => {
    let h = fs.readFileSync(ROOT + '/housing/index.html', 'utf8');
    for (const k of ['UPZONE_LIFT', 'VAC_EASE', 'lotOf']) h = h.replace('const ' + k + ' =', 'var ' + k + ' =');
    h = h.replace('if (/[?&]qa/.test(location.search)) window.__fch', 'window.__ev = (c) => eval(c); if (/[?&]qa/.test(location.search)) window.__fch');
    r.fulfill({contentType: 'text/html', body: h});
  });
  await p.goto('http://localhost:8765/housing/?qa=1');
  await p.waitForFunction(() => window.__ev && window.__ev('dataReady'), null, {timeout: 600000, polling: 2000});
  console.log('ready');
  if (process.env.CHECKS){   // the extra checks only (methods_checks.js)
    const ck = await p.evaluate(code => window.__ev(code), fs.readFileSync(HERE + '/methods_checks.js', 'utf8'));
    fs.writeFileSync(HERE + '/methods_checks.json', JSON.stringify(ck)); console.log(JSON.stringify(ck)); await b.close(); return;
  }
  const out = await p.evaluate(code => window.__ev(code), fs.readFileSync(HERE + '/methods_scen.js', 'utf8'));
  out.date = new Date().toISOString().slice(0, 10); fs.writeFileSync(HERE + '/methods_model.json', JSON.stringify(out, null, 0));
  console.log('done');
  await b.close();
})();
