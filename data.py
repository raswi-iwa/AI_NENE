"""Menyusun korpus latih mini-GPT dari folder pengetahuan/ dan dataset.md.

Format setiap contoh (satu 'percakapan'):
    T: <pertanyaan>
    J: <jawaban><AKHIR>
AKHIR adalah karakter khusus penanda 'jawaban selesai', supaya model belajar
kapan harus berhenti menulis.
"""
import random
import re
from pathlib import Path


AKHIR = "\x03"
MAKS_JAWAB = 250
NAMA_USER = "Riswa"
NAMA_ASISTEN = "Nene"

TEMPLATE_TANYA = ["apa itu {j}", "jelaskan {j}", "apa pengertian {j}", "ceritakan tentang {j}"]


def potong(isi, maks):
    """Potong teks ke maks karakter, usahakan berhenti di akhir kalimat."""
    if len(isi) <= maks:
        return isi
    sisa = isi[:maks]
    akhir = max(sisa.rfind(". "), sisa.rfind("\n"))
    if akhir > maks * 0.5:
        sisa = sisa[:akhir + 1]
    return sisa.rstrip() + " ..."


def baca_file_md(path):
    """Pecah file markdown menjadi bagian-bagian berdasarkan judul (#, ##, ...)."""
    bagian, judul, baris_isi = [], path.stem, []

    def simpan():
        isi = "\n".join(baris_isi).strip()
        if isi:
            bagian.append({"file": path.name, "judul": judul, "isi": isi})

    for baris in path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^#{1,6}\s+(.*\S)\s*$", baris)
        if m:
            simpan()
            judul, baris_isi = m.group(1).strip(), []
        else:
            baris_isi.append(baris)
    simpan()
    return bagian


def norm_tanya(teks):
    """Normalisasi pertanyaan; dipakai SAMA PERSIS saat latihan dan saat chat."""
    teks = teks.lower().strip()
    teks = re.sub(r"[?!.]+$", "", teks)
    return re.sub(r"\s+", " ", teks)


def contoh(tanya, jawab):
    return f"T: {norm_tanya(tanya)}\nJ: {jawab.strip()}{AKHIR}\n"


def bersih_judul(judul):
    judul = re.sub(r"^\d+(\.\d+)*\.?\s*", "", judul).strip()
    return re.sub(r"^pengertian\s+", "", judul, flags=re.I)


def bersih_isi(isi):
    isi = re.sub(r"^-{3,}\s*$", "", isi, flags=re.M)
    return re.sub(r"\n{2,}", "\n", isi).strip()


def dari_pengetahuan(root):
    grup = []
    for path in sorted((root / "pengetahuan").glob("*.md")):
        for b in baca_file_md(path):
            judul = bersih_judul(b["judul"])
            isi = bersih_isi(b["isi"])
            if not judul or len(isi) < 30:
                continue
            jawab = potong(isi, MAKS_JAWAB)
            grup.append([contoh(t.format(j=judul), jawab) for t in TEMPLATE_TANYA])
    return grup


def dari_dataset(root):
    """Baca dataset.md (pola -> jawaban) menjadi contoh percakapan."""
    path = root / "dataset.md"
    if not path.exists():
        return []
    intents, tag, bagian = {}, None, None
    for baris in path.read_text(encoding="utf-8").splitlines():
        baris = baris.strip()
        if baris.startswith("## "):
            bagian = baris[3:].strip().lower()
        elif baris.startswith("# "):
            tag, bagian = baris[2:].strip(), None
            intents[tag] = {"contoh": [], "jawaban": []}
        elif baris[:2] in ("- ", "* ", "+ ") and tag and bagian in ("contoh", "jawaban"):
            intents[tag][bagian].append(baris[2:].strip())
    grup = []
    for isi in intents.values():
        jawaban = []
        for j in isi["jawaban"]:
            j = j.replace("{nama}", NAMA_USER).replace("{asisten}", NAMA_ASISTEN)
            if "{" not in j:          # lewati jawaban yang butuh data dinamis (jam, tanggal, dll)
                jawaban.append(j)
        if not jawaban:
            continue
        for i, p in enumerate(isi["contoh"]):
            grup.append([contoh(p, jawaban[i % len(jawaban)])])
    return grup


def bangun_data(root, val_persen=0.1, seed=42):
    """Mengembalikan (teks_latih, teks_validasi). Pemisahan per-grup agar
    variasi pertanyaan dari materi yang sama tidak bocor ke data validasi."""
    grup = dari_pengetahuan(root) + dari_dataset(root)
    if not grup:
        raise SystemExit("Tidak ada data. Pastikan folder pengetahuan/ dan dataset.md ada di sebelah file ini.")
    rng = random.Random(seed)
    rng.shuffle(grup)
    n_val = max(1, int(len(grup) * val_persen))
    val, latih = grup[:n_val], grup[n_val:]

    def gabung(g):
        semua = [c for isi in g for c in isi]
        rng.shuffle(semua)
        return "".join(semua)

    return gabung(latih), gabung(val)


def pertanyaan_dikenal(root):
    """Semua pertanyaan (sudah dinormalisasi) yang ada di data latih."""
    hasil = set()
    for g in dari_pengetahuan(root) + dari_dataset(root):
        for c in g:
            m = re.match(r"T: (.*)\n", c)
            if m:
                hasil.add(m.group(1))
    return sorted(hasil)


def bangun_kosakata(teks):
    return sorted(set(teks) | {AKHIR})


if __name__ == "__main__":
    latih, val = bangun_data(Path(__file__).parent)
    kosakata = bangun_kosakata(latih + val)
    print(f"karakter latih     : {len(latih):,}")
    print(f"karakter validasi  : {len(val):,}")
    print(f"ukuran kosakata    : {len(kosakata)}")
    print("--- contoh ---")
    print(latih[:400])
