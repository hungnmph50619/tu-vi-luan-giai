"""Thử nghiệm 3: Bát Tự (lunar-python, tyme4py) và Lục Hào (najia).
Chạy: .venv\\Scripts\\python t3_battu_luchao.py  -> ket_qua/t3_battu_luchao.json
Không gửi dữ liệu ra mạng. Không nạp tệp pickle của najia (không gọi lời quẻ)."""
import json, os, sys, random, datetime as dt
sys.stdout.reconfigure(encoding="utf-8")
from lunar_python import Solar
from tyme4py.solar import SolarTime, SolarTerm
from tyme4py.enums import Gender
from tyme4py.eightchar import ChildLimit
from tyme4py.eightchar.provider.impl import (DefaultChildLimitProvider, LunarSect1ChildLimitProvider,
                                              LunarSect2ChildLimitProvider, China95ChildLimitProvider)
from najia.najia import Najia

os.makedirs("ket_qua", exist_ok=True)
kq = {}
H1 = dt.timedelta(hours=1)


def lp_bazi(t):  # lunar-python, nhập thẳng giờ (coi như giờ Bắc Kinh)
    return Solar.fromYmdHms(t.year, t.month, t.day, t.hour, t.minute, 0).getLunar().getEightChar()


def tru_dung(t_vn):
    """Lớp đệm thời gian: trụ năm/tháng theo thời khắc (giờ VN + 1h = giờ Bắc Kinh cùng khoảnh khắc);
    trụ ngày/giờ theo giờ địa phương Việt Nam."""
    e1 = lp_bazi(t_vn + H1)
    e2 = lp_bazi(t_vn)
    return [e1.getYear(), e1.getMonth(), e2.getDay(), e2.getTime()]


def tru_ngay_tho(t_vn):
    e = lp_bazi(t_vn)
    return [e.getYear(), e.getMonth(), e.getDay(), e.getTime()]


# ---------- A. Ngày sinh thật (giờ Mão, phút chưa biết: thử 05:00 và 06:59) ----------
that = {}
for hm in ((5, 0), (5, 59), (6, 59)):
    t = dt.datetime(1998, 10, 25, *hm)
    y = lp_bazi(t + H1).getLunar().getEightChar().getYun(1, 2)
    st = SolarTime.from_ymd_hms(*(t + H1).timetuple()[:6])
    tyme = {}
    for ten, pv in (("mặc định", DefaultChildLimitProvider()), ("phái 1", LunarSect1ChildLimitProvider()),
                    ("phái 2", LunarSect2ChildLimitProvider()), ("Trung Quốc 95", China95ChildLimitProvider())):
        ChildLimit.provider = pv
        c = ChildLimit(st, Gender.MAN)
        e = c.get_end_time()
        tyme[ten] = f"{c.get_year_count()} năm {c.get_month_count()} tháng {c.get_day_count()} ngày → {e.get_year()}-{e.get_month():02d}-{e.get_day():02d}"
    ChildLimit.provider = DefaultChildLimitProvider()
    that[f"{hm[0]:02d}:{hm[1]:02d}"] = {
        "tu_tru_lop_dem": tru_dung(t),
        "tyme4py_tu_tru": str(SolarTime.from_ymd_hms(*t.timetuple()[:6]).get_lunar_hour().get_eight_char()),
        "lunar_python_khoi_van": f"{y.getStartYear()} năm {y.getStartMonth()} tháng {y.getStartDay()} ngày {y.getStartHour()} giờ → {y.getStartSolar().toYmd()}",
        "tyme4py_khoi_van": tyme,
    }
kq["la_so_that"] = that
jq = Solar.fromYmd(1998, 11, 1).getLunar().getJieQiTable()["立冬"]
kq["lap_dong_1998_lunar_python_gio_BK"] = jq.toYmdHms()
kq["giai_doan_I_ghi"] = {"tu_tru": "Mậu Dần / Nhâm Tuất / Ất Tỵ / Kỷ Mão", "khoi_van": "thuận, khoảng 4 năm 6,7–6,8 tháng (khoảng 16–21/05/2003)"}

# ---------- B. Lớp đệm thời gian: sinh ngay sau tiết (theo giờ VN) ----------
ca, sai_tho = 0, 0
mau = []
random.seed(7)
for y in random.sample(range(1901, 2100), 60):
    for i in range(1, 24, 2):  # tyme4py: chỉ số lẻ = 12 "Tiết" (đổi tháng: Tiểu Hàn, Lập Xuân, …); chỉ số chẵn = "Khí"
        st = SolarTerm.from_index(y, i).get_julian_day().get_solar_time()
        t_bk = dt.datetime(st.get_year(), st.get_month(), st.get_day(), st.get_hour(), st.get_minute())
        t_vn = t_bk - H1 + dt.timedelta(minutes=20)  # 20 phút sau thời khắc giao tiết, giờ VN
        dung, tho = tru_dung(t_vn), tru_ngay_tho(t_vn)
        ca += 1
        if dung[:2] != tho[:2]:
            sai_tho += 1
            if len(mau) < 5: mau.append({"gio_VN": str(t_vn), "dung": dung[:2], "nhap_tho": tho[:2]})
