"""Phụ trợ t2: với 600 ngày ngẫu nhiên, ngày âm lịch iztro (lunar-lite) so với HND (VN) và lunar-python (TQ)."""
import json, sys
sys.stdout.reconfigure(encoding="utf-8")
from lasotuvi.Lich_HND import S2L
from lunar_python import Solar
iz = {r["id"]: r for r in json.load(open("ket_qua/_iztro_ra.json", encoding="utf-8"))}
vao = {r["id"]: r for r in json.load(open("ket_qua/_iztro_vao.json", encoding="utf-8"))}
kVN = kTQ = 0; mau = []
for i in range(600):
    x = vao[f"ng{i}|s"]; y, m, d = map(int, x["date"].split("-")); t = x["t"]
    c = iz[f"ng{i}|s"]["vi-VN"]["lunar"]; I = [c["y"], c["m"], c["d"], int(bool(c["leap"]))]
    a = S2L(d, m, y, 7); V = [a[2], a[1], a[0], int(bool(a[3]))]
    L = Solar.fromYmd(y, m, d).getLunar(); T = [L.getYear(), abs(L.getMonth()), L.getDay(), int(L.getMonth() < 0)]
    kVN += I != V; kTQ += I != T
    if I != T and len(mau) < 6: mau.append([x["date"], t, "iztro", I, "TQ", T, "VN", V])
print("iztro≠VN:", kVN, " iztro≠lunar-python(TQ):", kTQ); [print(m) for m in mau]
