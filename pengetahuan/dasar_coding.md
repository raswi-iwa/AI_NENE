# Dasar-Dasar Pemrograman: HTML, Python, dan C++

Dokumen ini membahas dasar penggunaan HTML, Python, dan C++ untuk
pemula. Setiap bagian berisi pengertian, struktur dasar, contoh kode,
serta penjelasan singkat.

------------------------------------------------------------------------

# 1. HTML

## 1.1 Pengertian HTML

HTML (*HyperText Markup Language*) adalah bahasa markup yang digunakan
untuk menyusun struktur dan konten halaman web. HTML dapat digunakan
untuk menampilkan judul, paragraf, gambar, tautan, tabel, formulir, dan
elemen lainnya.

HTML bukan bahasa pemrograman untuk mengatur logika seperti Python atau
C++. Tampilan halaman biasanya diatur menggunakan CSS, sedangkan
interaksi dapat dibuat menggunakan JavaScript.

## 1.2 Struktur Dasar HTML

``` html
<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Halaman Pertama</title>
</head>
<body>
    <h1>Halo, Dunia!</h1>
    <p>Ini adalah halaman HTML pertama saya.</p>
</body>
</html>
```

### Penjelasan

-   `<!DOCTYPE html>`: memberi tahu browser bahwa dokumen menggunakan
    HTML5.
-   `<html>`: elemen utama yang membungkus seluruh dokumen HTML.
-   `<head>`: berisi informasi halaman, seperti judul dan metadata.
-   `<meta charset="UTF-8">`: mengatur encoding karakter.
-   `<meta name="viewport">`: membantu halaman menyesuaikan ukuran layar
    perangkat.
-   `<title>`: menentukan judul yang tampil pada tab browser.
-   `<body>`: berisi konten yang ditampilkan di halaman.
-   `<h1>`: membuat judul utama.
-   `<p>`: membuat paragraf.

## 1.3 Tag HTML yang Sering Digunakan

  Tag                    Fungsi
  ---------------------- ------------------------------------------
  `<h1>` sampai `<h6>`   Membuat judul dengan tingkat berbeda
  `<p>`                  Membuat paragraf
  `<br>`                 Membuat baris baru
  `<hr>`                 Membuat garis pemisah
  `<a>`                  Membuat tautan
  `<img>`                Menampilkan gambar
  `<ul>`                 Membuat daftar tidak berurutan
  `<ol>`                 Membuat daftar berurutan
  `<li>`                 Membuat item daftar
  `<div>`                Mengelompokkan elemen dalam blok
  `<span>`               Mengelompokkan bagian teks secara inline
  `<table>`              Membuat tabel
  `<form>`               Membuat formulir
  `<input>`              Membuat kolom masukan
  `<button>`             Membuat tombol

## 1.4 Contoh Paragraf, Judul, dan Tautan

``` html
<h1>Profil Mahasiswa</h1>
<h2>Perkenalan</h2>

<p>Nama saya Iwak. Saya sedang belajar membuat website.</p>

<a href="https://www.example.com">Kunjungi Website</a>
```

Atribut `href` menentukan alamat tujuan tautan.

## 1.5 Contoh Menampilkan Gambar

``` html
<img src="gambar.jpg" alt="Pemandangan" width="300">
```

-   `src`: lokasi atau nama file gambar.
-   `alt`: teks alternatif jika gambar tidak dapat ditampilkan.
-   `width`: lebar gambar.

Pastikan file gambar berada pada lokasi yang sesuai dengan nilai `src`.

## 1.6 Contoh Daftar

``` html
<h2>Hobi Saya</h2>

<ul>
    <li>Membaca</li>
    <li>Bermain game</li>
    <li>Belajar coding</li>
</ul>

<ol>
    <li>Belajar HTML</li>
    <li>Belajar CSS</li>
    <li>Belajar JavaScript</li>
</ol>
```

`<ul>` menghasilkan daftar dengan penanda, sedangkan `<ol>` menghasilkan
daftar bernomor.

## 1.7 Contoh Tabel

``` html
<table border="1">
    <tr>
        <th>Nama</th>
        <th>Jurusan</th>
    </tr>
    <tr>
        <td>Iwak</td>
        <td>Pendidikan Teknik Informatika</td>
    </tr>
</table>
```

-   `<tr>`: membuat baris tabel.
-   `<th>`: membuat sel judul tabel.
-   `<td>`: membuat sel data tabel.

## 1.8 Menghubungkan HTML dengan CSS

CSS digunakan untuk mengatur tampilan halaman HTML.

