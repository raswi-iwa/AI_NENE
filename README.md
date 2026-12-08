# AI_NENE

## Instalasi dan Penggunaan

### 1. Persyaratan Sistem

- Linux atau sistem operasi yang mendukung Python.
- Python 3.10 atau lebih baru.
- Git.
- CPU untuk menjalankan dan melatih model.
- Koneksi internet untuk instalasi dependensi.

### 2. Clone Repository

```bash
git clone https://github.com/raswi-iwa/AI_NENE.git
cd AI_NENE
```

### 3. Membuat Virtual Environment

```bash
python -m venv .venv
```

Aktifkan virtual environment:

**Linux:**
```bash
source .venv/bin/activate
```

**Windows:**
```powershell
.venv\Scripts\activate
```

### 4. Instalasi Dependensi

Perbarui pip:

```bash
python -m pip install --upgrade pip
```

Instal PyTorch versi CPU:

```bash
pip install torch --index-url https://download.pytorch.org/whl/cpu
```

Instal dependensi lainnya:

```bash
pip install numpy scikit-learn
```

### 5. Menyiapkan Data Pengetahuan

Pastikan struktur data pengetahuan tersedia:

```text
AI_NENE/
├── pengetahuan/
│   ├── dasar_coding.md
│   ├── jaringan-saraf.md
│   └── jobsheet.md
├── dataset.md
└── chat.py
```

Data pengetahuan digunakan sebagai sumber materi pembelajaran Nene.

### 6. Melatih Model

Jalankan skrip pelatihan Nene yang tersedia di repository untuk menyusun korpus dan melatih model mini-GPT.

Pelatihan menggunakan CPU dengan konfigurasi 2.500 langkah dan menghasilkan file bobot model `nene.pt`.

### 7. Menjalankan Nene

Setelah model berhasil dilatih dan file bobot tersedia, jalankan:

```bash
python chat.py
```

Nene siap digunakan untuk menjawab pertanyaan berdasarkan data pengetahuan yang tersedia.

### 8. Menonaktifkan Virtual Environment

Setelah selesai menggunakan Nene:

```bash
deactivate
```

---

## Teknologi yang Digunakan

- **Python:** Bahasa pemrograman utama.
- **PyTorch:** Implementasi dan pelatihan mini-GPT.
- **NumPy:** Pengolahan numerik dan jaringan saraf pembanding.
- **Scikit-learn:** Pemrosesan teks dan klasifikasi.
- **Mini-GPT:** Model bahasa berbasis Transformer Decoder-only.

## Catatan

- Nene dirancang untuk berjalan secara lokal menggunakan CPU.
- Pengetahuan model terbatas pada dataset dan berkas materi yang disediakan.
- Penambahan materi baru dilakukan melalui berkas Markdown pada folder `pengetahuan/`.
- Untuk memperbarui kemampuan model bahasa, lakukan penyusunan korpus dan pelatihan ulang sesuai skrip proyek.

