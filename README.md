# Website Formasi CPNS 2026 (update otomatis)

Tiap hari, GitHub mengambil data terbaru dari SSCASN, membangun ulang halaman, dan GitHub Pages menampilkannya.

## Pemasangan (sekali saja)
1. Buat akun di https://github.com, lalu buat repositori baru (mis. `formasi-casn`), **Public**.
2. Unggah **seluruh isi folder ini** ke repositori. Pastikan folder tersembunyi `.github` ikut terunggah
   (di halaman repositori: Add file > Upload files, seret semua isi folder).
3. Buka **Settings > Pages**. Pada *Build and deployment*, pilih **Deploy from a branch**,
   lalu branch `main` dan folder `/docs`. Simpan.
4. Buka tab **Actions**. Jika diminta, klik tombol untuk mengaktifkan workflow.
   Pilih **Perbarui data formasi** lalu klik **Run workflow** untuk menjalankan pertama kali (sekitar 2-3 menit).
5. Setelah selesai, websitemu ada di `https://NAMAKAMU.github.io/formasi-casn/`.

Setelah itu workflow berjalan sendiri tiap hari pukul 05.00 WIB. Kalau data tidak berubah, tidak ada yang diperbarui.

## Menjalankan di komputer sendiri
```
npm install
npx playwright install chromium
node ambil-data.js     # menyimpan hasil.json
python build.py        # membuat docs/index.html
```
`build.py` mencetak ringkasan perubahan, mis. `Formasi: 6403 -> 6500 | Kuota: 90281 -> 91000`.

## Pengaturan
- Event yang ditampilkan: ubah `EVENT` di bagian atas `build.py`.
- Provinsi yang masih "Tidak teridentifikasi": tambahkan baris di `EXTRA` pada `build.py`
  (nama potongan unit kerja -> provinsi).
- Tampilan: ubah `template.html`.

## Jika ada masalah
- **Workflow gagal di langkah `ambil-data.js`**: server SSCASN bisa saja memblokir server GitHub (luar negeri),
  atau struktur halamannya berubah. Jalankan dua perintah di komputer sendiri, lalu unggah `docs/index.html` ke repositori.
- **Halaman tidak muncul**: periksa Settings > Pages (branch `main`, folder `/docs`).
- Situs ini tidak resmi. Jangan menjalankan pengambilan data lebih sering dari sekali sehari.
