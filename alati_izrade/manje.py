"""Smanji slike u kuca.glb i vani.glb (ili u datim fajlovima) da tri crtanja stanu u 4 GB grafike: boja ostaje, reljef i sjaj na 512.
  alati/venv/bin/python alati_izrade/manje.py        (poslije kuca.py model)"""
import io, json, struct, sys, os
from PIL import Image
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../svijet"); CUVAJ = ("hrast", "plocice", "trava", "zid"); VELIKE = ("teraco", "hrast", "asfalt", "trotoar", "trava", "plocice", "t_", "crijep")    # velike povrsine ostaju ostre
def glb(f):
    d = open(f, "rb").read(); n = struct.unpack("<I", d[12:16])[0]; J = json.loads(d[20:20 + n]); return J, d[28 + n:]
def smanji(f, sve=0):
    J, b = glb(f); vel0 = len(b); boja = set(); reljef = {}; im_mat = {}
    src = lambda t: J["textures"][t["index"]]["source"]
    for m in J["materials"]:
        p = m.get("pbrMetallicRoughness", {})
        if "baseColorTexture" in p: boja.add(src(p["baseColorTexture"])); im_mat.setdefault(src(p["baseColorTexture"]), set()).add(m["name"])
        for t in (p.get("metallicRoughnessTexture"), m.get("normalTexture"), m.get("occlusionTexture")):
            if t: reljef.setdefault(src(t), set()).add(m["name"])
    novo = {}; n = 0
    for i, im in enumerate(J["images"]):
        v = J["bufferViews"][im["bufferView"]]; d = b[v.get("byteOffset", 0):v.get("byteOffset", 0) + v["byteLength"]]; I = Image.open(io.BytesIO(d))
        mala = sve and i in boja and I.width > 512 and not any(c in x.lower() for x in im_mat[i] for c in VELIKE)
        if mala or i in reljef and i not in boja and I.width > 512 and not any(c in x for x in reljef[i] for c in CUVAJ):
            o = io.BytesIO(); I.convert("RGB").resize((512, 512), Image.LANCZOS).save(o, "JPEG", quality=92); d = o.getvalue(); im["mimeType"] = "image/jpeg"; n += 1
        novo[im["bufferView"]] = d
    out = bytearray()
    for i, v in enumerate(J["bufferViews"]):
        d = novo.get(i) or b[v.get("byteOffset", 0):v.get("byteOffset", 0) + v["byteLength"]]; out += b"\0" * (-len(out) % 4); v["byteOffset"] = len(out); v["byteLength"] = len(d); out += d
    out += b"\0" * (-len(out) % 4); J["buffers"][0]["byteLength"] = len(out); j = json.dumps(J, separators=(",", ":")).encode(); j += b" " * (-len(j) % 4)
    open(f, "wb").write(struct.pack("<4sII", b"glTF", 2, 28 + len(j) + len(out)) + struct.pack("<I4s", len(j), b"JSON") + j + struct.pack("<I4s", len(out), b"BIN\0") + out); print(os.path.basename(f), n, "slika smanjeno,", round(vel0 / 1e6), "->", round(len(out) / 1e6), "MB")
for x in sys.argv[1:] or ("kuca.glb", "vani.glb"): smanji(os.path.join(B, x), len(sys.argv) > 1)
