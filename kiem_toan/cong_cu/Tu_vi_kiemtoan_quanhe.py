import json,sys
sys.stdout.reconfigure(encoding="utf-8")
T=json.load(open("tinh.json",encoding="utf-8")); S=T["S"]
CHI=["Tý","Sửu","Dần","Mão","Thìn","Tỵ","Ngọ","Mùi","Thân","Dậu","Tuất","Hợi"]
CUNG={"Mùi":"Mệnh","Thân":"Phụ Mẫu","Dậu":"Phúc Đức","Tuất":"Điền Trạch","Hợi":"Quan Lộc","Tý":"Nô Bộc","Sửu":"Thiên Di (Thân)","Dần":"Tật Ách","Mão":"Tài Bạch","Thìn":"Tử Tức","Tỵ":"Phu Thê","Ngọ":"Huynh Đệ"}
SANG={"Thiên Lương":"Đ","Thất Sát":"M","Thiên Đồng":"H","Vũ Khúc":"M","Thái Dương":"H","Phá Quân":"M","Thiên Cơ":"Đ","Tử Vi":"M","Thiên Phủ":"M","Thái Âm":"H","Tham Lang":"V","Cự Môn":"H","Liêm Trinh":"V","Thiên Tướng":"V"}
SAT=["Kình Dương","Đà La","Hỏa Tinh","Linh Tinh","Địa Không","Địa Kiếp"]
HOA={"Hóa Lộc":"Lộc","Hóa Quyền":"Quyền","Hóa Khoa":"Khoa","Hóa Kỵ":"Kỵ"}
TT={"Thân":"Tuần","Dậu":"Tuần","Tý":"Triệt","Sửu":"Triệt"}
def at(c):
    cs=[f"{k} {SANG[k]}" for k in SANG if S[k]==c] or ["(vô chính diệu)"]
    sat=[k for k in SAT if S[k]==c]; hoa=[HOA[k] for k in HOA if S[k]==c]
    s=", ".join(cs)
    if hoa: s+=" · Hóa "+"/".join(hoa)
    if sat: s+=" · sát: "+", ".join(sat)
    if c in TT: s+=" · "+TT[c]
    return s
P=lambda c,d: CHI[(CHI.index(c)+d)%12]
out=["| Cung | Tại cung | Xung chiếu | Tam hợp (2 cung) | Giáp hai bên |","|---|---|---|---|---|"]
order=["Mùi","Thân","Dậu","Tuất","Hợi","Tý","Sửu","Dần","Mão","Thìn","Tỵ","Ngọ"]
for c in order:
    x=P(c,6); a,b=P(c,4),P(c,8); l,r=P(c,-1),P(c,1)
    out.append(f"| **{CUNG[c]}** ({c}) | {at(c)} | {CUNG[x]}: {at(x)} | {CUNG[a]}: {at(a)}; {CUNG[b]}: {at(b)} | {l}: {at(l)}; {r}: {at(r)} |")
open("quanhe.md","w",encoding="utf-8").write("\n".join(out))
# số sát tinh trong tam phương tứ chính mỗi cung
for c in order:
    tp=[c,P(c,6),P(c,4),P(c,8)]
    print(CUNG[c], "sát trong TPTC:", [k for k in SAT if S[k] in tp], "| Hóa:", [HOA[k] for k in HOA if S[k] in tp])
json.dump({"sao":S,"trang_sinh":T["TS"],"co_ban":T["R"]},open("du_lieu_goc.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
