import json,re,sys
sys.stdout.reconfigure(encoding="utf-8")
T=json.load(open("tinh.json",encoding="utf-8")); S=T["S"]
src=open(r"C:/Users/HUNG/Documents/Tu_vi_luan_giai_toan_bo.md",encoding="utf-8").read().splitlines()
# 1) đếm lại sao trong bảng gốc, giữ cả trùng tên
goc=[]
for l in src[43:58]:
    c=[x.strip() for x in l.strip("|").split("|")]
    if len(c)<6 or c[0].startswith("Cung") or c[0].startswith("-"): continue
    chi=c[1].split()[-1]
    for grp,cell in (("chinh",c[2]),("phu",c[3])):
        for s in cell.split(","):
            s=s.replace("\\*","").strip(); s=re.sub(r"\s+(M|V|Đ|H)$","",s)
            if s: goc.append((s,chi,grp))
print("Tổng mục trong bảng gốc:",len(goc),"| chính tinh:",sum(g=="chinh" for _,_,g in goc),"| phụ (kể cả Hóa):",sum(g=="phu" for _,_,g in goc))
hoa=[x for x in goc if x[0].startswith("Hóa")]; print("Hóa trong cột phụ tinh:",hoa)
names=[x[0] for x in goc]; print("Tên trùng:",{n for n in names if names.count(n)>1})
# so khớp nghiêm: Quan Phủ ở Thìn (vòng Bác Sĩ), Quan Phù (vòng Thái Tuế) site ghi Quan Phủ ở Ngọ
cmp=[]; 
for s,chi,g in goc:
    if s.startswith("Hóa"): continue
    if s=="Quan Phủ":
        ok = (chi==S["Quan Phủ"]) or (chi==S["Quan Phù"]); key="Quan Phủ/Quan Phù"
    else: ok = S.get(s)==chi; key=s
    cmp.append((key,chi,ok))
print("Sao (không kể Hóa) so nghiêm:",len(cmp),"khớp:",sum(o for *_,o in cmp))
print("Lệch:",[c for c in cmp if not c[2]])
# 2) kiểm cột Dấu hiệu
CHI=["Tý","Sửu","Dần","Mão","Thìn","Tỵ","Ngọ","Mùi","Thân","Dậu","Tuất","Hợi"]
TT={"Thân":"Tuần","Dậu":"Tuần","Tý":"Triệt","Sửu":"Triệt"}
nlech=0; n=0
for l in src:
    m=re.match(r"\| (\d{4}) \| (\d+) \|",l)
    if not m: continue
    c=[x.strip() for x in l.strip().strip("|").split("|")]
    if len(c)!=14: continue
    g=lambda s:(re.search(r"\((\S+)\)",s).group(1) if "(" in s else s)
    TH,DH,LDH,Tue,Loc=g(c[3]),g(c[4]),g(c[5]),g(c[6]),g(c[7]); Kinh,Da,Ma=c[8],c[9],c[10]
    sig=[]
    if TH==DH: sig.append("TH trùng ĐH")
    if TH==LDH and DH!="—": sig.append("TH trùng LĐH")
    if Tue=="Mùi": sig.append("L.Thái Tuế nhập Mệnh")
    if Kinh=="Mùi" and TH!="Mùi": sig.append("L.Kình nhập Mệnh")
    if Da=="Mùi" and TH!="Mùi": sig.append("L.Đà nhập Mệnh")
    if Kinh==TH: sig.append("L.Kình nhập TH")
    if Da==TH: sig.append("L.Đà nhập TH")
    if Loc==TH: sig.append("L.Lộc Tồn nhập TH")
    if Kinh=="Ngọ": sig.append("Kình chồng Kình (Ngọ)")
    if Da=="Thìn": sig.append("Đà chồng Đà (Thìn)")
    if Loc=="Tỵ": sig.append("Song Lộc Tồn (Tỵ)")
    if Loc==Ma or Ma=="Tỵ": sig.append(f"Lộc Mã gặp nhau ở {Ma}"+(" + Đà (chiết túc)" if Da==Ma else ""))
    if Loc=="Thân" and Ma!="Thân": sig.append("Lưu Lộc gặp Mã gốc ở Thân (có Tuần)")
    if Ma=="Thân": sig.append("Mã chồng Mã (Thân)")
    if TH in TT: sig.append("TH gặp "+TT[TH])
    goc_sig=set(x.strip() for x in c[13].split(";")) - {"—"}
    n+=1
    if set(sig)!=goc_sig: nlech+=1; print(c[0],"tính:",sig,"| gốc:",goc_sig)
print("Kiểm cột Dấu hiệu:",n,"năm, lệch",nlech)
