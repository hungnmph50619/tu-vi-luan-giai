"""Phụ trợ t2: tách thống kê riêng cho 600 ngày ngẫu nhiên (iztro theo dương lịch) và soi 6 ca âm lịch lệch."""
import json, sys
sys.stdout.reconfigure(encoding="utf-8")
iz = {r["id"]: r for r in json.load(open("ket_qua/_iztro_ra.json", encoding="utf-8"))}
vao = {r["id"]: r for r in json.load(open("ket_qua/_iztro_vao.json", encoding="utf-8"))}
from lasotuvi.Lich_HND import S2L
lech_am = lech_menh = n = 0
for i in range(600):
    x = vao[f"ng{i}|s"]; y, m, d = map(int, x["date"].split("-"))
    a = S2L(d, m, y, 7); c = iz[f"ng{i}|s"]["vi-VN"]["lunar"]
    n += 1
    if [a[2], a[1], a[0], int(bool(a[3]))] != [c["y"], c["m"], c["d"], int(bool(c["leap"]))]: lech_am += 1
print("ngẫu nhiên", n, "ngày âm lịch iztro(dương lịch) khác HND:", lech_am)
for k, x in vao.items():
    if not k.endswith("|l"): continue
    c = iz[k]["vi-VN"]
    if "error" in c: print("LỖI", k, c["error"][:100]); continue
    L = c["lunar"]; y, m, d = map(int, x["date"].split("-"))
    if [L["y"], L["m"], L["d"], int(bool(L["leap"]))] != [y, m, d, int(bool(x["leap"]))]:
        print("âm lịch nhập ≠ iztro hiểu:", k, x["date"], "nhuận" if x["leap"] else "", "->", L)
