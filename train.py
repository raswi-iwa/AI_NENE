"""Melatih Nene (mini-GPT) dari nol di CPU.

Jalankan:  python train.py
nene.pt         = model TERBARU (dipakai chat.py). Untuk chatbot yang menjawab dari materinya
                  sendiri, model yang paling lama dilatih adalah yang paling hafal, jadi paling tepat.
nene_terbaik.pt = model dengan loss validasi terendah (hanya untuk perbandingan di laporan).
Ctrl+C boleh kapan saja (setelah langkah 250); nene.pt tetap berisi model terbaru.
"""
import argparse
import math
import os
import random
import time
from dataclasses import asdict
from pathlib import Path

import torch

from data import bangun_data, bangun_kosakata, pertanyaan_dikenal
from model import GPT, Config


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--steps", type=int, default=2500)
    p.add_argument("--batch", type=int, default=16)
    p.add_argument("--block", type=int, default=320)
    p.add_argument("--layers", type=int, default=4)
    p.add_argument("--embd", type=int, default=128)
    p.add_argument("--heads", type=int, default=4)
    p.add_argument("--lr", type=float, default=1e-3)
    p.add_argument("--eval_tiap", type=int, default=250)
    p.add_argument("--out", default="nene.pt")
    a = p.parse_args()

    torch.manual_seed(42)
    random.seed(42)
    torch.set_num_threads(os.cpu_count() or 1)

    teks_latih, teks_val = bangun_data(Path(__file__).parent)
    itos = bangun_kosakata(teks_latih + teks_val)
    stoi = {c: i for i, c in enumerate(itos)}

    def enc(s):
        return torch.tensor([stoi[c] for c in s], dtype=torch.long)

    latih, val = enc(teks_latih), enc(teks_val)
    if len(val) <= a.block + 1:
        raise SystemExit("Data validasi terlalu pendek untuk block_size ini. Kecilkan --block.")

    cfg = Config(vocab_size=len(itos), block_size=a.block, n_layer=a.layers,
                 n_head=a.heads, n_embd=a.embd)
    model = GPT(cfg)
    print(f"parameter: {model.jumlah_parameter():,} | kosakata: {len(itos)} | "
          f"data latih: {len(latih):,} karakter | validasi: {len(val):,}")

    opt = torch.optim.AdamW(model.parameters(), lr=a.lr, weight_decay=0.1, betas=(0.9, 0.95))
    warmup = 100

    def lr_at(step):
        if step < warmup:
            return a.lr * (step + 1) / warmup
        t = (step - warmup) / max(1, a.steps - warmup)
        return a.lr * (0.1 + 0.9 * 0.5 * (1 + math.cos(math.pi * t)))

    def ambil_batch(data):
        ix = torch.randint(len(data) - a.block - 1, (a.batch,))
        x = torch.stack([data[i:i + a.block] for i in ix])
        y = torch.stack([data[i + 1:i + a.block + 1] for i in ix])
        return x, y

    @torch.no_grad()
    def taksir():
        model.eval()
        hasil = []
        for data in (latih, val):
            total = 0.0
            for _ in range(20):
                x, y = ambil_batch(data)
                total += model(x, y)[1].item()
            hasil.append(total / 20)
        model.train()
        return hasil

    # nene.pt          = model TERBARU (dipakai chat.py)
    # nene_terbaik.pt  = model dengan loss validasi terendah (loss val diukur pada materi yang
    #                    TIDAK dilatih, jadi tidak cocok sebagai ukuran kualitas chatbot ini)
    path_terbaik = a.out.replace(".pt", "_terbaik.pt")
    pertanyaan = pertanyaan_dikenal(Path(__file__).parent)  # dipakai penjaga di chat.py

    def simpan(path, step, vl):
        torch.save({"model": model.state_dict(), "cfg": asdict(cfg), "itos": itos,
                    "step": step, "val_loss": vl, "pertanyaan": pertanyaan}, path)

    terbaik, langkah_terbaik, langkah_simpan = float("inf"), 0, 0
    mulai = time.time()
    model.train()
    try:
        for step in range(a.steps + 1):
            for g in opt.param_groups:
                g["lr"] = lr_at(step)

            if step % a.eval_tiap == 0 or step == a.steps:
                tl, vl = taksir()
                catatan = ""
                if step > 0:
                    simpan(a.out, step, vl)
                    langkah_simpan = step
                    catatan = "  <- tersimpan"
                    if vl < terbaik:
                        terbaik, langkah_terbaik = vl, step
                        simpan(path_terbaik, step, vl)
                        catatan = "  <- tersimpan (val terbaik)"
                print(f"step {step:5d} | loss latih {tl:.3f} | loss val {vl:.3f} | "
                      f"{time.time() - mulai:6.0f} dtk{catatan}")

            if step == a.steps:
                break
            x, y = ambil_batch(latih)
            _, loss = model(x, y)
            opt.zero_grad(set_to_none=True)
            loss.backward()
            torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
            opt.step()
    except KeyboardInterrupt:
        print("\nDihentikan manual.")

    if step > 0 and step != langkah_simpan:       # dihentikan di antara dua evaluasi
        simpan(a.out, step, None)
    print(f"selesai. model terbaru (langkah {step}) -> {a.out}"
          f" | val loss terbaik {terbaik:.3f} (langkah {langkah_terbaik}) -> {path_terbaik}")


if __name__ == "__main__":
    main()
