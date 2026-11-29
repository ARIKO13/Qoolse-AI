# model/untrained — checkpoint untrained

**File bobotnya tidak ada di folder ini, dan memang tidak bisa.** GitHub menolak
file di atas 100 MB, sedangkan `QoolseAI-base.pt` berukuran 258 MB (270.033.871
byte). Yang di-commit hanya `.gitkeep` supaya foldernya tetap ada.

## Cara mengambil modelnya

1. Buka tab **Releases** repo ini, release **`v3-untrained`**:
   <https://github.com/ARIKO13/Qoolse-AI/releases/tag/v3-untrained>
2. Unduh asset **`QoolseAI-base.pt`**, taruh di folder ini.
3. Atau lewat terminal dari akar repo:

```bash
python scripts/fetch_model.py            # unduh ke model/untrained/
python scripts/fetch_model.py --verify   # unduh + cek checkpoint bisa dibuka
```

Link unduh langsung:
<https://github.com/ARIKO13/Qoolse-AI/releases/download/v3-untrained/QoolseAI-base.pt>

## Isi file

| | |
|---|---|
| format | `qoolse_checkpoint_v1` (PyTorch `.pt`, trainable) |
| parameter | 135.000.806 fisik (63.005.414 aktif/token) |
| tensor | 88 |
| dtype | float16 |
| state | random init seed 42 — **belum ditraining** |
| isi | `state_dict`, config, tokenizer, tabel AION, state optimizer (kalau ada) |

## Kalau ingin membangun ulang sendiri

```bash
python build_qoolse.py --base-only      # tulis ulang model/untrained/QoolseAI-base.pt
python build_qoolse.py --init model/untrained/QoolseAI-base.pt --epochs 3   # fine-tune
```

Hasil training ditulis ke `model/trained/QoolseAI-trainer.pt`.
