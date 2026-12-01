const fs = require('fs');

(async () => {
  const res = await fetch('https://api-rekrutmen.bkn.go.id/portal/api/spf', {
    headers: {
      'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36',
      Accept: 'application/json',
    },
    signal: AbortSignal.timeout(180000),
  });
  console.log('Status:', res.status, res.headers.get('content-type'));
  const text = await res.text();
  let json;
  try { json = JSON.parse(text); } catch { console.log('Bukan JSON:', text.slice(0, 300)); process.exit(1); }
  if (!Array.isArray(json.data) || json.data.length === 0) { console.log('Data kosong:', text.slice(0, 300)); process.exit(1); }
  fs.writeFileSync('hasil.json', text);
  console.log('Tersimpan:', json.data.length, 'formasi');
})().catch((e) => { console.error('Gagal:', e.message, e.cause ? (e.cause.code || e.cause.message) : ''); process.exit(1); });
