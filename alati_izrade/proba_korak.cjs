// Niz slika hoda po stepenicama sa strane, da se vidi gdje su stopala.   node alati_izrade/proba_korak.cjs
const {chromium} = require('playwright'), fs = require('fs'), path = require('path'), {spawn} = require('child_process'), KOREN = path.join(__dirname, '..'), IZ = path.join(KOREN, 'out/proba'), V = 8099, nv = '/usr/share/vulkan/icd.d/nvidia_icd.json';
(async () => {
  const srv = spawn('python3', ['posluzi.py', V], {cwd: KOREN}), env = {...process.env}; if (fs.existsSync(nv)) Object.assign(env, {__NV_PRIME_RENDER_OFFLOAD: '1', __GLX_VENDOR_LIBRARY_NAME: 'nvidia', VK_DRIVER_FILES: nv}); let b;
  try {
    b = await chromium.launch({executablePath: ['/usr/bin/google-chrome', '/usr/bin/chromium', '/usr/bin/chromium-browser'].find(fs.existsSync), env, args: ['--ignore-gpu-blocklist', '--use-angle=vulkan', '--enable-features=Vulkan']}); const p = await b.newPage({viewport: {width: 480, height: 480}}); p.on('pageerror', e => console.log('GRESKA', e.message));
    for (let i = 0; i < 40; i++) { try { await p.goto(`http://127.0.0.1:${V}/w/index.html?grad`); break } catch { await new Promise(r => setTimeout(r, 150)) } } await p.waitForFunction(() => window.spremno, null, {timeout: 90000}); await p.locator('#meni button', {hasText: 'Prošetaj'}).first().click(); await p.waitForFunction(() => W.rezim == 'slobodno');
    await p.evaluate(() => { document.getElementById('hud').style.display = 'none'; const {K} = IGRA; IGRA.kam.prati = h => { K.kamera(new K.THREE.Vector3(134.9, 1.1 + h.y0, h.z + .3), new K.THREE.Vector3(137.9, .75 + h.y0, h.z), 40, 3); K.post.ap.value = 0; return 3 } });
    for (const [ime, x, z, cz] of [['gore', 137.95, 55.6, 51], ['dole', 137.95, 52.2, 57]]) {
      await p.evaluate(async ([x, z, cz]) => { const j = IGRA.ja(); j.staniNa(x, z, cz < z ? Math.PI : 0, 'ulaz_a'); W.soba = 'ulaz_a'; W.rez = 1; j.h.y0 = cz < z ? 0 : 1.85; for (let i = 0; i < 6; i++) IGRA.korak(1 / 30) }, [x, z, cz]);
      for (let i = 0; i < 12; i++) { await p.evaluate(async ([cz, n]) => { const j = IGRA.ja(); if (!n) dispatchEvent(new KeyboardEvent('keydown', {code: 'KeyW'})); IGRA.kam.yaw = cz < 53 ? Math.PI : 0; for (let i = 0; i < (n ? 5 : 26); i++) { j.h.y0 = (IGRA.LIK[j.ime].gdje('pelvis')?.y || .9) - .85; IGRA.korak(1 / 30) } }, [cz, i]); await p.screenshot({path: path.join(IZ, `korak_${ime}_${String(i).padStart(2, '0')}.jpg`), type: 'jpeg', quality: 85}) }
      await p.evaluate(() => { dispatchEvent(new KeyboardEvent('keyup', {code: 'KeyW'})); for (let i = 0; i < 20; i++) IGRA.korak(1 / 30) }); }
  } finally { await b?.close(); srv.kill() }
})();
