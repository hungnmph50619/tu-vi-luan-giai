# Bộ tính lá số Tử Vi độc lập (Nam phái, quy tắc an sao phổ biến) + đổi lịch theo thuật toán Hồ Ngọc Đức
import math, sys, json, re
sys.stdout.reconfigure(encoding="utf-8")
PI=math.pi
def jdFromDate(dd,mm,yy):
    a=(14-mm)//12; y=yy+4800-a; m=mm+12*a-3
    jd=dd+(153*m+2)//5+365*y+y//4-y//100+y//400-32045
    return jd
def newMoon(k):
    T=k/1236.85; T2=T*T; T3=T2*T; dr=PI/180
    Jd1=2415020.75933+29.53058868*k+0.0001178*T2-0.000000155*T3
    Jd1+=0.00033*math.sin((166.56+132.87*T-0.009173*T2)*dr)
    M=359.2242+29.10535608*k-0.0000333*T2-0.00000347*T3
    Mpr=306.0253+385.81691806*k+0.0107306*T2+0.00001236*T3
    F=21.2964+390.67050646*k-0.0016528*T2-0.00000239*T3
    C1=(0.1734-0.000393*T)*math.sin(M*dr)+0.0021*math.sin(2*dr*M)-0.4068*math.sin(Mpr*dr)+0.0161*math.sin(dr*2*Mpr)-0.0004*math.sin(dr*3*Mpr)
    C1+=0.0104*math.sin(dr*2*F)-0.0051*math.sin(dr*(M+Mpr))-0.0074*math.sin(dr*(M-Mpr))+0.0004*math.sin(dr*(2*F+M))
    C1+=-0.0004*math.sin(dr*(2*F-M))-0.0006*math.sin(dr*(2*F+Mpr))+0.0010*math.sin(dr*(2*F-Mpr))+0.0005*math.sin(dr*(2*Mpr+M))
    deltat=0.0003*T*(1-0.0004*T) if False else (-0.000278+0.000265*T+0.000262*T2 if T<-11 else -0.000278+0.000265*T+0.000262*T2)
    if T< -11: deltat=0.001+0.000839*T+0.0002261*T2-0.00000845*T3-0.000000081*T*T3
    return Jd1+C1-deltat
def getNewMoonDay(k,tz): return int(newMoon(k)+0.5+tz/24)
def sunLong(jdn):
    T=(jdn-2451545.0)/36525; T2=T*T; dr=PI/180
    M=357.52910+35999.05030*T-0.0001559*T2-0.00000048*T*T2
    L0=280.46645+36000.76983*T+0.0003032*T2
    DL=(1.914600-0.004817*T-0.000014*T2)*math.sin(dr*M)+(0.019993-0.000101*T)*math.sin(dr*2*M)+0.000290*math.sin(dr*3*M)
    L=(L0+DL)*dr; L=L-PI*2*int(L/(PI*2))
    return L
def getSunLongitude(d,tz): return int(sunLong(d-0.5-tz/24)/PI*6)
def getLunarMonth11(yy,tz):
    off=jdFromDate(31,12,yy)-2415021; k=int(off/29.530588853); nm=getNewMoonDay(k,tz)
    if getSunLongitude(nm,tz)>=9: nm=getNewMoonDay(k-1,tz)
    return nm
def getLeapMonthOffset(a11,tz):
    k=int((a11-2415021.076998695)/29.530588853+0.5); last=0; i=1
    arc=getSunLongitude(getNewMoonDay(k+i,tz),tz)
    while True:
        last=arc; i+=1; arc=getSunLongitude(getNewMoonDay(k+i,tz),tz)
        if not(arc!=last and i<14): break
    return i-1
