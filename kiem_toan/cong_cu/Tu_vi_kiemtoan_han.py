import json,re,sys
sys.stdout.reconfigure(encoding="utf-8")
CAN=["Giáp","Ất","Bính","Đinh","Mậu","Kỷ","Canh","Tân","Nhâm","Quý"]
CHI=["Tý","Sửu","Dần","Mão","Thìn","Tỵ","Ngọ","Mùi","Thân","Dậu","Tuất","Hợi"]
CUNG={"Mùi":"Mệnh","Thân":"Phụ Mẫu","Dậu":"Phúc Đức","Tuất":"Điền Trạch","Hợi":"Quan Lộc","Tý":"Nô Bộc","Sửu":"Thiên Di","Dần":"Tật Ách","Mão":"Tài Bạch","Thìn":"Tử Tức","Tỵ":"Phu Thê","Ngọ":"Huynh Đệ"}
P=lambda i:i%12; I=CHI.index
def nhom(y): return {2:0,6:0,10:0,8:1,0:1,4:1,5:2,9:2,1:2,11:3,3:3,7:3}[y]
LOC=[2,3,5,6,5,6,8,9,11,0]
menh=7; cuc=6; thuan=True
rows={}
for l in open(r"C:/Users/HUNG/Documents/Tu_vi_luan_giai_toan_bo.md",encoding="utf-8"):
    m=re.match(r"\| (\d{4}) \| (\d+) \| (\S+ \S+) \| (.*)$",l)
    if m and 1998<=int(m.group(1))<=2082:
        c=[x.strip() for x in l.strip().strip("|").split("|")]
        g=lambda s: (re.search(r"\((\S+)\)",s).group(1) if "(" in s else s)
        rows[int(c[0])]=dict(tuoi=int(c[1]),canchi=c[2],TH=g(c[3]),DH=g(c[4]),LDH=g(c[5]),Tue=g(c[6]),Loc=g(c[7]),Kinh=c[8],Da=c[9],Ma=c[10],Khoc=c[11],Hu=c[12])
assert len(rows)==85, len(rows)
lech=[]
for y,r in rows.items():
    a=y-1997; yc=(y+6)%10; ych=(y+8)%12
    tinh={}
    tinh["canchi"]=CAN[yc]+" "+CHI[ych]; tinh["tuoi"]=a
    tinh["TH"]=CHI[P(4+(a-1))]           # nam, năm Dần -> khởi Thìn, đi thuận
    if a<6: tinh["DH"]="—"; tinh["LDH"]="—"
    else:
        k=(a-6)//10; D=P(menh+k); tinh["DH"]=CHI[D]
        n=(a-6)%10+1; X=P(D+6)
        L={1:D,2:X,3:P(X-1),4:X}.get(n, P(X+(n-4)))
        tinh["LDH"]=CHI[L]
    tinh["Tue"]=CHI[ych]; lt=LOC[yc]; tinh["Loc"]=CHI[lt]; tinh["Kinh"]=CHI[P(lt+1)]; tinh["Da"]=CHI[P(lt-1)]
    tinh["Ma"]=CHI[[8,2,11,5][nhom(ych)]]; tinh["Khoc"]=CHI[P(6-ych)]; tinh["Hu"]=CHI[P(6+ych)]
    tinh["Tang==TH"]= CHI[P(ych+2)]==tinh["TH"]; tinh["Ho==xungTH"]=CHI[P(ych+8)]==CHI[P(I(tinh["TH"])+6)]
    for k in ["canchi","tuoi","TH","DH","LDH","Tue","Loc","Kinh","Da","Ma","Khoc","Hu"]:
        if str(tinh[k])!=str(r[k]): lech.append((y,k,tinh[k],r[k]))
    if not(tinh["Tang==TH"] and tinh["Ho==xungTH"]): lech.append((y,"Tang/Hổ"))
print("Số năm so:",len(rows),"| số ô so:",len(rows)*12,"| lệch:",lech)
# đại vận khởi
print("Đại vận khởi tuổi:",cuc,"(Hỏa lục cục), chiều:","thuận" if thuan else "nghịch")
# nguyệt hạn 2027 kiểm
th=I(rows[2027]["TH"]); m1=P(th-(9-1)+3); print("Tháng giêng 2027:",CHI[m1])
