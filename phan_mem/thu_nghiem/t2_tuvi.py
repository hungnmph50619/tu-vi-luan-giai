"""Thử nghiệm 2: Tử Vi — lasotuvi (Python), iztro (npm), iztro-py so với nhau và với lá số đã kiểm toán.
Chạy: .venv\\Scripts\\python t2_tuvi.py  -> ket_qua/t2_tuvi.json
Chỉ đọc du_lieu_goc (không sửa). Không gửi dữ liệu ra mạng."""
import json, os, sys, random, subprocess, unicodedata, datetime as dt, collections
sys.stdout.reconfigure(encoding="utf-8")
from lasotuvi.App import lapDiaBan
from lasotuvi.DiaBan import diaBan
from lasotuvi.Lich_HND import S2L
from iztro_py import astro as pyastro
from iztro_py.i18n import t as py_t

GOC = os.path.join("..", "..", "du_lieu_goc", "la_so_hien_thi.json")
os.makedirs("ket_qua", exist_ok=True)
CHI = ["Tý", "Sửu", "Dần", "Mão", "Thìn", "Tỵ", "Ngọ", "Mùi", "Thân", "Dậu", "Tuất", "Hợi"]
CAN = ["Giáp", "Ất", "Bính", "Đinh", "Mậu", "Kỷ", "Canh", "Tân", "Nhâm", "Quý"]
DONG_NGHIA = {"thiên hỉ": "thiên hỷ", "hỉ thần": "hỷ thần", "thiên riêu": "thiên diêu", "tràng sinh": "trường sinh",
              "thai phụ": "đài phụ", "phượng các": "phụng các", "lực sĩ": "lực sỹ", "bác sĩ": "bác sỹ"}


def chuan(t):
    t = unicodedata.normalize("NFC", t).strip().casefold()
    return DONG_NGHIA.get(t, t)


CHINH = [chuan(x) for x in ["Tử Vi", "Thiên Cơ", "Thái Dương", "Vũ Khúc", "Thiên Đồng", "Liêm Trinh", "Thiên Phủ",
                             "Thái Âm", "Tham Lang", "Cự Môn", "Thiên Tướng", "Thiên Lương", "Thất Sát", "Phá Quân"]]
PHU = [chuan(x) for x in ["Lộc Tồn", "Kình Dương", "Đà La", "Thiên Khôi", "Thiên Việt", "Văn Xương", "Văn Khúc",
                           "Tả Phù", "Hữu Bật", "Hỏa Tinh", "Linh Tinh", "Địa Không", "Địa Kiếp", "Thiên Mã"]]
HOA = ["lộc", "quyền", "khoa", "kỵ"]


# ---------- lasotuvi ----------
def chay_laso(d, m, y, gio, nam):
    db = lapDiaBan(diaBan, d, m, y, gio, 1 if nam else -1, True, 7)
    r = {"sao": collections.defaultdict(list), "tuan": [], "triet": [], "hoa": {}, "do_sang": {}}
    for c in db.thapNhiCung[1:]:
        b = c.cungTen
        if c.cungChu == "Mệnh": r["menh"] = b; r["cuc"] = c.cungDaiHan
        if getattr(c, "cungThan", False): r["than"] = b
        if getattr(c, "tuanTrung", False): r["tuan"].append(b)
        if getattr(c, "trietLo", False): r["triet"].append(b)
        for s in c.cungSao:
            n = chuan(s["saoTen"])
            if n.startswith("hóa ") and n[4:] in HOA: r["hoa"][n[4:]] = b; continue
            r["sao"][n].append(b)
            if s.get("saoDacTinh"): r["do_sang"][n] = s["saoDacTinh"]
    am = S2L(d, m, y, 7)
    r["am"] = [am[2], am[1], am[0], int(bool(am[3]))]
    return r


# ---------- iztro (JS) & iztro-py ----------
SANG = {"Miếu": "M", "Vượng": "V", "Đắc": "Đ", "Lợi": "L", "Bình": "B", "Bất": "B", "Hãm": "H"}
HOA_VI = {"Lộc": "lộc", "Quyền": "quyền", "Khoa": "khoa", "Kỵ": "kỵ"}


