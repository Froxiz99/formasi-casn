const { chromium } = require('playwright');
const fs = require('fs');

(async () => {
  const browser = await chromium.launch();
  const ctx = await browser.newContext({
    locale: 'id-ID',
    timezoneId: 'Asia/Jakarta',
    userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36',
  });
  const page = await ctx.newPage();
  let best = null;
  const log = [];

  page.on('response', async (res) => {
    const type = res.headers()['content-type'] || '';
    log.push(res.status() + ' ' + type.split(';')[0] + ' ' + res.url().slice(0, 110));
    if (!type.includes('application/json')) return;
    try {
      const json = await res.json();
      if (Array.isArray(json.data) && (!best || json.data.length > best.data.length)) best = json;
    } catch {}
  });
  page.on('requestfailed', (r) => log.push('GAGAL ' + (r.failure() && r.failure().errorText) + ' ' + r.url().slice(0, 110)));

  try {
    const resp = await page.goto('https://sscasn.bkn.go.id/daftar-formasi/', { waitUntil: 'networkidle', timeout: 120000 });
    console.log('Status halaman:', resp && resp.status());
  } catch (e) {
    console.log('Gagal membuka halaman:', e.message);
  }
  await page.waitForTimeout(10000);

  console.log('Judul:', await page.title().catch(() => '-'));
  console.log('Isi:', (await page.innerText('body').catch(() => '')).replace(/\s+/g, ' ').slice(0, 300));
  console.log('--- Daftar respons (maks. 40) ---');
  console.log(log.slice(0, 40).join('\n'));

  await browser.close();
  if (!best) throw new Error('Data formasi tidak ditemukan');
  fs.writeFileSync('hasil.json', JSON.stringify(best));
  console.log('Tersimpan:', best.data.length, 'formasi');
})().catch((e) => { console.error(e); process.exit(1); });