``` html
<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <title>Contoh CSS</title>
    <style>
        body {
            background-color: lightgray;
            font-family: Arial, sans-serif;
        }

        h1 {
            color: darkblue;
            text-align: center;
        }
    </style>
</head>
<body>
    <h1>Belajar HTML dan CSS</h1>
    <p>CSS membuat halaman lebih menarik.</p>
</body>
</html>
```

CSS juga dapat ditulis dalam file terpisah, lalu dihubungkan
menggunakan:

``` html
<link rel="stylesheet" href="style.css">
```

## 1.9 Cara Menjalankan HTML

1.  Buka editor teks, misalnya VS Code atau Kate.
2.  Buat file dengan nama `index.html`.
3.  Tulis kode HTML.
4.  Simpan file.
5.  Buka file tersebut menggunakan browser.

------------------------------------------------------------------------

# 2. Python

## 2.1 Pengertian Python

Python adalah bahasa pemrograman tingkat tinggi yang memiliki sintaks
relatif mudah dibaca. Python banyak digunakan untuk pengembangan
aplikasi, otomasi, analisis data, kecerdasan buatan, dan pengembangan
web.

## 2.2 Program Python Pertama

``` python
print("Hello, World!")
```

`print()` digunakan untuk menampilkan teks atau nilai ke terminal.

## 2.3 Variabel dan Tipe Data

Variabel digunakan untuk menyimpan data.

``` python
nama = "Iwak"
umur = 20
tinggi = 170.5
mahasiswa = True

print(nama)
print(umur)
print(tinggi)
print(mahasiswa)
```

Tipe data dasar:

  Tipe data   Keterangan               Contoh
  ----------- ------------------------ -----------------
  `str`       Teks atau string         `"Iwak"`
  `int`       Bilangan bulat           `20`
  `float`     Bilangan desimal         `170.5`
  `bool`      Nilai benar atau salah   `True`, `False`

## 2.4 Input dari Pengguna

Fungsi `input()` digunakan untuk menerima masukan dari pengguna.

``` python
nama = input("Masukkan nama: ")
print("Halo,", nama)
```

Secara default, hasil `input()` berupa string. Untuk menerima angka,
lakukan konversi tipe data.

``` python
umur = int(input("Masukkan umur: "))
print("Umur kamu:", umur)
```

## 2.5 Operator Aritmatika

  Operator   Fungsi                          Contoh
  ---------- ------------------------------- ----------
  `+`        Penjumlahan                     `5 + 2`
  `-`        Pengurangan                     `5 - 2`
  `*`        Perkalian                       `5 * 2`
  `/`        Pembagian                       `5 / 2`
  `//`       Pembagian dibulatkan ke bawah   `5 // 2`
  `%`        Sisa pembagian                  `5 % 2`
  `**`       Pangkat                         `5 ** 2`

Contoh:

``` python
a = 10
b = 3

print("Tambah:", a + b)
print("Kurang:", a - b)
print("Kali:", a * b)
print("Bagi:", a / b)
print("Sisa bagi:", a % b)
```

## 2.6 Percabangan If, Elif, dan Else

Percabangan digunakan untuk menjalankan perintah berdasarkan kondisi.

``` python
nilai = int(input("Masukkan nilai: "))

if nilai >= 80:
    print("Nilai A")
elif nilai >= 70:
    print("Nilai B")
elif nilai >= 60:
    print("Nilai C")
else:
    print("Perlu belajar lagi")
```

Python menggunakan indentasi (spasi di awal baris) untuk menandai blok
kode.

## 2.7 Perulangan For

`for` digunakan untuk mengulang perintah pada setiap elemen atau rentang
tertentu.

``` python
for i in range(1, 6):
    print("Perulangan ke-", i)
```

`range(1, 6)` menghasilkan angka 1 sampai 5. Angka batas akhir, yaitu 6,
tidak ikut ditampilkan.

## 2.8 Perulangan While

`while` mengulang perintah selama kondisi bernilai benar.

``` python
angka = 1

while angka <= 5:
    print(angka)
    angka += 1
```

Pastikan kondisi perulangan dapat berubah agar tidak terjadi perulangan
tanpa akhir.

## 2.9 List

List digunakan untuk menyimpan beberapa data dalam satu variabel.

``` python
buah = ["Apel", "Jeruk", "Mangga"]

print(buah[0])

buah.append("Pisang")

for item in buah:
    print(item)
```

Indeks list dimulai dari 0. `append()` menambahkan elemen ke bagian
akhir list.

## 2.10 Fungsi

