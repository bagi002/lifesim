"""Trazi i skida besplatne (CC0) materijale, predmete i svjetlo sa polyhaven.com.

  python3 alati_izrade/polyhaven.py trazi plaster            sta postoji (teksture, modeli, hdri)
  python3 alati_izrade/polyhaven.py skini painted_plaster_wall [2k]

Skida u alati/polyhaven/<ime>/. Tekstura: boja, normala, hrapavost. Model: .blend sa teksturama.
"""
import hashlib, json, os, sys, urllib.request

KORIJEN = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "alati", "polyhaven")
API = "https://api.polyhaven.com"


def uzmi(u):
    r = urllib.request.Request(u, headers={"User-Agent": "blender-scene-tools/1.0"})
    with urllib.request.urlopen(r, timeout=120) as o:
        return o.read()


def snimi(d, rel, x):
    baza = os.path.realpath(d)
    f = os.path.realpath(os.path.join(baza, rel))
    if not f.startswith(baza + os.sep):
        sys.exit(f"cudna putanja u odgovoru: {rel}")
    if os.path.exists(f):
        return
    b = uzmi(x["url"])
    if hashlib.md5(b).hexdigest() != x["md5"]:
        sys.exit(f"neispravan fajl: {x['url']}")
    os.makedirs(os.path.dirname(f), exist_ok=True)
    with open(f, "wb") as o:
        o.write(b)
    print(f"  {rel}  {len(b)/1e6:.1f} MB")


def trazi(rijec):
    for t in ("textures", "models", "hdris"):
        for k, v in sorted(json.loads(uzmi(f"{API}/assets?type={t}")).items()):
            if rijec.lower() in (k + " " + v["name"] + " " + " ".join(v.get("tags", []))).lower():
                print(f"{t:9} {k}")


def skini(ime, vel="2k"):
    f = json.loads(uzmi(f"{API}/files/{ime}"))
    d = os.path.join(KORIJEN, ime)
    print(os.path.normpath(d))
    if "hdri" in f:
        snimi(d, f"{ime}.hdr", f["hdri"][vel]["hdr"])
    elif "gltf" in f and "fbx" in f:                 # predmet
        b = f["blend"][vel]["blend"]
        snimi(d, f"{ime}.blend", b)
        for rel, x in b.get("include", {}).items():
            snimi(d, rel, x)
    else:                                            # povrsina
        for nase, njihovo in (("boja", "Diffuse"), ("normala", "nor_gl"), ("hrapavost", "Rough")):
            if njihovo in f:
                snimi(d, f"{nase}.jpg", f[njihovo][vel]["jpg"])


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) == 2 and a[0] == "trazi":
        trazi(a[1])
    elif len(a) in (2, 3) and a[0] == "skini":
        skini(*a[1:])
    else:
        sys.exit(__doc__)
