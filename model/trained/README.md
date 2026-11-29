# model/trained — hasil training

Folder ini kosong karena model belum pernah ditraining. Isinya nanti:

```
model/trained/QoolseAI-trainer.pt
```

Dibuat oleh:

```bash
python build_qoolse.py --epochs 5                                     # dari random init
python build_qoolse.py --init model/untrained/QoolseAI-base.pt --epochs 3   # fine-tune
```

File `.pt` di sini juga tidak di-commit (ukuran > 100 MB). Checkpoint
untrained ada di release `v3-untrained` — lihat `../untrained/README.md`.