def solar2lunar(dd,mm,yy,tz=7):
    dayNumber=jdFromDate(dd,mm,yy); k=int((dayNumber-2415021.076998695)/29.530588853)
    monthStart=getNewMoonDay(k+1,tz)
    if monthStart>dayNumber: monthStart=getNewMoonDay(k,tz)
    a11=getLunarMonth11(yy,tz); b11=a11
    if a11>=monthStart: lunarYear=yy; a11=getLunarMonth11(yy-1,tz)
    else: lunarYear=yy+1; b11=getLunarMonth11(yy+1,tz)
    lunarDay=dayNumber-monthStart+1; diff=int((monthStart-a11)/29); leap=0; lunarMonth=diff+11
    if b11-a11>365:
        leapMonthDiff=getLeapMonthOffset(a11,tz)
        if diff>=leapMonthDiff:
            lunarMonth=diff+10
            if diff==leapMonthDiff: leap=1
    if lunarMonth>12: lunarMonth-=12
    if lunarMonth>=11 and diff<4: lunarYear-=1
    return lunarDay,lunarMonth,lunarYear,leap,dayNumber

CAN=["Giáp","Ất","Bính","Đinh","Mậu","Kỷ","Canh","Tân","Nhâm","Quý"]
CHI=["Tý","Sửu","Dần","Mão","Thìn","Tỵ","Ngọ","Mùi","Thân","Dậu","Tuất","Hợi"]
def P(i): return i%12
ld,lm,ly,leap,jd=solar2lunar(25,10,1998)
ycan=(ly+6)%10; ychi=(ly+8)%12
dcan=(jd+9)%10; dchi=(jd+1)%12
mcan=((ycan%5)*2+2+lm-1)%10  # can tháng giêng: Giáp/Kỷ->Bính ...
hchi=3  # Mão
hcan=((dcan%5)*2+hchi)%10
R={"am_lich":f"{ld}/{lm}/{ly} nhuận={leap}","nam":CAN[ycan]+" "+CHI[ychi],"thang":CAN[mcan]+" "+CHI[(lm+1)%12],
   "ngay":CAN[dcan]+" "+CHI[dchi],"gio":CAN[hcan]+" "+CHI[hchi]}
