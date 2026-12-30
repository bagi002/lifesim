"""Ciji je trougao u nekom komadu prostora.   alati/venv/bin/python alati_izrade/nadji.py svijet/zgrada_c.glb x1 x2 y1 y2 z1 z2 [najmanja povrsina]"""
import json, struct, sys
import numpy as np
f, *b = sys.argv[1:]; b = list(map(float, b)); P = b[6] if len(b) > 6 else .01; d = open(f, "rb").read(); n = struct.unpack("<I", d[12:16])[0]; J = json.loads(d[20:20 + n]); B = d[28 + n:]
T = {5126: "f4", 5123: "u2", 5125: "u4", 5121: "u1", 5122: "i2", 5120: "i1"}; K = dict(SCALAR=1, VEC2=2, VEC3=3, VEC4=4)
def acc(i):
    a = J["accessors"][i]; v = J["bufferViews"][a["bufferView"]]; t = np.dtype("<" + T[a["componentType"]]); k = K[a["type"]]; o = v.get("byteOffset", 0) + a.get("byteOffset", 0); s = v.get("byteStride", t.itemsize * k)
    r = np.frombuffer(B, "u1", s * (a["count"] - 1) + t.itemsize * k, o); r = np.lib.stride_tricks.as_strided(r, (a["count"], t.itemsize * k), (s, 1)).copy().view(t).reshape(a["count"], k).astype("f8")
    return r / {"i2": 32767, "u2": 65535}.get(t.str[1:], 1) if a.get("normalized") else r
for q in J["nodes"]:
    if "mesh" not in q: continue
    M = np.eye(4)
    if "matrix" in q: M = np.array(q["matrix"]).reshape(4, 4).T
    else: M[:3, :3] = np.diag(q.get("scale", [1, 1, 1])); M[:3, 3] = q.get("translation", [0, 0, 0])
    for p in J["meshes"][q["mesh"]]["primitives"]:
        v = acc(p["attributes"]["POSITION"]) @ M[:3, :3].T + M[:3, 3]; t = v[acc(p["indices"]).astype(int).reshape(-1, 3)]; c = t.mean(1); u = np.all((c > b[0:6:2]) & (c < b[1:6:2]), 1); A = np.linalg.norm(np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]), axis=1) / 2
        for i in np.where(u & (A > P))[0][:12]: print(q.get("name"), J["materials"][p["material"]]["name"] if "material" in p else "-", "pov", A[i].round(3), t[i].round(2).tolist())
