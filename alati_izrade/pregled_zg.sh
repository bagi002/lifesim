# sagradi pakete i napravi probne slike:  bash alati_izrade/pregled_zg.sh "zgrada_a stan_g1" [ime slike...]
S=${SKLAD:-out}; P=$1; shift; for p in $P; do (timeout 900 alati/kuca-venv/bin/python alati_izrade/novo.py $p > out/$p.log 2>&1; grep -E "Error|error|KB \{" out/$p.log | cut -c1-900) & done; wait
for p in $P; do rm -f out/$p/*.png; timeout 900 alati/venv/bin/python alati_izrade/svjetlo.py slike out/$p $p "$@" 2>&1 | grep -E "Error|error|Traceback" ; done
alati/kuca-venv/bin/python - $P <<'Q'
from PIL import Image;import glob,os,sys
for d in sys.argv[1:]:
    F=sorted(glob.glob(f"out/{d}/*.png"))
    if not F: continue
    k=3 if len(F)>4 else 2; w,h=Image.open(F[0]).size; w,h=min(w,960 if k==2 else 640),min(h,540 if k==2 else 360); W=Image.new("RGB",(k*w,((len(F)+k-1)//k)*h))
    for i,f in enumerate(F): W.paste(Image.open(f).convert("RGB").resize((w,h)),((i%k)*w,(i//k)*h))
    W.save(f"out/{d}.jpg",quality=88);print(d,[os.path.basename(f)[:-4] for f in F])
Q
