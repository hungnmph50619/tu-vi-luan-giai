"""Thử nghiệm 1: lịch âm Việt Nam (Hồ Ngọc Đức, UTC+7) so với lịch Trung Quốc (lunar-python), và tiết khí.
Chạy: .venv\\Scripts\\python t1_lich.py  -> ghi ket_qua/t1_lich.json
Không gửi dữ liệu ra mạng."""
import json, datetime as dt, os, sys
sys.stdout.reconfigure(encoding="utf-8")
from lasotuvi.Lich_HND import S2L          # thuật toán Hồ Ngọc Đức (bản Python trong lasotuvi)
from lunar_python import Solar
from tyme4py.solar import SolarTerm as TymeTerm

os.makedirs("ket_qua", exist_ok=True)
kq = {}

# --- 1. So từng ngày 1900-2100 ---
d, end = dt.date(1900, 1, 31), dt.date(2100, 12, 31)
lech_vn_cn, lech_hnd8_cn, mau = 0, 0, []
tet_vn, tet_cn = {}, {}
n = 0
while d <= end:
    vn = S2L(d.day, d.month, d.year, 7)            # [ngày, tháng, năm, nhuận]
    h8 = S2L(d.day, d.month, d.year, 8)
    L = Solar.fromYmd(d.year, d.month, d.day).getLunar()
    cn = [L.getDay(), abs(L.getMonth()), L.getYear(), 1 if L.getMonth() < 0 else 0]
    vn_ = [vn[0], vn[1], vn[2], int(bool(vn[3]))]; h8_ = [h8[0], h8[1], h8[2], int(bool(h8[3]))]
    if vn_ != cn:
        lech_vn_cn += 1
        if len(mau) < 15: mau.append([str(d), vn_, cn])
    if h8_ != cn: lech_hnd8_cn += 1
    if vn_[:2] == [1, 1] and not vn_[3]: tet_vn[vn_[2]] = str(d)
    if cn[:2] == [1, 1] and not cn[3]: tet_cn[cn[2]] = str(d)
    n += 1
    d += dt.timedelta(days=1)
tet_khac = {y: [tet_vn[y], tet_cn.get(y)] for y in tet_vn if tet_vn[y] != tet_cn.get(y)}
kq["so_ngay"] = n
kq["ngay_am_lich_VN_khac_TQ"] = lech_vn_cn
kq["HND_tinh_theo_UTC8_khac_lunar_python"] = lech_hnd8_cn
kq["mau_ngay_khac"] = mau
kq["nam_Tet_VN_khac_TQ"] = tet_khac
kq["kiem_Tet_tai_lieu_HND"] = {y: {"ky_vong_VN": e, "tinh_duoc_VN": tet_vn.get(y), "khop": tet_vn.get(y) == e}
                              for y, e in {1985: "1985-01-21", 2007: "2007-02-17", 2030: "2030-02-02", 2053: "2053-02-18"}.items()}

# --- 2. Tiết khí: lunar-python (giờ Bắc Kinh) -> giờ VN, so với tyme4py ---
lech_ngay, lech_tyme, mau2 = 0, [], []
for y in range(1900, 2101):
    for name, s in Solar.fromYmd(y, 6, 1).getLunar().getJieQiTable().items():
        if s.getYear() != y: continue
        t_bj = dt.datetime(s.getYear(), s.getMonth(), s.getDay(), s.getHour(), s.getMinute(), s.getSecond())
        t_vn = t_bj - dt.timedelta(hours=1)
        if t_vn.date() != t_bj.date():
            lech_ngay += 1
            if len(mau2) < 10: mau2.append([name, str(t_bj), str(t_vn)])
kq["tiet_khi_ngay_VN_khac_ngay_BK"] = lech_ngay
kq["mau_tiet_khi_lech_ngay"] = mau2
# tyme4py vs lunar-python cho 1998
diff = []
for i in range(24):
    t = TymeTerm.from_index(1998, i)
    jd = t.get_julian_day(); st = jd.get_solar_time()
    diff.append([t.get_name(), f"{st.get_year()}-{st.get_month():02d}-{st.get_day():02d} {st.get_hour():02d}:{st.get_minute():02d}"])
kq["tyme4py_tiet_khi_1998_gio_BK"] = diff

json.dump(kq, open("ket_qua/t1_lich.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps({k: v for k, v in kq.items() if k not in ("tyme4py_tiet_khi_1998_gio_BK",)}, ensure_ascii=False, indent=1)[:4000])
