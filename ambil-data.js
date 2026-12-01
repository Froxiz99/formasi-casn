const fs = require('fs');
const URL = 'https://api-rekrutmen.bkn.go.id/portal/api/spf';
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

async function coba() {
  const res = await fetch(URL, {
    headers: {
      'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36',
      Accept: 'application/json',
    },
    signal: AbortSignal.timeout(180000),
  });
  const text = await res.text();
  console.log('Status:', res.status, '| ukuran:', Math.round(text.length / 1024), 'KB');
  if (!res.ok) throw new Error('HTTP ' + res.status + ' ' + text.slice(0, 120).replace(/\s+/g, ' '));
  const json = JSON.parse(text);
  if (!Array.isArray(json.data) || json.data.length === 0) throw new Error('Data kosong');
  return { text, n: json.data.length };
}

(async () => {
  const MAKS = 8;
  for (let i = 1; i <= MAKS; i++) {
    try {
      console.log('Percobaan', i, 'dari', MAKS);
      const { text, n } = await coba();
      fs.writeFileSync('hasil.json', text);
      console.log('Tersimpan:', n, 'formasi');
      return;
    } catch (e) {
      console.log('Gagal:', e.message, e.cause ? (e.cause.code || e.cause.message) : '');
      if (i < MAKS) await sleep(Math.min(15000 * i, 90000));
    }
  }
  console.log('Menyerah setelah', MAKS, 'percobaan');
  process.exit(1);
})();