def doc_iztro_vi(c):
    r = {"sao": collections.defaultdict(list), "tuan": [], "triet": [], "hoa": {}, "do_sang": {}}
    for p in c["palaces"]:
        b = p["b"]
        if p["name"] == "Mệnh": r["menh"] = b
        if p["body"]: r["than"] = b
        for n, sang, hoa in p["stars"]:
            k = chuan(n)
            if k == "tuần không": r["tuan"].append(b); continue
            if k == "triệt lộ": r["triet"].append(b); continue
            r["sao"][k].append(b)
            if sang: r["do_sang"][k] = SANG.get(sang, sang)
            if hoa: r["hoa"][HOA_VI[hoa]] = b
        for k in ("cs", "bs", "tt"):
            if p.get(k): r["sao"][chuan(p[k])].append(b)
    r["cuc"] = c["cuc"]
    L = c.get("lunar")
    r["am"] = [L["y"], L["m"], L["d"], int(bool(L["leap"]))] if L else None
    return r


def py_zh(sd, t, nam):
    a = pyastro.by_solar(sd, t, "男" if nam else "女", False, "zh-CN")
    out = {}
    for p in a.palaces:
        for s in list(p.major_stars) + list(p.minor_stars) + list(p.adjective_stars):
            k = str(s.name)
            ten = next((v for v in (py_t(f"stars.{g}.{k}", 'zh-CN') for g in ("major", "minor")) if v != f"stars.major.{k}" and v != f"stars.minor.{k}"), None)
            if ten: out.setdefault(ten, []).append(py_t(f"earthlyBranch.{p.earthly_branch}", 'zh-CN'))
    return out


def js_zh(c):
    out = {}
    for p in c["palaces"]:
        for n, _, _ in p["stars"]:
            out.setdefault(n, []).append(p["b"])
    return out


# ---------- tập đầu vào ----------
random.seed(20261217)
vao = []
def them(id_, d, t, nam, loai):
    vao.append({"id": id_, "d": d, "t": t, "nam": nam, "loai": loai})

them("that", dt.date(1998, 10, 25), 3, True, "ngày sinh thật")
bien = {  # ca biên
    "Tết VN≠TQ 1985 (VN đã Tết, TQ chưa)": [dt.date(1985, 1, 21), dt.date(1985, 2, 19)],
    "Tết VN≠TQ 2007/2030/2053/1968": [dt.date(2007, 2, 17), dt.date(2030, 2, 2), dt.date(2053, 2, 18), dt.date(1968, 1, 29)],
    "Tháng nhuận khác nhau VN/TQ 1900": [dt.date(1900, 8, 25)],
    "Tháng nhuận": [dt.date(2020, 5, 23), dt.date(2020, 6, 20), dt.date(2023, 3, 22), dt.date(2017, 7, 23), dt.date(2017, 8, 21)],
    "Quanh Lập Xuân": [dt.date(2021, 2, 2), dt.date(2021, 2, 3), dt.date(2021, 2, 4)],
    "Biên khoảng năm": [dt.date(1900, 1, 31), dt.date(2100, 12, 31), dt.date(1950, 1, 1), dt.date(2000, 2, 5)],
}
for loai, ds in bien.items():
    for i, d in enumerate(ds):
        for t in (0, 6):
            for nam in (True, False):
                them(f"{loai}#{i}-{t}-{int(nam)}", d, t, nam, loai)
a0, a1 = dt.date(1900, 2, 1).toordinal(), dt.date(2100, 12, 1).toordinal()
for i in range(600):
    them(f"ng{i}", dt.date.fromordinal(random.randint(a0, a1)), random.randint(0, 11), random.random() < .5, "ngẫu nhiên")
for i in range(20):  # giờ Tý muộn (23-24h) — quy ước khác nhau, thống kê riêng
    them(f"tymuon{i}", dt.date.fromordinal(random.randint(a0, a1)), 12, True, "giờ Tý muộn")

# lasotuvi + âm lịch HND để chạy iztro theo âm lịch VN
for x in vao:
    d = x["d"]
    x["laso"] = chay_laso(d.day, d.month, d.year, 1 if x["t"] == 12 else x["t"] + 1, x["nam"])