Fungsi merupakan kumpulan perintah yang dapat dipanggil kembali.

``` python
def sapa(nama):
    print("Halo,", nama)

sapa("Iwak")
```

Contoh fungsi yang mengembalikan nilai:

``` python
def tambah(a, b):
    return a + b

hasil = tambah(5, 3)
print(hasil)
```

## 2.11 Contoh Program Kalkulator Sederhana

``` python
angka1 = float(input("Masukkan angka pertama: "))
angka2 = float(input("Masukkan angka kedua: "))

print("1. Penjumlahan")
print("2. Pengurangan")
print("3. Perkalian")
print("4. Pembagian")

pilihan = input("Pilih operasi (1-4): ")

if pilihan == "1":
    print("Hasil:", angka1 + angka2)
elif pilihan == "2":
    print("Hasil:", angka1 - angka2)
elif pilihan == "3":
    print("Hasil:", angka1 * angka2)
elif pilihan == "4":
    if angka2 != 0:
        print("Hasil:", angka1 / angka2)
    else:
        print("Tidak dapat membagi dengan nol.")
else:
    print("Pilihan tidak valid.")
```

## 2.12 Cara Menjalankan Python

1.  Pastikan Python sudah terpasang.
2.  Buat file bernama `main.py`.
3.  Tulis kode Python dan simpan.
4.  Buka terminal pada folder file tersebut.
5.  Jalankan perintah:

``` bash
python main.py
```

Pada beberapa sistem Linux, perintah yang digunakan adalah:

``` bash
python3 main.py
```

------------------------------------------------------------------------

# 3. C++

## 3.1 Pengertian C++

C++ adalah bahasa pemrograman yang dikembangkan dari bahasa C. C++
mendukung pemrograman prosedural dan berorientasi objek. Bahasa ini
banyak digunakan untuk membuat aplikasi, perangkat lunak sistem, game,
dan program yang membutuhkan kinerja tinggi.

## 3.2 Struktur Dasar C++

``` cpp
#include <iostream>
using namespace std;

int main() {
    cout << "Hello, World!" << endl;

    return 0;
}
```

### Penjelasan

-   `#include <iostream>`: menyertakan pustaka untuk operasi input dan
    output.
-   `using namespace std;`: memungkinkan penggunaan nama seperti `cout`
    dan `cin` tanpa menulis awalan `std::`.
-   `int main()`: fungsi utama tempat program mulai dijalankan.
-   `cout`: menampilkan keluaran ke layar.
-   `endl`: mengakhiri baris keluaran.
-   `return 0;`: menandakan program selesai dengan normal.

## 3.3 Variabel dan Tipe Data

``` cpp
#include <iostream>
#include <string>
using namespace std;

int main() {
    string nama = "Iwak";
    int umur = 20;
    float tinggi = 170.5;
    double berat = 60.75;
    char kelas = 'A';
    bool mahasiswa = true;

    cout << "Nama: " << nama << endl;
    cout << "Umur: " << umur << endl;
    cout << "Tinggi: " << tinggi << endl;
    cout << "Berat: " << berat << endl;
    cout << "Kelas: " << kelas << endl;
    cout << "Mahasiswa: " << mahasiswa << endl;

    return 0;
}
```

Tipe data dasar:

  Tipe data   Keterangan                                     Contoh
  ----------- ---------------------------------------------- -----------------
  `int`       Bilangan bulat                                 `20`
  `float`     Bilangan desimal                               `170.5f`
  `double`    Bilangan desimal dengan presisi lebih tinggi   `60.75`
  `char`      Satu karakter                                  `'A'`
  `string`    Teks                                           `"Iwak"`
  `bool`      Benar atau salah                               `true`, `false`

## 3.4 Input dan Output

`cout` digunakan untuk menampilkan data, sedangkan `cin` digunakan untuk
menerima input.

``` cpp
#include <iostream>
#include <string>
using namespace std;

int main() {
    string nama;
    int umur;

    cout << "Masukkan nama: ";
    cin >> nama;

    cout << "Masukkan umur: ";
    cin >> umur;

    cout << "Halo " << nama << endl;
    cout << "Umur kamu " << umur << " tahun" << endl;

    return 0;
}
```

`cin >> nama` membaca satu bagian teks sampai spasi. Untuk membaca nama
lengkap yang mengandung spasi, gunakan `getline(cin, nama)`.