kq["lop_dem_tiet_khi"] = {"so_ca": ca, "nhap_tho_sai_tru_thang_hoac_nam": sai_tho, "mau": mau,
                          "ty_le_ngau_nhien_uoc_tinh": "12 lần giao tiết × 1 giờ / 8766 giờ ≈ 0,14% số giờ sinh"}

# ---------- C. lunar-python vs tyme4py cùng đầu vào ----------
g0 = dt.datetime(1901, 3, 1); so_phut = int((dt.datetime(2099, 12, 1) - g0).total_seconds() // 60)
khop = lech = 0
mau_c = []
for _ in range(3000):
    t = g0 + dt.timedelta(minutes=random.randint(0, so_phut))
    if t.hour == 23: continue  # giờ Tý muộn xét riêng ở D
    e = lp_bazi(t)
    a = " ".join([e.getYear(), e.getMonth(), e.getDay(), e.getTime()])
    b = str(SolarTime.from_ymd_hms(t.year, t.month, t.day, t.hour, t.minute, 0).get_lunar_hour().get_eight_char())
    if a == b: khop += 1
    else:
        lech += 1
        if len(mau_c) < 5: mau_c.append([str(t), a, b])
kq["lunar_python_vs_tyme4py"] = {"khop": khop, "lech": lech, "mau": mau_c}

# ---------- D. Giờ Tý muộn 23:30 ----------
t = dt.datetime(2000, 1, 1, 23, 30)
L = Solar.fromYmdHms(2000, 1, 1, 23, 30, 0).getLunar()
e = L.getEightChar()  # lunar-python trả cùng một đối tượng mỗi lần gọi: đọc xong mới đổi phái
e.setSect(1); p1 = [e.getDay(), e.getTime()]
e.setSect(2); p2 = [e.getDay(), e.getTime()]
kq["gio_ty_muon_2000-01-01_23:30"] = {
    "lunar_python_phai_1 (đổi ngày lúc 23h)": p1,
    "lunar_python_phai_2 (đổi ngày lúc 0h)": p2,
    "tyme4py_mac_dinh": str(SolarTime.from_ymd_hms(2000, 1, 1, 23, 30, 0).get_lunar_hour().get_eight_char()),
}

# ---------- E. Lục Hào — najia an các quẻ chuẩn (đáp án theo sách Lục Hào thông dụng) ----------
# params: 6 hào từ dưới lên; 1 = dương tĩnh, 2 = âm tĩnh, 3 = dương động, 4 = âm động
CHUAN = {
    "乾为天": ([1, 1, 1, 1, 1, 1], "乾", (6, 3), ["子孙", "妻财", "父母", "官鬼", "兄弟", "父母"]),
    "坤为地": ([2, 2, 2, 2, 2, 2], "坤", (6, 3), ["兄弟", "父母", "官鬼", "兄弟", "妻财", "子孙"]),
    "天风姤": ([2, 1, 1, 1, 1, 1], "乾", (1, 4), ["父母", "子孙", "兄弟", "官鬼", "兄弟", "父母"]),
    "地天泰": ([1, 1, 1, 2, 2, 2], "坤", (3, 6), ["妻财", "官鬼", "兄弟", "兄弟", "妻财", "子孙"]),
}
lh = {}
for ten, (p, cung, (the, ung), than) in CHUAN.items():
    g = Najia(verbose=0).compile(params=p, date="2024-01-11 10:00").data
    sy = list(g["shiy"][:2])  # najia trả (thế, ứng, …) đã đánh số từ 1
    ok = {"ten": g["name"] == ten, "cung": cung in str(g["gong"]), "the_ung": list(sy) == [the, ung], "luc_than": g["qin6"] == than}
    lh[ten] = {"najia": {"ten": g["name"], "cung": str(g["gong"]), "the_ung": sy, "luc_than": g["qin6"], "nap_giap": g["qinx"]}, "khop": ok}
# Lục thần theo can ngày: ngày Giáp/Ất -> hào 1 là Thanh Long
d = Najia(verbose=0).compile(params=[1, 3, 2, 1, 4, 2], date="2024-01-11 10:00").data
lh["luc_than_theo_ngay"] = {"ngay": d["lunar"]["gz"]["day"], "luc_thu_hao_1_den_6": d["god6"],
                            "tuan_khong": d["lunar"]["xkong"], "hao_dong": d["dong"], "que_bien": str(d["bian"].get("name") if isinstance(d["bian"], dict) else d["bian"])[:60]}
kq["luc_hao_najia"] = lh

json.dump(kq, open("ket_qua/t3_battu_luchao.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=str)
print(json.dumps(kq, ensure_ascii=False, indent=1, default=str)[:7000])
