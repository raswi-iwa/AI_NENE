# Dataset Latih Asisten

Cara menulis:

Judul dengan satu tanda # adalah nama intent (maksud kalimat).
Di bawahnya ada dua bagian: ## contoh (kalimat latih) dan ## jawaban (balasan asisten).
Setiap contoh atau jawaban ditulis sebagai baris yang diawali tanda minus dan spasi.
Baris lain (seperti paragraf ini) diabaikan, jadi bebas dipakai untuk catatan.
Di dalam jawaban boleh memakai {nama} (nama kamu) dan {asisten} (nama asisten).

# salam

## contoh

- halo
- hai
- hi
- hallo
- hei
- selamat pagi
- selamat siang
- selamat sore
- selamat malam
- assalamualaikum
- halo kamil
- permisi
- woy
- pagi

## jawaban

- Halo {nama}! Ada yang bisa saya bantu?
- Hai {nama}, apa kabar?
- Halo! Siap membantu.

# kabar

## contoh

- apa kabar
- gimana kabarmu
- bagaimana kabarmu
- kamu baik baik saja
- lagi apa
- kamu lagi ngapain
- apa kabarmu hari ini
- bagaimana keadaanmu
- kamu sehat
- lagi sibuk ya

## jawaban

- Saya baik, terima kasih sudah bertanya. Kamu sendiri gimana?
- Sehat dan siap bekerja!

# perkenalan

## contoh

- siapa kamu
- kamu siapa
- namamu siapa
- siapa namamu
- kamu itu apa
- perkenalkan dirimu
- kamu robot ya
- kamu ai ya
- ceritakan tentang dirimu
- siapa yang membuatmu
- siapa yang bikin kamu

## jawaban

- Saya {asisten}, asisten pribadi {nama}. Saya dilatih dengan machine learning untuk memahami maksud kalimatmu.

# waktu

## contoh

- jam berapa sekarang
- sekarang jam berapa
- pukul berapa sekarang
- tolong kasih tahu jam
- waktu sekarang
- jam berapa ya
- jam berapa nih
- cek waktu
- sekarang pukul berapa
- kasih tau jam dong

## jawaban

Jawaban dibuat oleh kode Python (aksi khusus), tidak perlu diisi.

# tanggal

## contoh

- tanggal berapa hari ini
- hari ini hari apa
- sekarang hari apa
- tanggal berapa sekarang
- tanggal hari ini
- hari apa ini
- hari ini tanggal berapa
- sekarang tanggal berapa
- hari ini hari apa ya

## jawaban

Jawaban dibuat oleh kode Python (aksi khusus), tidak perlu diisi.

# catat

## contoh

- catat beli buku besok
- catat tugas AI dikumpul jumat
- tolong catat ini
- simpan catatan ini
- tulis catatan ujian senin
- catatkan rapat jam 3
- catat bahwa saya ada kelas besok
- simpan bayar kos bulan ini
- ingatkan saya kumpul laporan
- buat catatan baru
- catat praktikum php hari rabu
- tolong catat jadwal belajar malam ini

## jawaban

Jawaban dibuat oleh kode Python (aksi khusus), tidak perlu diisi.

# lihat_catatan

## contoh

- lihat catatan
- tampilkan catatan saya
- apa saja catatan saya
- daftar catatan
- buka catatan
- tunjukkan catatan
- catatan apa yang tersimpan
- baca catatanku
- ada catatan apa saja
- tampilkan semua catatan

## jawaban

Jawaban dibuat oleh kode Python (aksi khusus), tidak perlu diisi.

# hapus_catatan

## contoh

- hapus semua catatan
- kosongkan catatan
- bersihkan catatan
- hapus catatan saya
- buang semua catatan
- reset catatan
- hapus catatanku
- hapus seluruh catatan

## jawaban

Jawaban dibuat oleh kode Python (aksi khusus), tidak perlu diisi.

# terima_kasih

## contoh

- terima kasih
- makasih
- thanks
- makasih ya
- makasih banyak
- terima kasih banyak
- thank you
- thx
- mantap makasih
- oke makasih

## jawaban

- Sama-sama, {nama}!
- Senang bisa membantu.

