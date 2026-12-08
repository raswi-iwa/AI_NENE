# Jobsheet 10 — Dasar Pemrograman PHP

> Hasil konversi dari PDF hasil pindai (16 halaman) menggunakan OCR. Tata letak, tabel, dan beberapa karakter pada kode mungkin tidak terbaca sempurna; periksa kembali kode sebelum dijalankan.

## Halaman 1

Jobsheet 10 - Dasar Pemrograman PHP Pemrograman Web

JOBSHEET 10

Dasar Pemrograman PHP

Pertemuan ke-

Capaian

Alokasi waktu

Nama

NIM

Kelas

Tanggal praktik

Nilai / paraf dosen

A. Tujuan

11

Sub-CPMK-10 (mendukung CPMK-3): Menulis program PHP dengan variabel,
tipe data, operator, percabangan, perulangan, dan fungsi.

150 menit pembelajaran terbimbing di laboratorium - 180 menit penugasan
terstruktur - 180 menit belajar mandiri

Setelah menyelesaikan jobsheet ini, mahasiswa mampu:

1. Menulis kode PHP sesuai aturan sintaks dan memakai tipe data yang tepat.

2. Membedakan operator aritmetika, perbandingan, dan logika, termasuk perbedaan == dan

3. Membuat percabangan dengan if, elseif, else, switch, dan match.

4, Membuat perulangan dengan for, while, do-while, dan foreach.

PRASYARAT

Jobsheet ini membutuhkan server lokal dari Jobsheet 9. Jalankan Apache di XAMPP Control Panel,
simpan setiap berkas di C: \xampp\htdocs \pemrograman -web \ jobsheet10\, lalu buka melalui
http: //localhost/pemrograman-web/jobsheet1@/nama-berkas. php.

B. Dasar Teori

B.1 Sekilas tentang PHP

PHP: Hypertext Preprocessor adalah bahasa skrip sisi server yang dapat disisipkan ke dalam HTML dan

banyak dipakai untuk membangun situs web dinamis serta sistem pengelola konten (CMS). Menurut

dokumentasi sejarah di php.net, PHP dirintis oleh Rasmus Lerdorf pada 1994 sebagai kumpulan

Universitas Negeri Makassar | Fakultas Teknik | Prodi Pendidikan Teknik Informatika dan Komputer 136

## Halaman 2

Jobsheet 10 - Dasar Pemrograman PHP Pemrograman Web

program untuk situs pribadinya, kemudian dirilis ke publik pada Juni 1995 dengan nama Personal

Home Page Tools.

Tahun | Tonggak

1994 Rasmus Lerdorf mulai menulis PHP untuk situs pribadinya.

1995 Kode sumber dirilis ke publik sebagai Personal Home Page Tools.

1996 PHP/FI: gabungan Personal Home Page dan FI (Forms Interpreter), pengolah data formulir.
1998 PHP 3.0 dirilis; namanya menjadi akronim rekursif PHP: Hypertext Preprocessor.

2026 Versi dengan dukungan aktif: PHP 8.4 dan 8.5; PHP 8.2 dan 8.3 hanya menerima perbaikan

keamanan.

B.2 Aturan Sintaks Dasar

a

1 Kode PHP ditulis di antara tag pembuka dan penutup <?php .. ?>

2 Setiap perintah diakhiri titik koma echo "Halo";

3 Variabel diawali tanda dolar dan peka huruf besar-kecil $nama dan $Nama berbeda
4 Komentar tidak dijalankan YA ath BT? ap “i

5 wae nilai; var_dump() menampilkan fyaip_ Gla TENTED) 3

CONTOH KODE (SINTAKS.PHP)

<?php
// komentar satu baris
# juga komentar satu baris
/* komentar
beberapa baris */

$nama
$Nama = // variabel yang berbeda
echo $nama; // menampilkan nilai

echo "<br>";
echo $Nama;
echo "<br>";
var_dump($nama); // menampilkan tipe dan nilai

HASIL

Andi
Budi
string(4) "Andi"

Gambar 10.1. Hasil sintaks.php

Universitas Negeri Makassar | Fakultas Teknik | Prodi Pendidikan Teknik Informatika dan Komputer