iz_in = []
for x in vao:
    d, am = x["d"], x["laso"]["am"]
    g = "male" if x["nam"] else "female"
    iz_in.append({"id": x["id"] + "|s", "mode": "solar", "date": f"{d.year}-{d.month}-{d.day}", "t": x["t"], "gender": g})
    iz_in.append({"id": x["id"] + "|l", "mode": "lunar", "date": f"{am[0]}-{am[1]}-{am[2]}", "leap": am[3], "t": x["t"], "gender": g})
json.dump(iz_in, open("ket_qua/_iztro_vao.json", "w", encoding="utf-8"))
subprocess.run(["node", "t_iztro_dump.js", "ket_qua/_iztro_vao.json", "ket_qua/_iztro_ra.json"], check=True)
iz = {r["id"]: r for r in json.load(open("ket_qua/_iztro_ra.json", encoding="utf-8"))}


# ---------- so sánh lõi ----------
def lay(r, k):
    if k in ("menh", "than", "am"): return r.get(k)
    if k == "cuc": return r.get("cuc")
    if k == "tuan": return sorted(r["tuan"])
    if k == "triet": return sorted(r["triet"])
    if k.startswith("hóa "): return r["hoa"].get(k[4:])
    return sorted(r["sao"].get(k, []))

CUC = {2: "Thủy Nhị Cục", 3: "Mộc Tam Cục", 4: "Kim Tứ Cục", 5: "Thổ Ngũ Cục", 6: "Hỏa Lục Cục"}
TRUONG = ["am", "menh", "than", "cuc"] + CHINH + PHU + ["hóa " + h for h in HOA] + ["tuan", "triet"]
dem = {nguon: collections.Counter() for nguon in ("iztro_duong", "iztro_am_VN")}
tong = collections.Counter()
lech_theo_can = collections.defaultdict(collections.Counter)
mau_lech = collections.defaultdict(list)
for x in vao:
    if x["loai"] in ("giờ Tý muộn",): continue
    L = x["laso"]
    can = CAN[(L["am"][0] - 4) % 10]
    for nguon, hau in (("iztro_duong", "|s"), ("iztro_am_VN", "|l")):
        c = iz[x["id"] + hau]["vi-VN"]
        if "error" in c: dem[nguon]["LỖI"] += 1; continue
        I = doc_iztro_vi(c)
        for k in TRUONG:
            a, b = lay(L, k), lay(I, k)
            if k == "cuc": a = CUC.get(a, a); b = b.title() if b else b; a = a.title() if a else a
            if k in ("tuan", "triet") and nguon == "iztro_am_VN":
                b_ok = set(b) <= set(a) and len(b) == 1  # iztro ghi 1 cung; lasotuvi 2 cung
                ok = b_ok
            else:
                ok = a == b
            if nguon == "iztro_duong": tong[k] += 1
            if not ok:
                dem[nguon][k] += 1
                if nguon == "iztro_am_VN": lech_theo_can[k][can] += 1
                if len(mau_lech[(nguon, k)]) < 4:
                    mau_lech[(nguon, k)].append({"ngay": str(x["d"]), "gio": x["t"], "nam": x["nam"], "lasotuvi": a, "iztro": b})

# ---------- iztro (JS) vs iztro-py ----------
py_khop = py_lech = 0
py_mau = []
for x in vao:
    if x["loai"] == "giờ Tý muộn": continue
    d = x["d"]
    try:
        p = py_zh(f"{d.year}-{d.month}-{d.day}", x["t"], x["nam"])
    except Exception as e:
        py_lech += 1; py_mau.append([x["id"], "LỖI " + str(e)[:80]]); continue
    j = js_zh(iz[x["id"] + "|s"]["zh-CN"])
    diff = sorted(k for k in set(p) if sorted(p.get(k, [])) != sorted(j.get(k, [])))  # 14 chính tinh + phụ tinh chính (bản py dịch được)
    if diff:
        py_lech += 1
        if len(py_mau) < 8: py_mau.append([x["id"], str(d), diff[:8]])
    else:
        py_khop += 1

