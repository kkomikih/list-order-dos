# Ekspor lokal

Python 3.10+ dengan openpyxl 3.1.5. Dari direktori skill jalankan
`python scripts/order.py order.json hasil`. Perintah memerlukan folder tujuan yang belum ada. Gunakan hanya JSON lokal yang Anda susun dari sumber. Contoh sintetis lengkap

~~~json
{"date":"2030-04-07","items":[
 {"category":"Lauk","name":"Tahu","qty":42,"unit":"bj","early":7},
 {"category":"Lauk","name":"Udang","qty":3,"unit":"kg","early":1},
 {"category":"Buah","name":"Salak","qty":null,"unit":"kg","note":"Perlu dicek: 2 atau 7"}
]}
~~~

Gunakan nama dasar Tahu dan Tempe. early angka positif opsional, hilangkan jika tidak ada. qty selalu total. note opsional. Unit kosong ditulis "" dengan note berisi Perlu dicek dan alasannya. Di tingkat akar opsional sid dan by berupa teks, previous_id UUID pesanan lain untuk pembanding atau revision_id UUID order yang diperbaiki. Ambil ID dari workbook terverifikasi. Untuk revisi masukkan seluruh daftar terbaru dan pertahankan data yang masih berlaku. Program membangun ulang format standar dan tidak menggabungkan kolom tambahan dari file lama. Jangan pakai untuk transaksi yang sudah dibeli. Jika terjadi konflik baca pesan kesalahan, periksa sumber dan tulis ke folder baru. Tanpa pustaka, ikuti jalur alternatif di [panduan utama](../SKILL.md).