137

## Halaman 3

Jobsheet 10 - Dasar Pemrograman PHP

Pemrograman Web

Pada berkas yang seluruh isinya PHP, tag penutup ?> boleh dihilangkan. Banyak panduan gaya

menyarankan hal ini untuk mencegah spasi tak sengaja di akhir berkas ikut terkirim ke browser.

B.3 Variabel dan Tipe Data

Variabel menyimpan data. PHP menentukan tipe data secara otomatis berdasarkan nilai yang

diberikan. Tipe data yang paling sering dipakai adalah sebagai berikut.

string
int
float
bool
array

object

null

$nama = "Andi";

$umur = 20;

$ipk = 3.75;

$lulus = true;

$hobi = ["Kopi", "Teh"];

$m
$x = null;

new Mobil("Toyota") ;

CONTOH KODE (TIPE-DATA.PHP)

<?php

class Mobil

{

public string $merek;

public function __construct(string $merek)

{
t

$nama =
$umur
$ipk

$lulus
$hobi
$mobil =

$kosong =

$this->merek = $merek;

"Andi"; // string
20; // int
3.753 // float
true; // bool
["Kopi", "Teh"]; // array
new Mobil("Toyota"); // object
null; // null

echo "<pre>";

var_dump($nama, $umur, $ipk,

echo "</pre>";

Teks di dalam tanda kutip
Bilangan bulat

Bilangan desimal; pemisah desimal memakai
titik

Hanya bernilai true atau false
Kumpulan beberapa nilai
Wujud dari sebuah class

Variabel yang tidak memiliki nilai

$lulus, $hobi, $mobil, $kosong);

Universitas Negeri Makassar | Fakultas Teknik | Prodi Pendidikan Teknik Informatika dan Komputer 138

## Halaman 4

Jobsheet 10 - Dasar Pemrograman PHP Pemrograman Web

HASIL
string(4) "Andi"
int(20)
float(3.75)
bool(true)
array(2) {
[e]=>
string(4) "Kopi"
[a]=>
string(3) "Teh"
object(Mobil)#1 (1) {
"merek"]=>
string(6) "Toyota"
}
NULL
Gambar 10.2. Hasil var_dump untuk tujuh tipe data
a. String

String dengan kutip ganda membaca variabel di dalamnya, sedangkan kutip tunggal menampilkan teks
apa adanya. String digabungkan dengan operator titik (.), bukan tanda tambah. Isi array di dalam string
dibungkus kurung kurawal.
CONTOH KODE (STRING.PHP)

<?php

g$nama = "Andi";
gmhs = ["nilai" => 85];

echo "Halo, $nama!<br>"; // kutip ganda: variabel dibaca
echo ‘Halo, $nama!<br>'; // kutip tunggal: apa adanya
echo "Halo, " . $nama . "<br>"; // titik menggabungkan string
echo "Nilai: {$mhs[‘nilai']}<br>"; // isi array di dalam string
echo strlen($nama) . "<br>"; // panjang teks: 4
echo strtoupper($nama) ; // huruf kapital: ANDI
HASIL

Halo, Andi!

Halo, $nama!

Halo, Andi

Nilai: 85

4

ANDI

Gambar 10.3. Perbedaan kutip ganda, kutip tunggal, dan penggabungan string

b. Array

Array berindeks menyimpan nilai dengan indeks angka yang dimulai dari 0. Array asosiatif memakai
kunci berupa teks, sehingga data lebih mudah dibaca. Penulisan kurung siku [ ] adalah bentuk singkat
dari array().

CONTOH KODE (ARRAY.PHP)

<?php
// array berindeks

Universitas Negeri Makassar | Fakultas Teknik | Prodi Pendidikan Teknik Informatika dan Komputer 139

## Halaman 5

Jobsheet 10 - Dasar Pemrograman PHP Pemrograman Web

$hobi = ["Kopi", "Teh", "Jus"];
echo $hobi[@] . "<br>"; // Kopi
echo count(¢hobi) . "<br>"; // 3

// array asosiatif
$mhs = [
"nama" => "Andi",
“prodi" => "PTIK",
“nilai" => 85,

13
echo $mhs["nama"] . "<br>"; // Andi
$hobi[] = "Susu"; // menambah isi di akhir

echo "<pre>";
print_r($hobi) ;
echo "</pre>";

HASIL
Kopi
3
Andi
Array
[©] => Kopi
[1] => Teh
[2] => Jus
[3] => Susu
)
Gambar 10.4. Array berindeks, array asosiatif, dan print_r
c. Objek

Objek adalah wujud dari sebuah class. Class berisi properti (data) dan method (fungsi). Sejak PHP 8,
konstruktor wajib bernama __construct.

CONTOH KODE (OBJEK.PHP)

<?php
class Mobil

{
public string $merek;
public string $warna;

public function __construct(string $merek, string $warna)

{
$this->merek = $merek;
$this->warna = $warna;
}
public function info(): string
{
return "Mobil {$this->merek} berwarna {$this->warna}";
}

$m = new Mobil("Toyota", “putih"); // membuat objek

Universitas Negeri Makassar | Fakultas Teknik | Prodi Pendidikan Teknik Informatika dan Komputer 140

## Halaman 6

Jobsheet 10 - Dasar Pemrograman PHP

Pemrograman Web

echo $m->merek . "<br>";
echo $m->info();
HASIL
Toyota

// Toyota
// Mobil Toyota berwarna putih

Mobil Toyota berwarna putih

Gambar 10.5. Membuat objek dari class Mobil

B.4 Operator

a. Operator aritmetika dan penugasan

+ $x + $y 13

Penjumlahan

= Pengurangan

a Perkalian

/ Pembagian

% Sisa bagi (modulus)
**

Pangkat

Operator penugasan singkat seperti +=,

$x - $y 7

$x * $y 30

$x / $y 3,333...

$x % $y 1

$x ** $y 1000

-=, *=, dan .= mengubah nilai variabel sekaligus

menyimpannya kembali. Contoh: $total += 5; sama dengan $total = $total + 5;.

CONTOH KODE (ARITMETIKA.PHP)

<?php

$x = 10;

$y = 353

echo "$x » ($x + $y) . "<br>";
echo "$x ~ ($x - $y) . "<br>";
echo "$x ~ ($x * $y) . "<br>";
echo "$x + pound($x / $y, 2) . "<br>";
echo "$x " . ($x % $y) . "<br>";
echo "$x =". ($x ** $y) . "<br>";
g$total = 10;

g$total += 5; // 15

$total *= 2; // 30

echo "Total: $total<br>";

$teks = "Halo";
$teks .= " PTIK";
echo $teks;

Universitas Negeri Makassar | Fakultas Teknik | Prodi Pendidikan Teknik Informatika dan Komputer

141

## Halaman 7

Jobsheet 10 - Dasar Pemrograman PHP

Pemrograman Web

HASIL

10+3=13
10-3=7
10*3=30
10/3=3.33
10%3=1
10 ** 3= 1000
Total: 30
Halo PTIK

Gambar 10.6. Hasil operator aritmetika dan penugasan

b. Operator perbandingan

Operator perbandingan menghasilkan nilai true atau false.

= Sama nilainya (tipe boleh berbeda)

Sama nilai dan tipenya

!= atau <> Tidak sama nilainya

les Berbeda nilai atau tipenya

>, <, >=, <= Lebih besar, lebih kecil, dan seterusnya
<=> Spaceship: menghasilkan -1, 0, atau 1
?? Null coalescing: nilai cadangan bila null

CONTOH KODE (PERBANDINGAN.PHP)

<?php
echo "<pre>";

var_dump("10" 10); // true: nilainya sama
var_dump("10" 10); // false: tipenya berbeda
var_dump(5 != 3); // true

var_dump(5 <=> 3); // 1 (kiri lebih besar)
var_dump(3 <=> 5); // -1 (kiri lebih kecil)

g$alamat = null;
echo $alamat ?? "“Belum diisi"; // nilai cadangan
echo "</pre>";

HASIL

bool(true)
bool(false)
bool(true)
int(1)

int (-1)
Belum diisi

"10" 10 > true

"10" === 10> false

"10" !== 10> true
$nilai >= 55
5 <=> 331

$x ?? "kosong"

Gambar 10.7. Hasil operator perbandingan

Universitas Negeri Makassar | Fakultas Teknik | Prodi Pendidikan Teknik Informatika dan Komputer 142

## Halaman 8

Jobsheet 10 - Dasar Pemrograman PHP Pemrograman Web

== ATAU ===?

Operator == mengubah tipe data sebelum membandingkan, sehingga hasilnya kadang mengejutkan.
Biasakan memakai === agar nilai dan tipe sama-sama diperiksa. Perilaku == juga berubah di PHP 8: @
== "a" kini bernilai false, padahal di PHP 7 bernilai true.

c. Operator logika serta increment dan decrement

Nama Bernilai true bila...

&& dan (and) kedua kondisi benar
l| atau (or) salah satu kondisi benar
! bukan (not) kondisinya salah
xor salah satu saja tepat satu kondisi benar
a
+4+$x Pre-increment: tambah 1, lalu pakai nilainya
$xt+ Post-increment: pakai nilainya, lalu tambah 1
--$x Pre-decrement: kurangi 1, lalu pakai nilainya
$x-- Post-decrement: pakai nilainya, lalu kurangi 1

CONTOH KODE (LOGIKA.PHP)

<?php
$nilai = 80;
$hadir = 70;

echo "<pre>";

var_dump($nilai >= 55 && $hadir >= 75);  // false: kehadiran kurang
var_dump($nilai 55 || $hadir >= 75); // true

var_dump(!($nilai >= 55)); // false

$i = 55

echo $i++ . "\n"; // 5, lalu $i menjadi 6

echo ++$i . "\n"; // $i menjadi 7, lalu ditampilkan 7
echo "</pre>";

HASIL
bool( false)
bool (true)
bool (false)
5

7

Gambar 10.8. Hasil operator logika dan increment

Universitas Negeri Makassar | Fakultas Teknik | Prodi Pendidikan Teknik Informatika dan Komputer 143

## Halaman 9

Jobsheet 10 - Dasar Pemrograman PHP Pemrograman Web

B.5 Percabangan

a. if, elseif, dan else
if menjalankan blok kode bila kondisinya benar. elseif diperiksa bila kondisi sebelumnya salah dan
boleh ditulis lebih dari satu. else bersifat opsional dan dijalankan bila semua kondisi salah. Contoh
berikut menampilkan salam sesuai jam dalam zona waktu WITA.
CONTOH KODE (IF.PHP)

<?php

date_default_timezone_set("Asia/Makassar") ;
$jam = (int) date("H"); // jam @-23 sebagai angka

if ($jam < 10) {

$salam = "Selamat pagi";
} elseif ($jam < 15) {

$salam = "Selamat siang";
} elseif ($jam < 18) {

gsalam = "Selamat sore";
} else {

gsalam = "Selamat malam";

}

echo "Pukul $jam WITA: $salam";

HASIL

Pukul 21 WITA: Selamat malam

Gambar 10.9. Hasil if.php (bergantung pada jam saat dijalankan)

pune Penjelasan

date_default_timezone_set("Asia/Ma Mengatur zona waktu ke WITA; setelan bawaan XAMPP
kassar") tidak memakai waktu Indonesia

Mengubah jam berbentuk teks, misalnya "09", menjadi

(int) date("H") angka 9 agar dibandingkan sebagai bilangan

b. switch
switch membandingkan satu nilai dengan beberapa kemungkinan (case). Setiap case diakhiri break;
tanpa break, case berikutnya ikut dijalankan. Dua case yang ditulis berurutan tanpa isi, seperti "Sabtu"

dan "Minggu", berbagi blok yang sama.
CONTOH KODE (SWITCH.PHP)

<?php
$hari = "Minggu";

switch ($hari) {
case "Sabtu":
case "Minggu":
echo "$hari: libur";
break;

Universitas Negeri Makassar | Fakultas Teknik | Prodi Pendidikan Teknik Informatika dan Komputer 144

## Halaman 10

Jobsheet 10 - Dasar Pemrograman PHP Pemrograman Web

case "Jumat":
echo "$hari: kuliah sampai siang";

break;
default:
echo "$hari: kuliah";
}
HASIL

Minggu: libur

Gambar 10.10. Hasil switch.php

c. match (PHP 8)
match adalah percabangan ringkas yang diperkenalkan di PHP 8.0. Berbeda dengan switch, match
membandingkan dengan ===, mengembalikan nilai, dan tidak memerlukan break. Jika tidak ada

lengan yang cocok dan tidak ada default, program berhenti dengan UnhandledMatchError.
CONTOH KODE (MATCH.PHP)

<?php

$nilai = 78;

$huruf = match (true) {
$nilai >= 85 => "A",
$nilai >= 70 => "B",
$nilai >= 55 => "C",
default => "D",

35

echo "Nilai $nilai mendapat huruf $huruf";
HASIL
Nilai 78 mendapat huruf B
Gambar 10.11. Hasil match.php

B.6 Perulangan

Setiap perulangan membutuhkan tiga unsur: titik awal, syarat berhenti, dan langkah yang

mendekatkannya ke syarat itu. Tanpa langkah, perulangan tidak pernah berhenti dan halaman terus

memuat.
for for (awal; syarat; langkah) { .. } Jumlah ulangan sudah diketahui
+ . Ulangan bergantung pada syarat yang
hil hil t we
airs Lintle (Gyre) } diperiksa lebih dulu
do-while do { .. } while (syarat) ; Isi harus dijalankan minimal satu kali
foreach foreach ($array as $nilai) { .. } Mengolah setiap isi array

Universitas Negeri Makassar | Fakultas Teknik | Prodi Pendidikan Teknik Informatika dan Komputer 145

## Halaman 11

Jobsheet 10 - Dasar Pemrograman PHP Pemrograman Web

CONTOH KODE (PERULANGAN.PHP)

<?php

// for: jumlah ulangan diketahui

for ($i = 1; $i <= 5; $i++) {
echo $i . " "5

}

echo "<br>";

// while: syarat diperiksa lebih dulu
g$no = 1;
while ($no <= 3) {
echo "Baris $no ";
$not++; // tanpa ini perulangan tidak berhenti

}

echo "<br>";

// do-while: isi dijalankan minimal satu kali
$n = 10;
do {
echo “Dijalankan sekali walaupun syarat salah";
} while ($n < 5);

HASIL

12345
Baris 1 Baris 2 Baris 3
Dijalankan sekali walaupun syarat salah

Gambar 10.12. Hasil for, while, dan do-while
LATIHAN: TEMUKAN KESALAHANNYA

<?php

$no=1;

While($no>10){
echo ‘ini while';

}

For($I=1; $1>10; $I++){
Echo ‘ini for';

}

>>

KELUARAN

(tidak ada keluaran: isi perulangan tidak pernah dijalankan)

foreach
foreach adalah perulangan khusus untuk array dan merupakan cara paling umum menampilkan

sekumpulan data. Bentuk $kunci => $nilai dipakai untuk array asosiatif.
CONTOH KODE (FOREACH.PHP)

<?php

Universitas Negeri Makassar | Fakultas Teknik | Prodi Pendidikan Teknik Informatika dan Komputer 146

## Halaman 12

Jobsheet 10 - Dasar Pemrograman PHP Pemrograman Web

$hobi = ["Membaca", "Desain web", "Bulu tangkis"];

echo "<ul>";

foreach ($hobi as $h) {
echo "<li>$h</1li>";

}

echo "</ul>";
$mhs = ["nama" => "Andi", "prodi" => "PTIK", “angkatan" => 2026];

foreach ($mhs as $kunci => $nilai) {
echo “$kunci: $nilai<br>";

}

HASIL

+ Membaca
+ Desain web
+ Bulu tangkis

nama: Andi
prodi: PTIK
angkatan: 2026

Gambar 10.13. Hasil foreach.php

B.7 Contoh Terpadu: Rekap Nilai

Contoh berikut menggabungkan seluruh materi: array asosiatif di dalam array, perulangan for untuk
menghitung rata-rata, foreach untuk menampilkan baris tabel, match untuk menentukan huruf mutu,
dan operator ternary syarat ? nilail : nilai2 sebagai bentuk singkat if-else yang menghasilkan

nilai. Nama dan nilai bersifat fiktif.
CONTOH KODE (NILAI.PHP)

<?php

$daftar = [
"nama" => “Andi”,
["nama" => "Budi",
["nama" => "Citra",
"nama" => "Dewi",
["nama" => "Eka",  "nilai" => 63],

3

// menghitung rata-rata dengan perulangan for
g$jumlah = @;
for ($i = @; $i < count($daftar); $i++) {
$jumlah += $daftar[$i]["nilai"];
}
$rata = $jumlah / count($daftar);
P>
<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="UTF-8">
<title>Rekap Nilai</title>
<style>

Universitas Negeri Makassar | Fakultas Teknik | Prodi Pendidikan Teknik Informatika dan Komputer 147

## Halaman 13

Jobsheet 10 - Dasar Pemrograman PHP Pemrograman Web

body { font-family: system-ui, Arial, sans-serif; margin: 24px; }
table { border-collapse: collapse; }
th, td { border: 1px solid #9CA3AF; padding: 6px 14px; }
th { background: #15203A; color: #FFFFFF; }
</style>
</head>
<body>
<h2>Rekap Nilai Pemrograman Web</h2>
<table>
<tr><th>No</th><th>Nama</th><th>Nilai</th><th>Huruf</th><th>Keterangan</th></tr>
<?php foreach ($daftar as $i => $m): ?>
<?php
$huruf = match (true) {
$m["nilai"] >= 85 =>
$m["nilai"] >= 70 =>
$m["nilai"] >= 55 =>

"A",

default => "D",
33
$ket = $m["nilai"] >= 55 ? “Lulus" : "Mengulang";
?>
<tr>

<td><?= $i + 1 ?></td>
<td><?= htmlspecialchars($m["nama"]) ?></td>
<td><?= $m["nilai"] ?></td>
<td><?= $huruf ?></td>
<td><?= $ket ?></td>
</tr>
<?php endforeach; ?>
</table>
<p>Rata-rata kelas: <?= number_format($rata, 2, ",", ".") ?></p>
</body>
</html>

HASIL

i Pemrograman Web

Nilai | Huruf | Keterangan

1 Andi 88 A Lulus
2 Budi 74 B Lulus
3 Citra 52 D Mengulang
4 Dewi 91 A Lulus
5 Eka 63 Cc Lulus

Rata-rata kelas: 73,60

Gambar 10.14. Rekap nilai yang dihasilkan nilai.php

Universitas Negeri Makassar | Fakultas Teknik | Prodi Pendidikan Teknik Informatika dan Komputer 148

## Halaman 14

Jobsheet 10 - Dasar Pemrograman PHP Pemrograman Web

B.8 Membaca Pesan Galat

Pesan atau gejala Penyebab

Lupa titik koma atau ada kurung _—_ Periksa baris yang disebut dan baris

rbai

Parse error: syntax error

kurawal berlebih sebelumnya
Warning: Undefined variable Ejaan atau huruf besar-kecil $nama dan $Nama adalah dua
SNama nama variabel berbeda variabel berbeda

Menulis = (penugasan) di dalam

Kondisi if selalu benar if Gunakan == atau ===
i

Perulangan tidak pernah

Halaman terus memuat .
berhenti

Pastikan ada langkah seperti $i++

TypeError: Unsupported operand = Memakai + untuk

Gabungkan teks dengan titik (.
types: string + int menggabungkan teks 8 8 (-)

date_default_timezone_set(

Jam tidak sesuai WITA Zona waktu masih bawaan Dana 7
Asia/Makassar" )

Pesan pada tabel adalah pesan asli PHP 8.3. Untuk parse error, letak kesalahan sering berada satu baris

sebelum baris yang disebutkan.

C. Alat dan Bahan

1. Komputer dengan XAMPP terpasang dan Apache dapat dijalankan (Jobsheet 9).
2. Editor kode Visual Studio Code dengan ekstensi PHP Intelephense.
3. Browser modern: Google Chrome, Mozilla Firefox, atau Microsoft Edge.

4. Manual resmi PHP (https://www.php.net/manual/en/) sebagai rujukan.

D. Langkah Kerja

1. Siapkan alat praktik dan patuhi tata tertib serta keselamatan dan kesehatan kerja (K3)
laboratorium.

2. Jalankan Apache melalui XAMPP Control Panel. MySQL belum diperlukan pada jobsheet ini.
3. Buat folder C: \xampp\htdocs\pemrograman-web\jobsheet10\.

4. Ketik ulang setiap contoh pada bagian B dalam berkas terpisah sesuai nama berkas yang
tercantum.

5. Buka setiap berkas melalui http: //localhost/pemrograman-web/jobsheet1@/nama-
berkas.php dan bandingkan hasilnya dengan gambar pada jobsheet.

6. Ubah nilai variabel pada contoh (misalnya nilai, jam, atau hari) dan amati perubahan hasilnya.

7. Kerjakan tugas pada bagian E, lalu simpan seluruh berkas di folder jobsheet10.

Universitas Negeri Makassar | Fakultas Teknik | Prodi Pendidikan Teknik Informatika dan Komputer 149

## Halaman 15

Jobsheet 10 - Dasar Pemrograman PHP Pemrograman Web

STRUKTUR FOLDER

C:\xampp\htdocs\

pemrograman-web\

L_ jobsheet10\
sintaks.php
tipe-data.php
string.php, array.php, objek.php
aritmetika.php, perbandingan.php, logika.php
if.php, switch.php, match.php
perulangan.php, foreach.php
nilai.php
tugas\

=

E. Tugas

Buat tiga berkas berikut di folder jobsheet10\tugas\.

Berkas Ketentuan

Satu variabel untuk setiap tipe data (string, int, float, bool, array, object, null).

ipe- -ph
EnpESabaReDe Tampilkan dengan var_dump() di dalam <pre>.

Tabel HTML berisi hasil operator aritmetika, perbandingan (termasuk == dan

operator.ph
P pnp ===), dan logika untuk dua angka pilihan Anda.
Rekap nilai minimal 5 mahasiswa fiktif dalam array asosiatif. Tampilkan dengan
nilai.ph foreach dalam tabel HTML; tentukan huruf mutu dengan if atau match;
“PnP tampilkan predikat (misalnya "Sangat baik") dengan switch; hitung rata-rata
kelas dengan for atau while.
ETIKA DATA

Gunakan nama dan nilai fiktif. Jangan memakai nama atau nilai asli teman sekelas.

Sistematika laporan

fe

1. Pendahuluan Tujuan praktik.
2. Implementasi Kode setiap berkas beserta penjelasan bagian pentingnya.
3. Hasil Tangkapan layar hasil setiap berkas di browser.

Pesan galat yang ditemui selama praktik, penyebabnya, dan cara

4. Galat dan perbaikan an
memperbaikinya.

5. Kesimpulan Hal yang dipelajari dari praktik ini.

Universitas Negeri Makassar | Fakultas Teknik | Prodi Pendidikan Teknik Informatika dan Komputer 150

## Halaman 16

Jobsheet 10 - Dasar Pemrograman PHP Pemrograman Web

F. Rubrik Penilaian

1

2

No Aspek yang di Bobot
tipe-data.php: ketujuh tipe data benar dan tampil dengan var_dump 15%
operator.php: hasil operator benar dan tersaji dalam tabel HTML 20%
nilai.php: array asosiatif, foreach, if/match, switch, dan perhitungan rata-rata 35%
Kerapian kode: indentasi, nama variabel bermakna, komentar 10%
Laporan lengkap, termasuk galat dan perbaikannya 20%
Jumlah 100%

G. Referensi

The PHP Group. History of PHP. https://www.php.net/manual/en/history.php.php
The PHP Group. Types. https://www.php.net/manual/en/language.types.php
The PHP Group. Operators. https://www.php.net/manual/en/language.operators.php

The PHP Group. Control Structures. https://www.php.net/manual/en/language.control-
structures.php

The PHP Group. match. https://www.php.net/manual/en/control-structures.match.php

The PHP Group. Supported Versions. https://www.php.net/supported-versions.php (diakses
Oktober 2026)

PHP The Right Way. https://phptherightway.com

Universitas Negeri Makassar | Fakultas Teknik | Prodi Pendidikan Teknik Informatika dan Komputer 151
