"""Lampa na doktorskom stolu je lebdjela 10 cm iznad ploce: spusti je u svijet/bolnica.glb. Pokrece se jednom poslije alati_izrade/novo.py."""
import json, os, struct
import numpy as np
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")); f = "svijet/bolnica.glb"; d = bytearray(open(f, "rb").read()); n = struct.unpack("<I", d[12:16])[0]; j = json.loads(d[20:20 + n]); B = bytearray(d[28 + n:]); L = []
for m in j["meshes"]:
    L += [j["accessors"][p["attributes"]["POSITION"]] for p in m["primitives"] if j["materials"][p["material"]]["name"].startswith("desk_lamp")]
dy = .762 - min(a["min"][1] for a in L); print("pomak", round(dy, 3))
for a in L:
    v = j["bufferViews"][a["bufferView"]]; o = v.get("byteOffset", 0) + a.get("byteOffset", 0); st = v.get("byteStride", 12) // 4; P = np.frombuffer(B, "<f4", (a["count"] - 1) * st + 3, o).copy(); P[1::st] += dy; B[o:o + P.nbytes] = P.tobytes(); a["min"][1] += dy; a["max"][1] += dy
J = json.dumps(j, separators=(",", ":")).encode(); J += b" " * (-len(J) % 4); open(f, "wb").write(struct.pack("<4sII", b"glTF", 2, 28 + len(J) + len(B)) + struct.pack("<I4s", len(J), b"JSON") + J + struct.pack("<I4s", len(B), b"BIN\0") + B)
