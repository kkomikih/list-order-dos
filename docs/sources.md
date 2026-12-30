# Referensi kerja

Diperiksa pada sesi penyusunan 30 Desember 2026. Referensi eksternal hanya ditautkan, tidak disalin atau didistribusikan. Periksa syarat masing-masing bila hendak mengemas ulang materi.

|Sumber dan jenis|Kapan digunakan dan apa yang diperiksa|
|---|---|
|Handoff List Order DOS, dokumen proyek privat dan riwayat tujuh order|Saat menilai aturan tanggal, total dan pengecualian. Hasil ekstraksi mandiri di [panduan utama](../list-order-dos/SKILL.md). Sumber asli tidak disertakan|
|[Agent Skills](https://agentskills.io/specification), spesifikasi|Sebelum mengubah nama, frontmatter atau struktur direktori, cek aturan format dan pengungkapan bertahap|
|[Python UUID](https://docs.python.org/3/library/uuid.html), API standar|Saat mengubah ID, periksa UUID acak untuk order baru dan parsing untuk revisi|
|[openpyxl](https://openpyxl.readthedocs.io/en/stable/tutorial.html), dokumentasi pustaka|Saat memperbarui penulis Excel, cek save dan load_workbook. Tes memakai 3.1.5|
|[Git bundle](https://git-scm.com/docs/git-bundle), manual Git|Untuk serah terima tanpa remote, uji verify dan clone dari bundle|
|[Checkout 4.2.2](https://github.com/actions/checkout/commit/11bd71901bbe5b1630ceea73d27597364c9af683), kode CI|Saat memperbarui CI periksa commit yang dipin dan izin token|
