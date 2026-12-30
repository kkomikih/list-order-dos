# List Order DOS · 1.1.0

Dari foto belanja dapur ke Excel dua tab. Agen membaca sumber dan menilai koreksi. Program lokal membuat workbook dari JSON, memeriksa tipe sel dan membatasi kiriman awal agar tidak melebihi total. Program tidak mengenali tulisan tangan sendiri.

## Mulai

1. Buka salinan repo. Jika menerima Git bundle, jalankan `git clone list-order-dos.bundle dos` lalu masuk ke direktori dos. Jika menerima tar.gz, ekstrak dan buka direktori list-order-dos-repo.
2. Untuk host Agent Skills, impor direktori **list-order-dos** utuh melalui mekanisme host. Untuk project rules atau instruksi repo gunakan “Untuk pesanan DOS, baca list-order-dos/SKILL.md dan ikuti tautan relatifnya sebelum memproses sumber.” Untuk chat, lampirkan atau tempel [instruksi utama](list-order-dos/SKILL.md) bersama sumber. Dokumen utama juga bisa digunakan sendiri untuk membuat TSV. Gunakan data privat hanya pada host yang diizinkan.
3. Coba “Buat List Order DOS dari foto ini. Periksa kiriman awal dan beri tahu angka yang masih meragukan.” Untuk revisi lampirkan file acuan dan jelaskan koreksinya.

### Uji lokal

Dari akar repo gunakan lingkungan virtual Python 3.10+ aktif. Tidak perlu kredensial untuk ekspor. Instalasi pustaka memerlukan jaringan atau cache lokal.

~~~sh
python -m pip install -r requirements.txt PyYAML==6.0.3
python -m unittest discover -s tests -v
python list-order-dos/scripts/order.py examples/demo.json hasil
~~~

Demo harus menghasilkan 6 baris utama dan 2 kiriman. Gunakan nama folder baru untuk setiap percobaan. PyYAML hanya untuk tes. Lihat [kontrak JSON](list-order-dos/references/cli.md), [rubrik dan pemulihan](list-order-dos/references/quality.md), [contoh](examples/demo.json), [analisis dan pengujian](docs/report.md), [referensi](docs/sources.md) serta [riwayat](CHANGELOG.md). Direktori agents menyimpan metadata tampilan opsional, scripts berisi eksportir, tests memeriksa kontrak dan .github/workflows menjalankan tes untuk perubahan repo.

## Kompatibilitas

|Host|Jalur penggunaan|Status untuk versi ini|
|---|---|---|
|ChatGPT Work|Skill pribadi|Tersimpan dan divalidasi. Pemicu otomatis sesi baru belum diuji|
|Codex|Instruksi repo atau pembacaan langsung|Simulasi agen terpisah dengan TSV lulus. Penemuan native belum diuji|
|Claude, Claude Code|Lampiran atau instruksi proyek|Manual, belum diuji|
|Gemini, Gemini CLI|Prompt atau pembacaan repo|Manual, belum diuji|
|Cursor, Cline, Windsurf|Aturan proyek menunjuk instruksi utama|Manual, belum diuji|
|GitHub Copilot, OpenCode|Instruksi repo|Manual, belum diuji|
|API, model lokal dan open-weight|Sisipkan Markdown sebagai instruksi, sediakan teks jika model tanpa visi|Manual, belum diuji|
|Python 3.12 Linux|JSON ke Excel|Diuji lokal. Windows dan macOS belum diuji|

Tanpa penglihatan atau transkripsi, pembacaan foto tidak didukung. Tanpa penulis Excel gunakan dua TSV. Jika validator menolak data, perbaiki sumber JSON sesuai pesan. Tidak ada layanan eksternal atau pemrosesan gambar otomatis di program. Belum ada lisensi distribusi yang dipilih.

## Pemeliharaan

Reproduksi temuan baru dengan contoh sintetis, ukur dampak pada semua kasus, perbaiki aturan di satu sumber dan tambah tes. Tinjau ulang rujukan saat versi atau format berubah. Uji adapter pada host sebelum mengubah status kompatibilitas. Naikkan MAJOR bila kontrak berubah, MINOR untuk kemampuan baru, PATCH untuk koreksi. Catat hasil dan batas pengujian. Sebelum publikasi verifikasi izin, visibilitas, identitas remote, diff dan hasil CI. Jangan kirim folder kerja atau data asli.

## Membaca tulisan yang samar

Setelah pembacaan awal, agen dapat memeriksa [189 kombinasi dari 181 nama](list-order-dos/references/rekap-item.csv). Contoh dari akar repo

~~~sh
python list-order-dos/scripts/cari_item.py "krupuk udng"
~~~

Program menampilkan Krupuk Udang (bal) dan Krupuk Udang Besar (bj). Periksa lagi foto sesuai [aturan pencocokan](list-order-dos/SKILL.md). Program memeriksa potongan kata dan kemiripan ejaan, membatasi hasil hingga delapan nama, serta mempertahankan seluruh opsi satuan dan kategori per nama. Untuk penggunaan manual tanpa akses repo sertakan CSV bersama panduan utama. Unduh dari cabang main untuk versi terbaru.