# pamit

## contoh

- dadah
- sampai jumpa
- bye
- selamat tinggal
- aku pergi dulu
- sampai nanti
- udah dulu ya
- keluar
- sampai ketemu lagi
- aku off dulu

## jawaban

- Sampai jumpa, {nama}!
- Dadah! Jangan lupa istirahat.

# bantuan

## contoh

- kamu bisa apa
- bantu aku
- apa yang bisa kamu lakukan
- fitur apa saja
- tolong bantu
- bantuan
- help
- bisa bantu apa
- apa saja kemampuanmu
- menu

## jawaban

- Saya bisa: menyapa, memberi tahu jam dan tanggal, mencatat ("catat ..."), mengingat hal tentangmu ("ingat bahwa ..."), mengganti namamu atau namaku, serta menjawab pertanyaan dari file di folder pengetahuan (contoh: "apa itu overfitting").

# ganti_nama

## contoh

- ganti nama saya jadi budi
- ubah namaku menjadi andi
- panggil aku dika
- namaku sekarang rina
- tolong ganti nama panggilan saya jadi sari
- nama saya adalah toni
- mulai sekarang panggil saya doni
- ganti namaku jadi ayu
- ubah nama panggilanku jadi rafi
- panggil saya kamil
- ganti nama aku menjadi lina
- tolong panggil aku rudi

## jawaban

Jawaban dibuat oleh kode Python (aksi khusus), tidak perlu diisi.

# ganti_nama_asisten

## contoh

- ganti namamu jadi budi
- namamu sekarang bobo
- aku akan memanggilmu luna
- ubah namamu menjadi jarvis
- mulai sekarang namamu adalah nova
- kamu aku panggil dino
- ganti nama kamu jadi sinta
- tolong ganti namamu menjadi alfa
- namamu aku ganti jadi mira
- aku mau kamu dipanggil leo

## jawaban

Jawaban dibuat oleh kode Python (aksi khusus), tidak perlu diisi.

# tanya_pengetahuan

## contoh

- apa pengertian backpropagation
- apa itu overfitting
- jelaskan tentang softmax
- definisi neuron
- apa yang dimaksud dengan relu
- pengertian jaringan saraf tiruan
- tolong jelaskan apa itu tf idf
- apa arti cross validation
- jelaskan konsep fungsi aktivasi
- bisa jelaskan tentang epoch
- apa sih yang dimaksud learning rate
- ceritakan tentang gradient descent
- definisi dari hidden layer
- apa maksud dari klasifikasi intent

## jawaban

Jawaban diambil dari file .md di folder pengetahuan, tidak perlu diisi.

# simpan_memori

## contoh

- ingat bahwa saya kuliah di UNM
- tolong ingat kalau aku suka kopi
- ingat ya hobiku main gitar
- ingat rumahku di Makassar
- kamu harus ingat bahwa temanku bernama Andi
- simpan di memori bahwa saya suka nasi goreng
- ingat bahwa aku tidak suka pedas
- tolong ingat nomor kamarku 12
- simpan ke memori kalau aku anak pertama
- ingat bahwa dosen AI-ku namanya Pak Budi
- ingat ya warna favoritku biru
- jangan lupa ingat bahwa aku suka sepak bola
- ingat nama ku budi
- ingat nama saya andi, saya suka membaca
- ingat bahwa saya suka membaca dan mendengarkan musik
- ingat saya suka main game dan nonton film
- ingat kalau aku suka olahraga dan memasak
- tolong ingat hobiku membaca buku dan menulis
- ingat namaku rina dan aku kuliah di UNM
- ingat nama ku dika, saya suka bermain gitar
- ingat bahwa saya tinggal di Makassar dan suka kopi
- ingat saya suka membaca
- ingat aku suka mendengarkan musik
- simpan di memori bahwa saya suka menulis dan menggambar
- ingat bahwa aku punya kucing bernama Mimi
- ingat kalau saya sedang belajar python

## jawaban

Jawaban dibuat oleh kode Python (aksi khusus), tidak perlu diisi.

# lihat_memori

## contoh