## 3.5 Operator Aritmatika

  Operator   Fungsi                          Contoh
  ---------- ------------------------------- ---------
  `+`        Penjumlahan                     `5 + 2`
  `-`        Pengurangan                     `5 - 2`
  `*`        Perkalian                       `5 * 2`
  `/`        Pembagian                       `5 / 2`
  `%`        Sisa pembagian bilangan bulat   `5 % 2`

Contoh:

``` cpp
#include <iostream>
using namespace std;

int main() {
    int a = 10;
    int b = 3;

    cout << "Tambah: " << a + b << endl;
    cout << "Kurang: " << a - b << endl;
    cout << "Kali: " << a * b << endl;
    cout << "Bagi: " << a / b << endl;
    cout << "Sisa bagi: " << a % b << endl;

    return 0;
}
```

Karena `a` dan `b` bertipe `int`, hasil pembagian `a / b` adalah
pembagian bilangan bulat.

## 3.6 Percabangan If, Else If, dan Else

``` cpp
#include <iostream>
using namespace std;

int main() {
    int nilai;

    cout << "Masukkan nilai: ";
    cin >> nilai;

    if (nilai >= 80) {
        cout << "Nilai A" << endl;
    } else if (nilai >= 70) {
        cout << "Nilai B" << endl;
    } else if (nilai >= 60) {
        cout << "Nilai C" << endl;
    } else {
        cout << "Perlu belajar lagi" << endl;
    }

    return 0;
}
```

## 3.7 Perulangan For

``` cpp
#include <iostream>
using namespace std;

int main() {
    for (int i = 1; i <= 5; i++) {
        cout << "Perulangan ke-" << i << endl;
    }

    return 0;
}
```

Perulangan `for` memiliki tiga bagian:

1.  Inisialisasi: `int i = 1`.
2.  Kondisi: `i <= 5`.
3.  Perubahan nilai: `i++`.

## 3.8 Perulangan While

``` cpp
#include <iostream>
using namespace std;

int main() {
    int angka = 1;

    while (angka <= 5) {
        cout << angka << endl;
        angka++;
    }

    return 0;
}
```

## 3.9 Array

Array digunakan untuk menyimpan beberapa data dengan tipe yang sama.

``` cpp
#include <iostream>
using namespace std;

int main() {
    int nilai[5] = {80, 75, 90, 85, 70};

    for (int i = 0; i < 5; i++) {
        cout << "Nilai ke-" << i + 1
             << ": " << nilai[i] << endl;
    }

    return 0;
}
```

Indeks array dimulai dari 0. Pada contoh tersebut, indeksnya adalah 0
sampai 4.

## 3.10 Fungsi

Fungsi membantu membagi program menjadi bagian-bagian yang lebih
teratur.

``` cpp
#include <iostream>
using namespace std;

int tambah(int a, int b) {
    return a + b;
}

int main() {
    int hasil = tambah(5, 3);

    cout << "Hasil: " << hasil << endl;

    return 0;
}
```

Fungsi `tambah()` menerima dua bilangan, menjumlahkannya, lalu
mengembalikan hasil menggunakan `return`.

## 3.11 Contoh Program Kalkulator Sederhana

``` cpp
#include <iostream>
using namespace std;

int main() {
    double a, b;
    int pilihan;

    cout << "Masukkan angka pertama: ";
    cin >> a;

    cout << "Masukkan angka kedua: ";
    cin >> b;

    cout << "\n1. Penjumlahan";
    cout << "\n2. Pengurangan";
    cout << "\n3. Perkalian";
    cout << "\n4. Pembagian";
    cout << "\nPilih operasi (1-4): ";
    cin >> pilihan;

    switch (pilihan) {
        case 1:
            cout << "Hasil: " << a + b << endl;
            break;
        case 2:
            cout << "Hasil: " << a - b << endl;
            break;
        case 3:
            cout << "Hasil: " << a * b << endl;
            break;
        case 4:
            if (b != 0) {
                cout << "Hasil: " << a / b << endl;
            } else {
                cout << "Tidak dapat membagi dengan nol." << endl;
            }
            break;
        default:
            cout << "Pilihan tidak valid." << endl;
    }

    return 0;
}
```

## 3.12 Cara Menjalankan C++

C++ perlu dikompilasi sebelum program dijalankan.

1.  Buat file bernama `main.cpp`.
2.  Tulis kode C++ dan simpan.
3.  Pastikan compiler C++ seperti `g++` sudah terpasang.
4.  Buka terminal pada folder file tersebut.
5.  Kompilasi program:

``` bash
g++ main.cpp -o program
```

6.  Jalankan program di Linux:

``` bash
./program
```

Jika ingin menggunakan standar C++ tertentu, misalnya C++17:

