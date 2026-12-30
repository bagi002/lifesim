"""Skini zrno sa vec zapisanih slika svjetla, bez novog pecenja.   alati/venv/bin/python alati_izrade/docisti.py ulaz_a-lampa g1_soba-lampa
Samo uske trake (okviri, ivice), za cijele prostorije:   alati/venv/bin/python alati_izrade/docisti.py uske g1_soba g1_kuh"""
import json, os, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(__file__))
import svjetlo as S
if sys.argv[1] == "uske":
    MK = S.pokrivenost({q: S.VEL[q] for q in sys.argv[2:]})
    for q in sys.argv[2:]:
        for v in ("nebo", "sunce", "lampa", "jos"):
            f = f"{S.OUT}/{q}-{v}.jpg"
            if os.path.exists(f): a = S.uske(np.asarray(Image.open(f).convert("RGB")).astype("f4"), MK[q] > 0); Image.fromarray(np.clip(a + .5, 0, 255).astype("u1")).save(f, quality=96, subsampling=0); print(q, v, flush=True)
    sys.exit()
S.TMP = "alati/skinuto/svjetlo_docisti"; os.makedirs(S.TMP, exist_ok=True); [os.remove(f"{S.TMP}/{q}") for q in os.listdir(S.TMP)]
SK = json.load(open(f"{S.OUT}/svjetlo.json"))
for q in sys.argv[1:]: n, v = q.split("-"); np.save(f"{S.TMP}/{q}.npy", (np.asarray(Image.open(f"{S.OUT}/{q}.jpg").convert("RGB")).astype("f4")[::-1] / 255) ** 3 * SK[n]["slike"][v])
S.cisti(None, sorted({q.split("-")[0] for q in sys.argv[1:]}))
