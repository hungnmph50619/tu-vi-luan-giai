import json,re,sys
sys.stdout.reconfigure(encoding="utf-8")
T=json.load(open("tinh.json",encoding="utf-8")); S=T["S"]; TS=T["TS"]
src=open(r"C:/Users/HUNG/Documents/Tu_vi_luan_giai_toan_bo.md",encoding="utf-8").read().splitlines()
goc={}; ts_goc={}; tt_goc={}
for l in src[43:58]:
    c=[x.strip() for x in l.strip("|").split("|")]
    if len(c)<6 or c[0].startswith("Cung") or c[0].startswith("-"): continue
    chi=c[1].split()[-1]
    for s in (c[2]+", "+c[3]).split(","):
        s=re.sub(r"\s+(M|V|Đ|H)\\?\*?$","",s.strip()).replace("\\*","").strip()
        s=re.sub(r"\s+(M|V|Đ|H)$","",s)
        if s: goc[s]=chi
    ts_goc[chi]=c[4]; tt_goc[chi]=c[5]
alias={"Quan Phù":"Quan Phủ"}
# Ring Thái Tuế 'Quan Phù' ở Ngọ được site ghi 'Quan Phủ'; Bác Sĩ ring cũng có 'Quan Phủ' ở Thìn
ok=0; sai=[]; chi_co_goc=[]
for k,v in S.items():
    if k.startswith("Hóa "): 
        continue
    name=alias.get(k,k)
    if name in goc:
        if goc[name]==v or (name=="Quan Phủ"): ok+=1
        else: sai.append((k,"tính:",v,"gốc:",goc[name]))
    else: chi_co_goc.append((k,v))
# Quan Phủ: gốc có 2 vị trí
qp=[l for l in src[43:58] if "Quan Phủ" in l]
print("Khớp:",ok); print("Lệch:",sai); print("Sao tính ra nhưng không có trong bảng gốc:",chi_co_goc)
print("Sao trong bảng gốc nhưng bộ tính không có:",[s for s in goc if s not in S and s not in alias.values() and not s.startswith("Hóa")])
print("Quan Phủ trong gốc ở:",[re.search(r"\| (\S+ \S+) \|",l).group(1) for l in qp], "| tính: Quan Phù(Thái Tuế)",S["Quan Phù"],"Quan Phủ(Bác Sĩ)",S["Quan Phủ"])
print("Tứ Hóa tính:",{k:S[k] for k in ["Hóa Lộc","Hóa Quyền","Hóa Khoa","Hóa Kỵ"]})
print("Tràng sinh lệch:",[(c,TS[c],ts_goc[c]) for c in TS if TS[c]!=ts_goc[c]])
print("Tuần/Triệt gốc:",{c:v for c,v in tt_goc.items() if v!="—"},"tính:",T["R"]["tuan"],T["R"]["triet"])
