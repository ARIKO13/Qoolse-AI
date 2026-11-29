"""Unduh checkpoint Qoolse AI dari GitHub Release ke model/untrained/.

Bobot 258 MB tidak bisa ikut commit (batas 100 MB per file di GitHub), jadi
file-nya disimpan sebagai asset release. Skrip ini memakai stdlib saja:

    python scripts/fetch_model.py                # unduh QoolseAI-base.pt
    python scripts/fetch_model.py --verify       # unduh lalu cek bisa dibuka
    python scripts/fetch_model.py --tag v3-untrained --name QoolseAI-base.pt

Kalau ingin manual, buka release-nya dan letakkan filenya di `model/untrained/`.
"""

from __future__ import annotations

import argparse
import os
import sys
import urllib.request

REPO = "ARIKO13/Qoolse-AI"
DEFAULT_TAG = "v3-untrained"
DEFAULT_NAME = "QoolseAI-base.pt"

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TARGET_DIR = os.path.join(ROOT, "model", "untrained")


def download(url: str, dest: str) -> None:
    tmp = dest + ".part"
    print(f"mengunduh {url}")
    with urllib.request.urlopen(url) as resp, open(tmp, "wb") as out:
        total = int(resp.headers.get("Content-Length") or 0)
        done = 0
        while True:
            chunk = resp.read(1 << 20)
            if not chunk:
                break
            out.write(chunk)
            done += len(chunk)
            if total:
                pct = done * 100 // total
                sys.stdout.write(f"\r  {pct:3d}%  {done / 1e6:7.1f} / {total / 1e6:.1f} MB")
            else:
                sys.stdout.write(f"\r  {done / 1e6:7.1f} MB")
            sys.stdout.flush()
    sys.stdout.write("\n")
    os.replace(tmp, dest)


def verify(path: str) -> None:
    sys.path.insert(0, ROOT)
    import qoolse_model  # noqa: E402

    model, meta = qoolse_model.load_checkpoint(path)
    total = sum(p.numel() for p in model.parameters())
    print(
        f"ok: {total:,} params, {len(model.state_dict())} tensor, "
        f"{meta.get('general.name', 'Qoolse AI v3')}"
    )


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--tag", default=DEFAULT_TAG)
    ap.add_argument("--name", default=DEFAULT_NAME)
    ap.add_argument("--out", default=None, help="path tujuan (default model/untrained/<name>)")
    ap.add_argument("--force", action="store_true", help="unduh ulang walau file sudah ada")
    ap.add_argument("--verify", action="store_true", help="buka checkpoint setelah diunduh")
    args = ap.parse_args()

    dest = args.out or os.path.join(TARGET_DIR, args.name)
    os.makedirs(os.path.dirname(os.path.abspath(dest)), exist_ok=True)

    if os.path.exists(dest) and not args.force:
        print(f"sudah ada: {dest} ({os.path.getsize(dest):,} byte) — pakai --force untuk unduh ulang")
    else:
        url = f"https://github.com/{REPO}/releases/download/{args.tag}/{args.name}"
        download(url, dest)
        print(f"tersimpan: {dest} ({os.path.getsize(dest):,} byte)")

    if args.verify:
        verify(dest)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
