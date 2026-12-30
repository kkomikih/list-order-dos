# Laporan desain dan pengujian 1.0.0

## Dasar keputusan

Sumber privat berupa handoff dan tujuh pesanan di sesi aktif. Blok transkrip dalam templat kosong. Seluruh contoh distribusi sintetis. Tujuan eksplisit ialah cukup mengirim foto dan menerima Excel terverifikasi. Pilihan bahasa Indonesia singkat disimpulkan dari interaksi. Tidak ada penilaian pengguna yang menentukan contoh terbaik secara formal. Baseline teknis yang dipilih ialah contoh dengan 88 entri, koreksi tulisan, tambahan lintas kategori, jumlah ambigu dan pengiriman tahu/tempe saja. Angka tersebut bukan kuota.

|Tahap historis dan masukan|Alat dan tujuan|Bukti selesai, risiko dan respons|
|---|---|---|
|Foto atau revisi|Periksa judul dan identitas order|Tanggal kosong pernah memerlukan jawaban pengguna, minta bersama jumlah awal|
|Kolom dan catatan|Pembesaran salinan lalu baca ulang asli|Daftar aktif mencakup tambahan tepi. Hilangnya detail saat kontras berubah adalah kemungkinan|
|Daftar kerja|Pisahkan total dan kiriman per nama|Cocokkan baris pengganti dan barang khusus. Jangan hitung dua kali|
|Ekspor|Sesi menggunakan JavaScript, pratinjau dan inspeksi XML|Dua tab dan UUID konsisten. Eksportir baru memakai Python agar dapat dijalankan mandiri|
|Revisi dan serah|Buka ulang, periksa dan simpan|Tautan, informasi kosong dan keraguan. Pertahankan ID revisi|

Wajib untuk DOS ialah kontrak dan perlakuan kiriman. Preferensi kuat ialah minim pertanyaan. Default baru ialah JSON, verifikasi seluruh sel dan folder baru. Pilihan sesuai konteks ialah pemrosesan perspektif dan sumber identitas. Ditolak ialah mengisi nol, menyalin jumlah lama atau menebak angka setara. Pembacaan kedua tanpa melihat draf adalah eksperimen untuk mengurangi bias, belum ada pengukuran dampak OCR.

## Bukti dan batas

- Generator diuji dengan data sintetis. Tujuh metode unittest memeriksa struktur, pembukaan ulang, kiriman, revisi, literal, kegagalan input dan manipulasi sel. Pemeriksaan YAML resmi untuk direktori skill juga lulus.
- Pengujian privat dari tujuh workbook ke JSON lalu ekspor ulang mencakup 641 baris utama dan 16 kiriman. Dua file awalnya ditolak karena tiga catatan unit kosong hanya memuat alasan tanpa awalan standar. Tambahkan “Perlu dicek” pada salinan masukan tersebut. Setelah normalisasi, tiga baris utama berbeda dari sumber hanya pada catatan itu. Semua isi kiriman cocok sebagai himpunan dengan jumlah kemunculan, urutan lima tab berbeda karena mengikuti daftar utama. Tidak ada data asli di repo. Ini menguji konversi, bukan kemampuan membaca foto.
- Agen baru hanya diberi panduan utama dan brief revisi sintetis. Ia mempertahankan ID, membaca koreksi 55 menjadi 48, mengabaikan melon batal, memperbaiki Jinten, mengosongkan angka seri dan membentuk 6 baris utama serta 2 awal. Pemeriksaan manual TSV lulus untuk data dan alokasi. Inspeksi visual workbook, akses tautan dan pembacaan foto tidak dinilai pada simulasi. Jangan simpulkan skor penuh.
- Perbaikan terukur dibanding pembuatan ulang manual adalah penolakan input yang menyimpang sebelum dibagikan dan deteksi perubahan tipe setelah ekspor. Tidak ada klaim percepatan atau peningkatan akurasi tulisan tangan. Berikutnya bandingkan foto sintetis buram dengan kunci independen dan ukur salah baca per bidang.
- Tinjauan statis mencakup daftar berkas, string sensitif, perintah, tautan, pin versi dan sumber eksternal. Program hanya membaca JSON dan workbook buatannya sendiri. Tidak mengeksekusi isi sel. Pustaka tidak dibundel. Pemeriksaan advisori daring terbatas, belum ada pemindaian CVE lengkap, audit dependensi transitif host atau uji CI jarak jauh. Perbarui pin melalui tes regresi.

## Skenario untuk pemelihara

|Jenis dan input|Kemampuan dan hasil lulus|Evaluasi|
|---|---|---|
|Positif, foto formulir DOS saja|Aktif, baca judul dan kolom|Amati pemilihan dan periksa baris|
|Negatif, buat menu mingguan atau baca faktur biasa|Tidak aktif|Periksa tidak ada order DOS|
|Rutin, demo JSON|6 utama, 2 awal|Tes roundtrip|
|Tepi, tanggal kosong dan kiriman tanpa angka|Minta dua fakta, tunda ekspor|Baca pertanyaan|
|Gagal, folder ada atau Qty diganti teks|Tolak tanpa menimpa atau meluluskan|Tes no_overwrite_and_tamper|
|Transfer, pesanan katering format DOS dari teks dengan salak 2,5 kg|Simpan 2.5 numerik dan dua tab|Buka hasil, cek tipe dan tab kosong|
|Regresi, catatan tambahan saja dan dua angka sama kuat|Masuk sekali, Qty ambigu kosong dan ditandai|Bandingkan demo dan hasil|
|Tanpa Excel|Dua blok TSV dan batasan|Hitung bidang 13 dan 3 per baris|

Validasi awal YAML CI gagal karena karakter titik dua di argumen pip. Blok perintah multiline memperbaikinya. Tes struktur kini memuat YAML dan memeriksa dua pemicu.