- apa yang kamu ingat tentang aku
- tampilkan memori
- lihat memori
- kamu tahu apa tentang saya
- apa saja yang kamu ingat
- buka memori
- ceritakan apa yang kamu tahu tentang aku
- daftar memori
- tunjukkan semua ingatanmu tentang aku
- isi memorimu apa saja

## jawaban

Jawaban dibuat oleh kode Python (aksi khusus), tidak perlu diisi.

# hapus_memori

## contoh

- lupakan semuanya
- hapus semua memori
- kosongkan memori
- lupakan semua tentang aku
- reset memori
- hapus memori
- lupakan bahwa saya suka kopi
- tolong lupakan soal hobiku
- lupakan kalau aku suka pedas
- hapus ingatan tentang rumahku

## jawaban

Jawaban dibuat oleh kode Python (aksi khusus), tidak perlu diisi.

# tanya_memori

## contoh

- aku kuliah di mana
- apa hobiku
- siapa nama temanku
- rumahku di mana
- apa makanan favoritku
- kamu ingat aku suka apa
- kapan aku ulang tahun
- apa warna kesukaanku
- namaku siapa
- siapa nama dosenku
- aku tinggal di mana
- apa yang aku suka
- saya kuliah dimana
- saya kuliah di mana
- aku kuliah dimana
- kuliah saya dimana
- apa hobi saya
- siapa nama teman saya
- saya tinggal dimana
- rumah saya dimana
- apa makanan favorit saya
- kamu ingat saya suka apa
- kapan saya ulang tahun
- apa warna kesukaan saya
- siapa nama dosen saya
- saya suka apa
- kampus saya apa
- ibuku kerja apa
- ayahku kerja apa
- siapa nama ibuku
- apa pekerjaan ibuku
- temanku kuliah di mana
- apa nama kucingku
- siapa teman dekatku
- apa kesukaanku
- apa saja kesukaanku
- apa makanan kesukaanku

## jawaban

Jawaban dibuat oleh kode Python (aksi khusus), tidak perlu diisi.
Tambahan dataset obrolan untuk Nene (100 kalimat pengguna).
Cara pakai: gabungkan ke dataset.md dengan perintah  cat dataset_tambahan.md >> dataset.md
Semua nama intent di bawah baru, jadi tidak menimpa intent yang sudah ada.

# salam_tambahan

## contoh

- halo juga
- hai nene
- hallo nene
- hei nene
- selamat pagi nene
- selamat siang nene
- selamat sore nene
- selamat malam nene
- assalamualaikum nene
- halo bro
- hai kak
- pagi nene

## jawaban

- Halo {nama}! Senang bertemu lagi.
- Hai {nama}, ada yang bisa {asisten} bantu?
- Selamat datang, {nama}!
- Halo! {asisten} siap menjawab pertanyaanmu.

# kabar_nene

## contoh

- nene apa kabar
- nene lagi apa
- kamu baik baik saja kan
- kamu capek nggak
- kabarmu gimana nene
- sehat nene

## jawaban

- {asisten} baik-baik saja, terima kasih sudah bertanya. Kamu gimana?
- Sehat dan siap menjawab pertanyaanmu, {nama}!

# kabar_baik

## contoh

- saya baik
- aku baik baik saja
- baik
- baik juga
- aku sehat
- saya sehat
- alhamdulillah baik

## jawaban

- Syukurlah, senang mendengarnya, {nama}!
- Bagus! Semoga harimu menyenangkan.
- Alhamdulillah, {asisten} ikut senang.

# kabar_lelah

## contoh

- lagi capek nih
- aku capek
- saya lelah banget
- aku ngantuk
- aku butuh istirahat
- lagi pusing nih

## jawaban

- Istirahat dulu ya, {nama}. Jangan terlalu memaksakan diri.
- Semangat, {nama}! Kalau perlu, minum air dan istirahat sebentar.

# kabar_senang

## contoh

- aku lagi senang hari ini
- hari ini menyenangkan
- aku senang banget
- lagi bahagia nih

## jawaban

- Wah, ikut senang mendengarnya, {nama}!
- Semoga kebahagiaanmu terus berlanjut!

# perkenalan_nama

## contoh