# ---------- lá số thật: so từng sao với bản đã kiểm toán ----------
goc = json.load(open(GOC, encoding="utf-8"))
G = {"sao": collections.defaultdict(list), "do_sang": {}, "hoa": {}, "tuan": [], "triet": []}
for b, c in goc["cung"].items():
    for nhom in ("chinh_tinh", "sat_tinh", "phu_tinh"):
        for s in c[nhom]:
            G["sao"][chuan(s["ten"])].append(b)
            if s["do_sang"]: G["do_sang"][chuan(s["ten"])] = s["do_sang"]
    for s in c["tu_hoa"]: G["hoa"][chuan(s["ten"])[4:]] = b
    G["sao"][chuan(c["trang_sinh"])].append(b)
    if c["tuan_triet"] == "Tuần": G["tuan"].append(b)
    if c["tuan_triet"] == "Triệt": G["triet"].append(b)
    if c["la_menh"]: G["menh"] = b
    if c["la_than"]: G["than"] = b
that = next(x for x in vao if x["id"] == "that")
nguon_that = {"lasotuvi": that["laso"], "iztro": doc_iztro_vi(iz["that|l"]["vi-VN"])}
bang_that = []
for k in sorted(G["sao"], key=lambda s: (CHI.index(G["sao"][s][0]), s)):
    dong = {"sao": k, "kiem_toan": G["sao"][k]}
    for n, R in nguon_that.items():
        v = R["sao"].get(k)
        dong[n] = v if v else "—"
    bang_that.append(dong)
for k in ["menh", "than"]:
    bang_that.append({"sao": k, "kiem_toan": [G[k]], **{n: [R.get(k)] for n, R in nguon_that.items()}})
for h in HOA:
    bang_that.append({"sao": "hóa " + h, "kiem_toan": [G["hoa"].get(h)], **{n: [R["hoa"].get(h)] for n, R in nguon_that.items()}})
bang_that.append({"sao": "tuần", "kiem_toan": G["tuan"], **{n: R["tuan"] for n, R in nguon_that.items()}})
bang_that.append({"sao": "triệt", "kiem_toan": G["triet"], **{n: R["triet"] for n, R in nguon_that.items()}})
tk_that = {}
for n in nguon_that:
    khop = sum(1 for r in bang_that if r[n] != "—" and sorted(r[n]) == sorted(r["kiem_toan"]))
    thieu = [r["sao"] for r in bang_that if r[n] == "—"]
    sai = [(r["sao"], r["kiem_toan"], r[n]) for r in bang_that if r[n] != "—" and sorted(r[n]) != sorted(r["kiem_toan"])]
    tk_that[n] = {"tong": len(bang_that), "khop": khop, "khong_co_sao": thieu, "lech_vi_tri": sai}
sang_that = []
for k, v in G["do_sang"].items():
    sang_that.append([k, v, nguon_that["lasotuvi"]["do_sang"].get(k, "—"), nguon_that["iztro"]["do_sang"].get(k, "—")])
them_lib = {n: sorted(k for k in R["sao"] if k not in G["sao"]) for n, R in nguon_that.items()}

kq = {
    "so_la_so": len(vao),
    "tong_truong_so_sanh": dict(tong),
    "lech_lasotuvi_vs_iztro_duong_lich": dict(dem["iztro_duong"]),
    "lech_lasotuvi_vs_iztro_am_lich_VN": dict(dem["iztro_am_VN"]),
    "lech_theo_can_nam (iztro âm VN)": {k: dict(v) for k, v in lech_theo_can.items()},
    "mau_lech": {f"{a}|{b}": v for (a, b), v in mau_lech.items()},
    "iztro_js_vs_iztro_py": {"khop_hoan_toan": py_khop, "lech": py_lech, "mau": py_mau},
    "la_so_that": {"thong_ke": tk_that, "do_sang": sang_that, "sao_chi_thu_vien_co": them_lib, "bang": bang_that},
}
json.dump(kq, open("ket_qua/t2_tuvi.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=str)
print(json.dumps({k: kq[k] for k in list(kq)[:6]}, ensure_ascii=False, indent=0, default=str)[:5000])
print("iztro JS vs py:", py_khop, py_lech, py_mau[:4])
for n, v in tk_that.items(): print(n, v["tong"], v["khop"], "thiếu:", v["khong_co_sao"], "\nlệch:", v["lech_vi_tri"])
print("độ sáng:", sang_that)
print("sao chỉ thư viện có:", them_lib)
