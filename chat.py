"""Chat dengan Nene (mini-GPT) yang sudah dilatih.

Jalankan:  python chat.py
Ketik 'keluar' untuk berhenti.
Opsi:      --tanpa_penjaga  -> model mentah tanpa filter (untuk membandingkan di laporan)
"""
import argparse
from pathlib import Path

import torch

from data import AKHIR, norm_tanya, pertanyaan_dikenal
from model import GPT, Config
from penjaga import Penjaga


def muat(path):
    ckpt = torch.load(path, map_location="cpu")
    model = GPT(Config(**ckpt["cfg"]))
    model.load_state_dict(ckpt["model"])
    model.eval()
    # checkpoint baru menyimpan daftar pertanyaan latih; checkpoint lama dibaca dari folder data
    pertanyaan = ckpt.get("pertanyaan") or pertanyaan_dikenal(Path(__file__).parent)
    return model, ckpt["itos"], ckpt.get("val_loss"), pertanyaan


def jawab_model(model, stoi, itos, pertanyaan, temperature, top_k, maks_token):
    prompt = f"T: {norm_tanya(pertanyaan)}\nJ:"
    ids = [stoi[c] for c in prompt if c in stoi]  # karakter di luar kosakata dilewati
    if not ids:
        return "(pertanyaan memakai karakter yang tidak dikenal model)"
    idx = torch.tensor([ids], dtype=torch.long)
    keluar = model.generate(idx, maks_token, temperature, top_k, stop_id=stoi[AKHIR])
    teks = "".join(itos[i] for i in keluar[0].tolist()[len(ids):])
    return teks.split(AKHIR)[0].strip()


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--model", default="nene.pt")
    p.add_argument("--temp", type=float, default=0.3, help="rendah = konservatif, tinggi = kreatif")
    p.add_argument("--top_k", type=int, default=20)
    p.add_argument("--maks_token", type=int, default=280)
    p.add_argument("--tanpa_penjaga", action="store_true", help="matikan filter (model mentah)")
    a = p.parse_args()

    if not Path(a.model).exists():
        raise SystemExit(f"{a.model} belum ada. Jalankan dulu: python train.py")
    model, itos, val_loss, pertanyaan = muat(a.model)
    stoi = {c: i for i, c in enumerate(itos)}
    penjaga = None if a.tanpa_penjaga else Penjaga(pertanyaan)
    info = f", val loss {val_loss:.3f}" if val_loss is not None else ""
    mode = "model mentah" if a.tanpa_penjaga else "dengan penjaga"
    print(f"Nene siap ({model.jumlah_parameter():,} parameter{info}; {mode}). "
          "Ketik 'keluar' untuk berhenti.\n")

    while True:
        try:
            q = input("Kamu : ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if not q:
            continue
        if q.lower() in ("keluar", "exit", "quit"):
            break
        qn = norm_tanya(q)
        if penjaga is None:
            aksi, isi = "model", qn
        else:
            aksi, isi = penjaga.periksa(qn)
        if aksi == "model":
            isi = jawab_model(model, stoi, itos, isi, a.temp, a.top_k, a.maks_token)
        print("Nene:", isi, "\n")


if __name__ == "__main__":
    main()
