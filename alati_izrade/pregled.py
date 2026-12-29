"""Slaze vise slika u jednu, da se brzo pregledaju:  alati/venv/bin/python alati_izrade/pregled.py izlaz.jpg kolona slika1 slika2 ..."""
import os, sys
from PIL import Image, ImageDraw
iz, n, F = sys.argv[1], int(sys.argv[2]), sys.argv[3:]; w, h = 800 if n < 3 else 533, 0; L = [Image.open(f).convert("RGB") for f in F]; h = round(w * L[0].height / L[0].width); P = Image.new("RGB", (n * w, -(-len(L) // n) * h)); D = ImageDraw.Draw(P)
for i, im in enumerate(L): x, y = i % n * w, i // n * h; P.paste(im.resize((w, h)), (x, y)); os.environ.get("BEZ") or D.text((x + 6, y + 4), os.path.basename(F[i]).rsplit(".", 1)[0], fill=(255, 255, 0))
P.save(iz, quality=86)
