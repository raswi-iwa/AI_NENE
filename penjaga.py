"""Penjaga: lapisan aturan Python di depan mini-GPT.

Tugasnya:
  1. Menjawab jam dan tanggal dari jam komputer (model tidak punya jam).
  2. Menolak pertanyaan yang tidak mirip data latih, daripada dijawab ngawur.
  3. Membetulkan salah ketik: pertanyaan diganti ke pertanyaan latih terdekat
     sebelum diberikan ke model.
Hanya memakai pustaka standar Python.
"""
import difflib
import re
from datetime import datetime

TEMPLATE = ("apa itu", "apa pengertian", "jelaskan", "ceritakan tentang")  # sama dengan data.py

# kata awal pertanyaan lain -> template terdekat yang ada di data latih
ALIAS = {
    "apa yang dimaksud dengan": "apa itu",
    "apa maksud dari": "apa itu",
    "apa arti": "apa itu",
    "jelaskan apa itu": "jelaskan",
    "jelaskan tentang": "jelaskan",
    "tolong jelaskan": "jelaskan",
    "definisi": "apa pengertian",
    "pengertian": "apa pengertian",
}
PREFIX = {t: t for t in TEMPLATE}
PREFIX.update(ALIAS)
_POLA_PREFIX = re.compile(
    r"^(" + "|".join(sorted(map(re.escape, PREFIX), key=len, reverse=True)) + r")\s+(.+)$"
)

_POLA_WAKTU = re.compile(
    r"\b(jam|pukul)\s*berapa\b|\bwaktu\s+sekarang\b|\bcek\s+waktu\b|\b(kasih|beri)\s*(tahu|tau)\s+jam\b"
)
_POLA_TANGGAL = re.compile(r"\btanggal\s*berapa\b|\bhari\s*apa\b|\btanggal\s+hari\s+ini\b")

HARI = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]
BULAN = ["Januari", "Februari", "Maret", "April", "Mei", "Juni", "Juli",
         "Agustus", "September", "Oktober", "November", "Desember"]

PESAN_UMUM = ('Maaf, aku kurang paham maksudmu. Coba tanya seperti "apa itu array", '
              '"apa pengertian python", atau sapa aku dengan "halo".')
PESAN_KOSONG = 'Mau tanya apa? Contoh: "apa itu array".'


class Penjaga:
    def __init__(self, pertanyaan, ambang=0.8, ambang_obrolan=0.88):
        self.semua = sorted(set(pertanyaan))
        self.set_semua = set(self.semua)
        self.ambang = ambang                  # untuk nama topik (salah ketik boleh lebih longgar)
        self.ambang_obrolan = ambang_obrolan  # untuk kalimat obrolan (lebih ketat: 'sedih' != 'sehat')
        topik = set()
        for q in self.semua:
            for t in TEMPLATE:
                if q.startswith(t + " "):
                    topik.add(q[len(t) + 1:])
        self.topik = sorted(topik)
        self.set_topik = set(self.topik)

    def _dekat(self, teks, kandidat, himpunan, cutoff):
        """Kandidat terdekat. Teks pendek harus persis sama (agar 'ha' tidak dianggap 'hai')."""
        if teks in himpunan:
            return teks
        if len(teks) <= 4:
            return None
        hasil = difflib.get_close_matches(teks, kandidat, n=1, cutoff=cutoff)
        return hasil[0] if hasil else None

    def periksa(self, q, sekarang=None):
        """q sudah dinormalisasi (huruf kecil, tanpa tanda baca akhir).
        Mengembalikan (aksi, teks):
          ("jawab", teks)  -> tampilkan teks langsung
          ("tolak", teks)  -> tampilkan penolakan sopan
          ("model", q2)    -> beri q2 (pertanyaan latih terdekat) ke mini-GPT
        """
        if _POLA_WAKTU.search(q):
            t = sekarang or datetime.now()
            return "jawab", f"Sekarang pukul {t:%H.%M}."
        if _POLA_TANGGAL.search(q):
            t = sekarang or datetime.now()
            return "jawab", f"Hari ini {HARI[t.weekday()]}, {t.day} {BULAN[t.month - 1]} {t.year}."

        if q in self.set_semua:
            return "model", q
        if q in PREFIX:
            return "tolak", PESAN_KOSONG

        m = _POLA_PREFIX.match(q)
        if m:
            template, topik = PREFIX[m.group(1)], m.group(2)
            cocok = self._dekat(topik, self.topik, self.set_topik, self.ambang)
            if cocok:
                return "model", f"{template} {cocok}"
            return "tolak", (f'Maaf, aku belum mempelajari "{topik}". '
                             'Coba tanya topik lain dari materiku, misalnya "apa itu array".')

        if q in self.set_topik:                      # user hanya mengetik nama topik
            return "model", f"apa itu {q}"
        cocok = self._dekat(q, self.semua, self.set_semua, self.ambang_obrolan)
        if cocok:
            return "model", cocok
        return "tolak", PESAN_UMUM
