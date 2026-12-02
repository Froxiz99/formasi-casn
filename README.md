# Website Formasi CPNS 2026 (update otomatis)

Tiap hari pukul 05.00 WIB, GitHub mencoba mengambil data terbaru dari SSCASN, membangun ulang halaman, dan GitHub Pages menampilkannya.
Jika server SSCASN menolak koneksi dari GitHub, workflow otomatis memakai `hasil.json.gz` yang terakhir kamu unggah (lihat peringatan kuning di tab Actions).

## Fitur Peluangku
Pilih program studi ijazahmu di kotak **Peluangku**. Daftar, statistik, dan kolom **Indeks** hanya memuat formasi yang menerima prodimu.
Indeks 0-100 adalah peringkat persentil dari *kuota dibagi jumlah prodi yang diterima* di antara formasi yang cocok.
Ini indeks struktural, bukan peluang lolos, karena data jumlah pelamar belum tersedia di data yang diambil.
Pilihan prodi, usia, dan provinsi diingat di peramban masing-masing.

## Data pelamar BKN (data/pelamar.csv)
BKN merilis jumlah pelamar dan submit per instansi secara berkala (mis. lewat Instagram resmi). Salin angkanya ke `data/pelamar.csv`
dengan kolom `waktu,instansi,pelamar,submit` (waktu format `2026-12-01 09:49`, nama instansi sama dengan di tabel formasi).
Tambahkan baris baru tiap rilis; yang dipakai adalah baris dengan waktu terbaru per instansi. Lalu jalankan `python build.py`
(atau unggah file ke GitHub, lalu jalankan workflow). Di kotak Peluangku, pilih apakah tekanan dihitung dari pelamar, submit, atau diabaikan.
Cek ulang angka sebelum menyalin: total submit di rilis 1 Desember 2026 tidak sama dengan jumlah baris-barisnya.

## Riwayat
Setiap data berubah, `build.py` menambah satu baris (waktu, jumlah formasi, kuota) ke `data/riwayat.csv`.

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
python build.py        # membuat docs/index.html (tambahkan --paksa jika hanya template.html yang berubah)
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
