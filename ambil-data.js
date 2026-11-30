// Membuka halaman SSCASN dan menyimpan data formasi (respons JSON terbesar) ke hasil.json
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  let best = null;
  page.on('response', async (res) => {
    if (!(res.headers()['content-type'] || '').includes('application/json')) return;
    try {
      const json = await res.json();
      if (Array.isArray(json.data) && (!best || json.data.length > best.data.length)) best = json;
    } catch {}
  });
  await page.goto('https://sscasn.bkn.go.id/daftar-formasi/', { waitUntil: 'networkidle', timeout: 120000 });
  await browser.close();
  if (!best) throw new Error('Data formasi tidak ditemukan');
  fs.writeFileSync('hasil.json', JSON.stringify(best));
  console.log('Tersimpan:', best.data.length, 'formasi');
})().catch((e) => { console.error(e); process.exit(1); });