``` bash
g++ -std=c++17 main.cpp -o program
./program
```

------------------------------------------------------------------------

# 4. Perbandingan HTML, Python, dan C++

  -----------------------------------------------------------------------
  Aspek             HTML              Python            C++
  ----------------- ----------------- ----------------- -----------------
  Jenis             Bahasa markup     Bahasa            Bahasa
                                      pemrograman       pemrograman

  Kegunaan utama    Menyusun struktur Aplikasi,         Aplikasi, sistem,
                    halaman web       otomasi, data,    game, dan program
                                      AI, dan web       berkinerja tinggi

  Cara menjalankan  Dibuka melalui    Dijalankan oleh   Dikompilasi, lalu
                    browser           interpreter       dijalankan
                                      Python            

  Penulisan blok    Menggunakan tag   Menggunakan       Menggunakan
                                      indentasi         kurung kurawal
                                                        `{}`

  Contoh file       `.html`           `.py`             `.cpp`
  -----------------------------------------------------------------------

## 4.1 Perbedaan Singkat

-   HTML menentukan struktur dan konten halaman web.
-   Python digunakan untuk membuat program dengan sintaks yang relatif
    mudah dibaca.
-   C++ digunakan untuk membuat program yang membutuhkan kontrol dan
    kinerja tinggi.

Ketiganya dapat digunakan bersama. Contohnya, HTML membangun struktur
halaman, Python menangani logika pada server, dan C++ dapat digunakan
untuk membuat aplikasi atau komponen tertentu.

------------------------------------------------------------------------

# 5. Istilah Dasar dalam Pemrograman

  -----------------------------------------------------------------------
  Istilah                             Pengertian
  ----------------------------------- -----------------------------------
  Syntax                              Aturan penulisan kode dalam bahasa
                                      pemrograman

  Variabel                            Tempat untuk menyimpan data

  Tipe data                           Jenis nilai yang disimpan, seperti
                                      angka atau teks

  Operator                            Simbol untuk melakukan operasi

  Input                               Data yang dimasukkan ke program

  Output                              Hasil yang dikeluarkan program

  Percabangan                         Pemilihan perintah berdasarkan
                                      kondisi

  Perulangan                          Menjalankan perintah secara
                                      berulang

  Fungsi                              Kumpulan kode untuk tugas tertentu

  Array/List                          Struktur untuk menyimpan beberapa
                                      data

  Compiler                            Program yang menerjemahkan kode
                                      sumber menjadi program yang dapat
                                      dijalankan

  Interpreter                         Program yang menjalankan kode
                                      melalui proses interpretasi
  -----------------------------------------------------------------------

------------------------------------------------------------------------

# 6. Latihan Dasar

Cobalah mengerjakan latihan berikut untuk memahami materi.

## 6.1 Latihan HTML

1.  Buat halaman web dengan judul "Profil Saya".
2.  Tambahkan nama dan deskripsi diri menggunakan paragraf.
3.  Tampilkan satu gambar.
4.  Buat daftar minimal tiga hobi.
5.  Tambahkan tautan menuju website yang kamu sukai.

## 6.2 Latihan Python

1.  Buat program untuk menampilkan nama dan umur.
2.  Buat program untuk menjumlahkan dua angka dari input pengguna.
3.  Buat percabangan untuk menentukan lulus atau tidak berdasarkan
    nilai.
4.  Buat perulangan untuk menampilkan angka 1 sampai 10.
5.  Buat fungsi untuk menghitung luas persegi panjang.

## 6.3 Latihan C++

1.  Buat program untuk menampilkan nama dan kelas.
2.  Buat program untuk menghitung luas persegi.
3.  Buat percabangan untuk menentukan bilangan ganjil atau genap.
4.  Buat perulangan untuk menampilkan angka 1 sampai 10.
5.  Buat fungsi untuk menjumlahkan dua bilangan.

------------------------------------------------------------------------

# 7. Penutup

HTML, Python, dan C++ memiliki fungsi dan karakteristik yang berbeda.
HTML menjadi dasar untuk menyusun halaman web, Python membantu membuat
program dengan sintaks yang mudah dipahami, sedangkan C++ memberikan
kemampuan untuk membangun program dengan kinerja tinggi.

Untuk pemula, pelajari konsep secara bertahap: pahami struktur kode,
variabel, tipe data, input-output, operator, percabangan, perulangan,
dan fungsi. Setelah memahami dasar-dasar tersebut, lanjutkan dengan
membuat proyek kecil agar pengetahuan dapat diterapkan secara langsung.