M=lm; D=ld; H=hchi; Y=ychi; YC=ycan
duong = YC%2==0; nam_gioi=True; thuan = (duong and nam_gioi) or ((not duong) and not nam_gioi)
menh=P(2+(M-1)-H); than=P(2+(M-1)+H)
# can cung: can của Dần theo năm
canDan=[2,4,6,8,0][YC%5]
def cancung(p): return (canDan+(p-2))%10
# nạp âm
NAPAM={}
names=["Hải Trung Kim","Lô Trung Hỏa","Đại Lâm Mộc","Lộ Bàng Thổ","Kiếm Phong Kim","Sơn Đầu Hỏa","Giản Hạ Thủy","Thành Đầu Thổ","Bạch Lạp Kim","Dương Liễu Mộc","Tuyền Trung Thủy","Ốc Thượng Thổ","Tích Lịch Hỏa","Tùng Bách Mộc","Trường Lưu Thủy","Sa Trung Kim","Sơn Hạ Hỏa","Bình Địa Mộc","Bích Thượng Thổ","Kim Bạch Kim","Phú Đăng Hỏa","Thiên Hà Thủy","Đại Trạch Thổ","Thoa Xuyến Kim","Tang Đố Mộc","Đại Khê Thủy","Sa Trung Thổ","Thiên Thượng Hỏa","Thạch Lựu Mộc","Đại Hải Thủy"]
def napam(c,ch):
    for i in range(60):
        if i%10==c and i%12==ch: return names[i//2]
mcc=cancung(menh)
na_menh=napam(mcc,menh); na_ban=napam(YC,Y)
CUCMAP={"Thủy":2,"Mộc":3,"Kim":4,"Thổ":5,"Hỏa":6}
cuc=CUCMAP[na_menh.split()[-1]]
R.update(menh=CHI[menh],than=CHI[than],ban_menh=na_ban,cuc=f"{na_menh} -> {cuc} cục", can_menh=CAN[mcc]+" "+CHI[menh])
S={}  # sao -> vị trí
def put(n,p): S[n]=P(p)
# Tử Vi
q=math.ceil(D/cuc); r=q*cuc-D; tv=2+(q-1)+( -r if r%2 else r)
put("Tử Vi",tv); put("Thiên Cơ",tv-1); put("Thái Dương",tv-3); put("Vũ Khúc",tv-4); put("Thiên Đồng",tv-5); put("Liêm Trinh",tv-8)
tp=P(4-S["Tử Vi"]); 
for i,n in enumerate(["Thiên Phủ","Thái Âm","Tham Lang","Cự Môn","Thiên Tướng","Thiên Lương","Thất Sát"]): put(n,tp+i)
put("Phá Quân",tp+10)
LOC=[2,3,5,6,5,6,8,9,11,0]; put("Lộc Tồn",LOC[YC]); put("Kình Dương",LOC[YC]+1); put("Đà La",LOC[YC]-1)
put("Văn Xương",10-H); put("Văn Khúc",4+H); put("Tả Phù",4+M-1); put("Hữu Bật",10-(M-1))
KV={0:(1,7),4:(1,7),6:(1,7),1:(0,8),5:(0,8),2:(11,9),3:(11,9),7:(6,2),8:(3,5),9:(3,5)}
put("Thiên Khôi",KV[YC][0]); put("Thiên Việt",KV[YC][1])
def nhom(y): return {2:0,6:0,10:0,8:1,0:1,4:1,5:2,9:2,1:2,11:3,3:3,7:3}[y]
put("Thiên Mã",[8,2,11,5][nhom(Y)])
put("Địa Kiếp",11+H); put("Địa Không",11-H)
HL=[(1,3),(2,10),(3,10),(9,10)]  # Dần Ngọ Tuất: Hỏa Sửu, Linh Mão; Thân Tý Thìn: Dần,Tuất; Tỵ Dậu Sửu: Mão,Tuất; Hợi Mão Mùi: Dậu,Tuất
h0,l0=HL[nhom(Y)]
put("Hỏa Tinh",h0+H if thuan else h0-H); put("Linh Tinh",l0-H if thuan else l0+H)
R["hoa_linh_phuong_an_khac"]=f"Nếu Hỏa nghịch, Linh thuận: Hỏa {CHI[P(h0-H)]}, Linh {CHI[P(l0+H)]}"
TT=Y
ring=["Thái Tuế","Thiếu Dương","Tang Môn","Thiếu Âm","Quan Phù","Tử Phù","Tuế Phá","Long Đức","Bạch Hổ","Phúc Đức","Điếu Khách","Trực Phù"]
for i,n in enumerate(ring): put(n,TT+i)
bs=["Bác Sĩ","Lực Sĩ","Thanh Long","Tiểu Hao","Tướng Quân","Tấu Thư","Phi Liêm","Hỉ Thần","Bệnh Phù","Đại Hao","Phục Binh","Quan Phủ"]
for i,n in enumerate(bs): put(n,S["Lộc Tồn"]+(i if thuan else -i))
TS=["Tràng Sinh","Mộc Dục","Quan Đới","Lâm Quan","Đế Vượng","Suy","Bệnh","Tử","Mộ","Tuyệt","Thai","Dưỡng"]
tsstart={2:8,3:11,4:5,5:8,6:2}[cuc]
TSP={P(tsstart+(i if thuan else -i)):TS[i] for i in range(12)}
put("Thiên Khốc",6-Y); put("Thiên Hư",6+Y); put("Long Trì",4+Y); put("Phượng Các",10-Y); put("Giải Thần",10-Y)
put("Hồng Loan",3-Y); put("Thiên Hỉ",3-Y+6)
put("Đào Hoa",[3,9,6,0][nhom(Y)]); put("Hoa Cái",[10,4,1,7][nhom(Y)]); put("Kiếp Sát",[11,5,2,8][nhom(Y)])
CQ={2:(5,1),3:(5,1),4:(5,1),5:(8,4),6:(8,4),7:(8,4),8:(11,7),9:(11,7),10:(11,7),11:(2,10),0:(2,10),1:(2,10)}
put("Cô Thần",CQ[Y][0]); put("Quả Tú",CQ[Y][1])
put("Phá Toái",{0:5,6:5,3:5,9:5,2:9,8:9,5:9,11:9,1:1,7:1,4:1,10:1}[Y])
put("Thiên Hình",9+M-1); put("Thiên Riêu",1+M-1); put("Thiên Y",1+M-1)
put("Thiên Không",TT+1)
put("Tam Thai",S["Tả Phù"]+D-1); put("Bát Tọa",S["Hữu Bật"]-(D-1)); put("Ân Quang",S["Văn Xương"]+D-2); put("Thiên Quý",S["Văn Khúc"]-D+2)
TQ=[7,4,5,2,3,9,11,9,10,6]; TPh=[9,8,0,11,3,2,6,5,6,5]
put("Thiên Quan",TQ[YC]); put("Thiên Phúc",TPh[YC])
put("Thiên Trù",[5,6,0,5,6,8,2,6,9,10][YC]); put("Lưu Hà",[9,10,7,8,5,6,4,3,11,2][YC])
put("Quốc Ấn",S["Lộc Tồn"]+8); put("Đường Phù",S["Lộc Tồn"]-7)
put("Văn Tinh",[5,6,8,9,8,9,11,0,2,3][YC])
put("Thiên Đức",9+Y); put("Nguyệt Đức",5+Y); put("Thiên Giải",8+M-1); put("Địa Giải",7+M-1)
put("Thiên Tài",menh+Y); put("Thiên Thọ",than+Y)
put("Thiên Thương",menh+5); put("Thiên Sứ",menh+7)
put("Đẩu Quân",TT-(M-1)+H)
put("Thai Phụ",S["Văn Khúc"]+2); put("Phong Cáo",S["Văn Khúc"]-2)
put("Thiên La",4); put("Địa Võng",10)
TUHOA={0:("Liêm Trinh","Phá Quân","Vũ Khúc","Thái Dương"),1:("Thiên Cơ","Thiên Lương","Tử Vi","Thái Âm"),2:("Thiên Đồng","Thiên Cơ","Văn Xương","Liêm Trinh"),
 3:("Thái Âm","Thiên Đồng","Thiên Cơ","Cự Môn"),4:("Tham Lang","Thái Âm","Hữu Bật","Thiên Cơ"),5:("Vũ Khúc","Tham Lang","Thiên Lương","Văn Khúc"),
 6:("Thái Dương","Vũ Khúc","Thái Âm","Thiên Đồng"),7:("Cự Môn","Thái Dương","Văn Khúc","Văn Xương"),8:("Thiên Lương","Tử Vi","Tả Phù","Vũ Khúc"),9:("Phá Quân","Cự Môn","Thái Âm","Tham Lang")}
for n,s in zip(["Hóa Lộc","Hóa Quyền","Hóa Khoa","Hóa Kỵ"],TUHOA[YC]): put(n,S[s])
# Tuần: chi trống của tuần giáp chứa năm
tuan0=P(Y-YC)  # chi của Giáp đầu tuần
TUAN=[P(tuan0-2),P(tuan0-1)]
TRIET={0:(8,9),5:(8,9),1:(6,7),6:(6,7),2:(4,5),7:(4,5),3:(2,3),8:(2,3),4:(0,1),9:(0,1)}[YC]
R.update(tuan=[CHI[x] for x in TUAN],triet=[CHI[x] for x in TRIET])
json.dump({"R":R,"S":{k:CHI[v] for k,v in S.items()},"TS":{CHI[k]:v for k,v in TSP.items()},"thuan":thuan,"cuc":cuc,"menh":menh},open("tinh.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
print(json.dumps(R,ensure_ascii=False,indent=1))