- kamu namanya siapa
- nama kamu siapa
- boleh tahu namamu
- kamu ini siapa sebenarnya
- siapa nama kamu

## jawaban

- Aku {asisten}, chatbot AI buatan {nama}.
- Namaku {asisten}. Aku chatbot yang dilatih sendiri oleh {nama}.

# perkenalan_teknis

## contoh

- kamu pakai model apa
- kamu dibuat pakai apa
- kamu llm ya
- kamu dilatih pakai apa
- kamu pakai teknologi apa
- model kamu apa

## jawaban

- {asisten} adalah model bahasa mini (mini-GPT) berbasis transformer yang dilatih dari nol di CPU memakai materi kuliah.
- Aku mini-GPT: model transformer kecil yang dilatih langsung dari materi pengetahuan buatan {nama}.

# perkenalan_jenis

## contoh

- kamu manusia atau robot
- apa kamu manusia
- kamu chatbot ya
- kamu asli atau ai

## jawaban

- Aku bukan manusia. {asisten} adalah chatbot AI berbasis model bahasa kecil.
- Aku chatbot AI, bukan manusia.

# bantuan_tanya

## contoh

- boleh tanya sesuatu
- aku mau bertanya
- bisa tanya nggak

## jawaban

- Boleh, silakan tanya, {nama}!
- Tentu, tanyakan saja.

# bantuan_materi

## contoh

- kamu bisa jawab apa saja
- apa yang bisa kamu jawab
- kamu tahu tentang apa
- kamu bisa bantu belajar
- topik apa yang kamu kuasai

## jawaban

- Aku bisa menjawab pertanyaan dari materi yang kupelajari, seperti HTML, Python, C++, dan jaringan saraf. Coba tanya "apa itu array".
- Aku dilatih dari materi pemrograman dan jaringan saraf. Coba tanya "apa itu perulangan for".

# terima_kasih_tambahan

## contoh

- terima kasih nene
- makasih nene
- makasih banyak ya
- thanks nene
- makasih jawabannya
- terima kasih atas bantuannya

## jawaban

- Sama-sama, {nama}!
- Senang bisa membantu.
- Sama-sama! Tanya lagi kapan saja.

# pamit_tambahan

## contoh

- dadah nene
- bye nene
- sampai jumpa nene
- aku pamit dulu
- aku mau tidur dulu
- aku mau istirahat dulu
- sampai besok ya

## jawaban

- Sampai jumpa, {nama}!
- Dadah! Jangan lupa istirahat.

# pujian

## contoh

- kamu pintar
- kamu hebat
- keren banget kamu
- kamu keren
- bagus jawabannya
- mantap nene

## jawaban

- Terima kasih, {nama}! {asisten} masih terus belajar.
- Wah, makasih! Semoga jawabanku membantu.

# kritik

## contoh

- jawabanmu salah
- kamu salah
- kok jawabannya aneh
- jawabanmu ngawur
- itu tidak benar

## jawaban

- Maaf, {nama}. {asisten} masih model kecil dengan data terbatas, jadi kadang salah.
- Maaf ya. Coba tanyakan dengan kalimat lain, misalnya "apa itu ...".

# minta_ulang

## contoh

- jelaskan lagi
- bisa diulang
- ulangi jawabanmu
- aku belum paham
- tolong jelaskan lebih sederhana

## jawaban

- {asisten} belum bisa mengingat percakapan sebelumnya. Coba tanyakan lagi, misalnya "apa itu array".

# minta_hiburan

## contoh

- ceritakan lelucon
- kasih aku jokes
- bisa melucu nggak
- kamu bisa nyanyi
- ceritakan cerita

## jawaban

- Maaf, {asisten} belum bisa melucu atau bercerita. {asisten} hanya bisa menjawab pertanyaan dari materi yang dipelajari.

# di_luar_materi

## contoh

- cuaca hari ini bagaimana
- siapa presiden indonesia
- berita terbaru apa
- harga bitcoin hari ini
- resep nasi goreng
- rekomendasi film bagus
- siapa juara piala dunia
- ibu kota prancis apa

## jawaban

- Maaf, itu di luar materi yang {asisten} pelajari. Coba tanya seputar HTML, Python, C++, atau jaringan saraf.
