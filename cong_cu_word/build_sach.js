/*
 * BỘ XUẤT WORD CHO SÁCH TỬ VI — phiên bản 2
 * Dùng: node build_sach.js <file.md> <file_ra.docx> <cau_hinh.json>
 *
 * Quy ước Markdown:
 *   # PHẦN ...      -> Heading 1 (trang tiêu đề Phần, sang trang mới)
 *   ## Chương ...   -> Heading 2 (luôn sang trang mới)
 *   ### Mục ...     -> Heading 3
 *   #### ...        -> Heading 4 (không vào mục lục)
 *   > **Lưu ý / Quan trọng / Cảnh báo / Mẫu / Tóm tắt ...** -> hộp màu
 *   *dòng in nghiêng trọn dòng* -> chú thích xám
 *   <!-- grid -->  + bảng ngay sau -> thay bằng sơ đồ lá số 4×4 dựng từ tệp dữ liệu (một trang riêng)
 *
 * Builder KHÔNG sửa nội dung: mọi đoạn, bảng, chú thích của Markdown được đưa nguyên văn vào Word.
 * Bản cũ: build_sach_v1_saoluu.js
 */
const fs = require("fs");
const path = require("path");
const {
  Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, WidthType, ShadingType,
  AlignmentType, HeadingLevel, Footer, Header, PageNumber, TableOfContents, BorderStyle,
  LevelFormat, VerticalAlign, HeightRule, TableLayoutType, PageBorderDisplay, PageBorderOffsetFrom,
} = require("docx");

const [SRC, OUT, CFG] = process.argv.slice(2);
if (!SRC || !OUT || !CFG) { console.error("Dùng: node build_sach.js <md> <docx> <config.json>"); process.exit(1); }
const cfg = JSON.parse(fs.readFileSync(CFG, "utf8"));
const cfgDir = path.dirname(path.resolve(CFG));
const lines = fs.readFileSync(SRC, "utf8").replace(/\r/g, "").split("\n");

// ---------- hằng số trình bày ----------
const FONT = "Times New Roman", SYM = "Segoe UI Symbol", EMOJI = "Segoe UI Emoji";
const BODY = 26, TBL = 22;                         // 13pt, 11pt
const P_W = 11906, P_H = 16838;                    // A4
const MARG = { top: 1304, bottom: 1247, left: 1588, right: 1247, header: 624, footer: 567 };
const CW = P_W - MARG.left - MARG.right;           // 9071
const NAVY = "1F3864", BLUE = "2E75B6", GOLD = "B08D3C", GREY = "595959", DARKRED = "9C2A1F";
const LINE = 312;                                  // giãn dòng 1,3
const SP = { body: { before: 0, after: 140, line: LINE }, list: { before: 0, after: 80, line: LINE } };

// ---------- chữ trong dòng: **đậm**, *nghiêng*, `mã`, \* , biểu tượng ----------
const EMO_RE = /(⚠️|⚠|📘|🔹)/;
function runs(text, base = {}) {
  const out = [];
  let bold = false, ital = false, code = false, buf = "";
  const flush = () => {
    if (!buf) return;
    for (const part of buf.split(EMO_RE)) {
      if (!part) continue;
      const emo = EMO_RE.test(part) && part.length <= 2;
      out.push(new TextRun({
        text: part, bold: bold || base.bold, italics: ital || base.italics,
        font: emo ? EMOJI : FONT, size: base.size || BODY,
        color: code ? "7030A0" : base.color,
      }));
    }
    buf = "";
  };
  for (let i = 0; i < text.length; i++) {
    const c = text[i];
    if (c === "\\" && text[i + 1] === "*") { buf += "*"; i++; continue; }
    if (text.startsWith("**", i)) { flush(); bold = !bold; i++; continue; }
    if (c === "*") { flush(); ital = !ital; continue; }
    if (c === "`") { flush(); code = !code; continue; }
    buf += c;
  }
  flush();
  return out;
}
const plain = s => s.replace(/\\\*/g, "#").replace(/\*\*|`|\*/g, "");

// ---------- hộp màu (một phong cách thống nhất: nền nhạt + vạch trái đậm) ----------
const CALL = [
  { re: /^\*\*Cảnh báo/, fill: "FBE4E1", border: "C00000" },
  { re: /^\*\*Quan trọng/, fill: "FFF2CC", border: "BF8F00" },
  { re: /^\*\*Tóm tắt/, fill: "E2F0D9", border: "548235" },
  { re: /^\*\*Mẫu/, fill: "F2F2F2", border: "7F7F7F" },
  { re: /^\*\*Lưu ý/, fill: "E3EEFA", border: BLUE },
];
function callout(text) {
  const m = CALL.find(c => c.re.test(text)) || CALL[4];
  const side = { style: BorderStyle.SINGLE, size: 4, color: m.fill, space: 6 };
  return new Paragraph({
    children: runs(text), alignment: AlignmentType.JUSTIFIED,
    shading: { type: ShadingType.CLEAR, color: "auto", fill: m.fill },
    border: { left: { style: BorderStyle.SINGLE, size: 24, color: m.border, space: 8 }, top: side, bottom: side, right: { ...side, space: 8 } },
    indent: { left: 180, right: 180 }, keepLines: true,
    spacing: { before: 200, after: 240, line: 300 },
  });
}

// ---------- bảng ----------
const cb = { style: BorderStyle.SINGLE, size: 4, color: "9DB3CC" };
const borders = { top: cb, bottom: cb, left: cb, right: cb };
const splitRow = l => l.trim().replace(/^\|/, "").replace(/\|$/, "").split("|").map(s => s.trim());
function cellFill(t) {
  const p = plain(t);
  if (/^⚠/.test(p)) return "FBE4E1";
  if (/^🔹/.test(p)) return "FFF2CC";
  if (/^📘/.test(p)) return "E3EEFA";
  return null;
}
function widths(rows) {
  const n = rows[0].length;
  const avg = Array(n).fill(0), maxL = Array(n).fill(0);
  for (const r of rows) r.forEach((c, i) => { const L = plain(c).length; avg[i] += L; maxL[i] = Math.max(maxL[i], L); });
  const raw = avg.map((a, i) => Math.sqrt(a / rows.length + 4) + 0.008 * Math.min(maxL[i], 80));
  const fixed = maxL.map(L => L <= 3 ? 700 : (L <= 6 ? 880 : 0));
  const freeW = CW - fixed.reduce((a, b) => a + b, 0);
  const minW = n >= 8 ? 560 : (n >= 5 ? 800 : 1000);
  const tot = raw.reduce((a, b, i) => a + (fixed[i] ? 0 : b), 0);
  let cols = raw.map((x, i) => fixed[i] || Math.max(minW, Math.round(freeW * x / tot)));
  const free = cols.reduce((a, b, i) => a + (fixed[i] ? 0 : b), 0);
  cols = cols.map((c, i) => fixed[i] ? c : Math.round(c * freeW / free));
  cols[cols.length - 1] += CW - cols.reduce((a, b) => a + b, 0);
  return cols;
}
function table(block) {
  const rows = block.filter(l => !/^\|\s*:?-{2,}/.test(l.trim())).map(splitRow);
  const cols = widths(rows);
  const fs_ = rows[0].length >= 7 ? 17 : (rows[0].length >= 5 ? 20 : TBL);   // bảng nhiều cột: chữ nhỏ hơn để không tràn
  const small = rows.length <= 12;                 // bảng ngắn: giữ trọn trên một trang
  const tr = rows.map((r, ri) => new TableRow({
    tableHeader: ri === 0, cantSplit: true,
    children: r.map((c, ci) => {
      const head = ri === 0;
      const fill = head ? NAVY : (cellFill(c) || (ri % 2 === 0 ? "F3F6FA" : "FFFFFF"));
      return new TableCell({
        width: { size: cols[ci], type: WidthType.DXA }, borders, verticalAlign: VerticalAlign.CENTER,
        shading: { type: ShadingType.CLEAR, color: "auto", fill },
        margins: { top: 60, bottom: 60, left: fs_ < 20 ? 60 : 100, right: fs_ < 20 ? 60 : 100 },
        children: [new Paragraph({
          children: runs(c, { size: fs_, bold: head, color: head ? "FFFFFF" : undefined }),
          spacing: { before: 0, after: 0, line: 264 },
          keepNext: small && ri < rows.length - 1,
        })],
      });
    }),
  }));
  return new Table({ width: { size: CW, type: WidthType.DXA }, columnWidths: cols, layout: TableLayoutType.FIXED, rows: tr });
}

// ---------- sơ đồ lá số 4×4 (dựng từ tệp dữ liệu đã kiểm toán) ----------
const HOA_COLOR = { "Hóa Lộc": "38761D", "Hóa Quyền": "7030A0", "Hóa Khoa": "1F5FA8", "Hóa Kỵ": "C00000" };
function star(s, opt) {
  const r = [new TextRun({ text: s.ten, font: FONT, size: opt.size, bold: opt.bold, color: opt.color })];
  if (s.do_sang) r.push(new TextRun({ text: " " + s.do_sang + (s.tu_tra ? "*" : ""), font: FONT, size: opt.size - 2, bold: true,
    color: s.do_sang === "H" ? DARKRED : NAVY }));
  return r;
}
function joinStars(list, opt) {
  const out = [];
  list.forEach((s, i) => { if (i) out.push(new TextRun({ text: ", ", font: FONT, size: opt.size, color: opt.color })); out.push(...star(s, opt)); });
  return out;
}
function cungCell(d, w) {
  const fill = d.la_menh ? "FFF2CC" : (d.la_than ? "FBE5D6" : "FFFFFF");
  const strong = d.la_menh || d.la_than;
  const bd = strong ? { style: BorderStyle.SINGLE, size: 12, color: d.la_menh ? "BF8F00" : "C55A11" } : { style: BorderStyle.SINGLE, size: 6, color: "7F8FA6" };
  const P = (children, extra = {}) => new Paragraph({ children, spacing: { before: 0, after: 40, line: 240 }, ...extra });
  const title = [new TextRun({ text: d.cung.toUpperCase(), font: FONT, size: 21, bold: true, color: NAVY })];
  if (d.la_than) title.push(new TextRun({ text: "  ◆ THÂN", font: FONT, size: 18, bold: true, color: "C55A11" }));
  const kids = [
    P(title, { border: { bottom: { style: BorderStyle.SINGLE, size: 4, color: "BFBFBF", space: 2 } } }),
    P([new TextRun({ text: d.can_chi, font: FONT, size: 18, italics: true, color: GREY })]),
    P(joinStars(d.chinh_tinh, { size: 22, bold: true, color: "000000" })),
  ];
  if (d.tu_hoa.length) kids.push(P(d.tu_hoa.map((h, i) => new TextRun({ text: (i ? ", " : "") + h.ten, font: FONT, size: 19, bold: true, color: HOA_COLOR[h.ten] }))));
  if (d.sat_tinh.length) kids.push(P(joinStars(d.sat_tinh, { size: 19, bold: true, color: DARKRED })));
  kids.push(P(joinStars(d.phu_tinh, { size: 18, color: "262626" })));
  const foot = [new TextRun({ text: d.trang_sinh, font: FONT, size: 17, italics: true, color: GREY })];
  if (d.tuan_triet) foot.push(new TextRun({ text: "   " }), new TextRun({ text: " " + d.tuan_triet.toUpperCase() + " ", font: FONT, size: 17, bold: true, color: "FFFFFF",
    shading: { type: ShadingType.CLEAR, color: "auto", fill: d.tuan_triet === "Tuần" ? "5B6F8E" : "7F3F3F" } }));
  kids.push(P(foot, { spacing: { before: 60, after: 0 } }));
  return new TableCell({ width: { size: w, type: WidthType.DXA }, verticalAlign: VerticalAlign.TOP,
    borders: { top: bd, bottom: bd, left: bd, right: bd },
    shading: { type: ShadingType.CLEAR, color: "auto", fill }, margins: { top: 70, bottom: 50, left: 90, right: 80 }, children: kids });
}
function centerCell(info, w) {
  const g = { style: BorderStyle.DOUBLE, size: 6, color: GOLD };
  const kids = [
    new Paragraph({ alignment: AlignmentType.CENTER, spacing: { before: 120, after: 40 },
      children: [new TextRun({ text: "LÁ SỐ TỬ VI", font: FONT, size: 30, bold: true, color: NAVY, characterSpacing: 40 })] }),
    new Paragraph({ alignment: AlignmentType.CENTER, spacing: { before: 0, after: 140 },
      border: { bottom: { style: BorderStyle.SINGLE, size: 6, color: GOLD, space: 4 } }, indent: { left: 900, right: 900 },
      children: [new TextRun({ text: "◆", font: SYM, size: 16, color: GOLD })] }),
  ];
  for (const [k, v] of info) kids.push(new Paragraph({ spacing: { before: 0, after: 50, line: 252 }, indent: { left: 160, right: 120 },
    children: [new TextRun({ text: k + ": ", font: FONT, size: 20, bold: true, color: NAVY }), new TextRun({ text: v, font: FONT, size: 20 })] }));
  return new TableCell({ width: { size: w, type: WidthType.DXA }, columnSpan: 2, rowSpan: 2, verticalAlign: VerticalAlign.CENTER,
    borders: { top: g, bottom: g, left: g, right: g },
    shading: { type: ShadingType.CLEAR, color: "auto", fill: "FBF8F0" }, children: kids });
}
function gridBlock(data, note) {
  const C = data.cung, w = [2268, 2268, 2268, CW - 3 * 2268];
  const row = cells => new TableRow({ height: { value: 3150, rule: HeightRule.ATLEAST }, cantSplit: true, children: cells });
  const t = new Table({
    width: { size: CW, type: WidthType.DXA }, columnWidths: w, layout: TableLayoutType.FIXED,
    rows: [
      row(["Tỵ", "Ngọ", "Mùi", "Thân"].map((k, i) => cungCell(C[k], w[i]))),
      row([cungCell(C["Thìn"], w[0]), centerCell(data.thong_tin_chung, w[1] + w[2]), cungCell(C["Dậu"], w[3])]),
      row([cungCell(C["Mão"], w[0]), cungCell(C["Tuất"], w[3])]),
      row(["Dần", "Sửu", "Tý", "Hợi"].map((k, i) => cungCell(C[k], w[i]))),
    ],
  });
  const s = (text, o = {}) => new TextRun({ text, font: FONT, size: 19, ...o });
  const out = [
    new Paragraph({ pageBreakBefore: true, alignment: AlignmentType.CENTER, spacing: { before: 0, after: 160 }, keepNext: true,
      children: [new TextRun({ text: "SƠ ĐỒ LÁ SỐ", font: FONT, size: 30, bold: true, color: NAVY, characterSpacing: 30 })] }),
    t,
    new Paragraph({ spacing: { before: 120, after: 40, line: 252 }, alignment: AlignmentType.CENTER, children: [
      s("Độ sáng: ", { bold: true }), s("M miếu · V vượng · Đ đắc · "), s("H hãm", { color: DARKRED, bold: true }),
      s("   ·   Tứ Hóa: ", { bold: true }),
      ...Object.entries(HOA_COLOR).map(([k, c], i) => s((i ? ", " : "") + k, { bold: true, color: c })),
      s("   ·   Sát tinh: ", { bold: true }), s("chữ đỏ sẫm", { color: DARKRED, bold: true }),
    ] }),
    new Paragraph({ spacing: { before: 0, after: 80, line: 252 }, alignment: AlignmentType.CENTER, children: [
      s("Ô nền vàng: cung Mệnh · Ô nền cam nhạt: cung Thân (cư Thiên Di) · Dấu *: độ sáng tự tra theo bảng của hệ đã chọn", { color: GREY }),
    ] }),
  ];
  if (note) out.push(new Paragraph({ children: runs(note, { color: GREY, size: 21 }), alignment: AlignmentType.JUSTIFIED, spacing: { before: 60, after: 0, line: 264 } }));
  return out;
}

// ---------- thân sách ----------
const body = [];
let olInstance = 0, inOl = false, breakNext = false;
const push = p => body.push(p);
function para(opts) {                               // đoạn đầu tiên sau sơ đồ lá số sang trang mới
  if (breakNext) { opts.pageBreakBefore = true; breakNext = false; }
  return new Paragraph(opts);
}
const gridData = cfg.du_lieu_so_do ? JSON.parse(fs.readFileSync(path.resolve(cfgDir, cfg.du_lieu_so_do), "utf8")) : null;

for (let i = 0; i < lines.length; i++) {
  const l = lines[i];
  const t = l.trim();
  if (!t) { inOl = false; continue; }
  if (t === "<!-- grid -->") {
    const md = [];
    while (i + 1 < lines.length && lines[i + 1].trim().startsWith("|")) md.push(lines[++i]);
    let note = null, j = i + 1;
    while (j < lines.length && !lines[j].trim()) j++;
    if (j < lines.length && /^\*Chú thích/.test(lines[j].trim())) { note = lines[j].trim(); i = j; }
    if (!gridData) { push(table(md)); if (note) push(para({ children: runs(note, { color: GREY }), spacing: SP.body })); continue; }
    body.push(...gridBlock(gridData, note));
    breakNext = true;
    continue;
  }
  if (t.startsWith("<!--")) continue;
  if (l.startsWith("# ")) {
    breakNext = false;
    push(new Paragraph({ heading: HeadingLevel.HEADING_1, pageBreakBefore: true, children: runs(t.slice(2)) }));
    push(new Paragraph({ alignment: AlignmentType.CENTER, spacing: { before: 0, after: 480 }, children: [new TextRun({ text: "◆   ◆   ◆", font: SYM, size: 20, color: GOLD })] }));
    continue;
  }
  if (l.startsWith("## ")) { breakNext = false; push(new Paragraph({ heading: HeadingLevel.HEADING_2, pageBreakBefore: true, children: runs(t.slice(3)) })); continue; }
  if (l.startsWith("### ")) { push(para({ heading: HeadingLevel.HEADING_3, children: runs(t.slice(4)) })); continue; }
  if (l.startsWith("#### ")) { push(para({ heading: HeadingLevel.HEADING_4, children: runs(t.slice(5)) })); continue; }
  if (t.startsWith("|")) {
    const blk = [];
    while (i < lines.length && lines[i].trim().startsWith("|")) blk.push(lines[i++]);
    i--;
    if (breakNext) push(para({ children: [], spacing: { before: 0, after: 0, line: 240 } }));
    push(table(blk));
    push(new Paragraph({ children: [], spacing: { before: 0, after: 100, line: 240 } }));
    continue;
  }
  if (t.startsWith("> ")) { if (breakNext) push(para({ children: [], spacing: { before: 0, after: 0, line: 240 } })); push(callout(t.slice(2))); continue; }
  let m;
  if ((m = l.match(/^(\s*)- (.*)$/))) {
    const lvl = Math.min(2, Math.floor(m[1].length / 2));
    push(para({ numbering: { reference: "bul", level: lvl }, children: runs(m[2]), alignment: AlignmentType.JUSTIFIED, spacing: SP.list,
      keepNext: /:\**$/.test(m[2].trim()) }));
    continue;
  }
  if ((m = l.match(/^(\d+)\. (.*)$/))) {
    if (!inOl) { olInstance++; inOl = true; }
    push(para({ numbering: { reference: "ol", level: 0, instance: olInstance }, children: runs(m[2]), alignment: AlignmentType.JUSTIFIED, spacing: SP.list }));
    continue;
  }
  inOl = false;
  const isNote = /^\*[^*]/.test(t) && /\*$/.test(t);
  push(para({ children: runs(t, isNote ? { color: GREY } : {}), alignment: AlignmentType.JUSTIFIED, spacing: SP.body,
    keepNext: /:\**$/.test(t) }));
}

// ---------- bìa ----------
const cv = cfg.bia;
const C = (children, extra = {}) => new Paragraph({ alignment: AlignmentType.CENTER, children, ...extra });
const goldRule = ind => C([], { border: { bottom: { style: BorderStyle.SINGLE, size: 8, color: GOLD, space: 1 } }, indent: { left: ind, right: ind }, spacing: { before: 0, after: 0 } });
const noB = { style: BorderStyle.NONE, size: 0, color: "FFFFFF" };
const none4 = { top: noB, bottom: noB, left: noB, right: noB };
const partTable = new Table({
  alignment: AlignmentType.CENTER, width: { size: 4200, type: WidthType.DXA }, columnWidths: [4200], layout: TableLayoutType.FIXED,
  rows: [new TableRow({ children: [new TableCell({
    width: { size: 4200, type: WidthType.DXA }, shading: { type: ShadingType.CLEAR, color: "auto", fill: NAVY },
    borders: { top: { style: BorderStyle.SINGLE, size: 18, color: GOLD }, bottom: { style: BorderStyle.SINGLE, size: 18, color: GOLD }, left: noB, right: noB },
    margins: { top: 180, bottom: 180 },
    children: [
      C([new TextRun({ text: cv.phan_so, font: FONT, size: 36, bold: true, color: "FFFFFF", characterSpacing: 60 })], { spacing: { after: 40 } }),
      C([new TextRun({ text: cv.phan_ten, font: FONT, size: 24, color: "F2E6C9", characterSpacing: 20 })], { spacing: { after: 0 } }),
    ] })] })],
});
const partsList = new Table({
  alignment: AlignmentType.CENTER, width: { size: 4600, type: WidthType.DXA }, columnWidths: [500, 4100], layout: TableLayoutType.FIXED,
  rows: cv.cac_phan.map(([so, ten]) => {
    const cur = so === cv.phan_hien_tai;
    return new TableRow({ children: [
      new TableCell({ width: { size: 500, type: WidthType.DXA }, borders: none4,
        children: [new Paragraph({ alignment: AlignmentType.RIGHT, spacing: { after: 30 }, children: [new TextRun({ text: cur ? "●" : "○", font: SYM, size: 18, color: cur ? GOLD : "A6A6A6" })] })] }),
      new TableCell({ width: { size: 4100, type: WidthType.DXA }, borders: none4,
        children: [new Paragraph({ spacing: { after: 30 }, indent: { left: 120 }, children: [
          new TextRun({ text: (cv.nhan_phan || "Phần") + " " + so + ". " + ten, font: FONT, size: 21, bold: cur, color: cur ? NAVY : "8C8C8C" }),
          new TextRun({ text: cur ? "   (bản này)" : "", font: FONT, size: 19, italics: true, color: GOLD }),
        ] })] }),
    ] });
  }),
});
const cover = [
  C([new TextRun({ text: cv.dong_tren, font: FONT, size: 22, color: GOLD, characterSpacing: 120, bold: true })], { spacing: { before: 700, after: 120 } }),
  C([new TextRun({ text: "◆   ◆   ◆", font: SYM, size: 18, color: GOLD })], { spacing: { after: 640 } }),
  C([new TextRun({ text: cv.ten_sach, font: FONT, size: 64, bold: true, color: NAVY, characterSpacing: 40 })], { spacing: { after: 120 } }),
  C([new TextRun({ text: cv.phu_de, font: FONT, size: 32, color: NAVY, characterSpacing: 80 })], { spacing: { after: 240 } }),
  goldRule(2600),
  C([new TextRun({ text: cv.dong_gioi_thieu, font: FONT, size: 22, italics: true, color: GREY })], { spacing: { before: 200, after: 640 } }),
  partTable,
  C([], { spacing: { before: 0, after: 300 } }),
  partsList,
  C([], { spacing: { before: 0, after: 600 } }),
  C([new TextRun({ text: cv.nhan_tac_gia, font: FONT, size: 20, color: GREY, characterSpacing: 40 })], { spacing: { after: 60 } }),
  C([new TextRun({ text: cv.tac_gia, font: FONT, size: 28, bold: true, color: NAVY })], { spacing: { after: 60 } }),
  C([new TextRun({ text: cv.tac_gia_phu, font: FONT, size: 20, italics: true, color: GREY })], { spacing: { after: 420 } }),
  goldRule(3800),
  C([new TextRun({ text: cv.phien_ban, font: FONT, size: 20, color: GREY })], { spacing: { before: 120, after: 60 } }),
  C([new TextRun({ text: cv.canh_bao, font: FONT, size: 17, italics: true, color: "8C8C8C" })], { indent: { left: 600, right: 600 } }),
];

// ---------- mục lục ----------
const toc = [
  C([new TextRun({ text: "MỤC LỤC", font: FONT, size: 34, bold: true, color: NAVY, characterSpacing: 40 })], { spacing: { before: 0, after: 120 } }),
  C([new TextRun({ text: "◆", font: SYM, size: 16, color: GOLD })], { spacing: { after: 300 } }),
  new TableOfContents("Mục lục", { hyperlink: true, headingStyleRange: "1-3" }),
];

// ---------- tài liệu ----------
const hStyle = (id, name, size, color, before, after, lvl, extra = {}) => ({
  id, name, basedOn: "Normal", next: "Normal", quickFormat: true,
  run: { font: FONT, size, bold: true, color },
  paragraph: { spacing: { before, after }, keepNext: true, keepLines: true, outlineLevel: lvl, ...extra },
});
const gb = { style: BorderStyle.DOUBLE, size: 12, color: GOLD, space: 24 };
const doc = new Document({
  creator: cv.tac_gia, title: cv.ten_sach + " — " + cv.phan_so, features: { updateFields: true },
  styles: {
    default: { document: { run: { font: FONT, size: BODY }, paragraph: { spacing: { line: LINE } } } },
    paragraphStyles: [
      hStyle("Heading1", "Heading 1", 44, NAVY, 2600, 200, 0, { alignment: AlignmentType.CENTER }),
      hStyle("Heading2", "Heading 2", 34, NAVY, 0, 280, 1, { border: { bottom: { style: BorderStyle.SINGLE, size: 8, color: GOLD, space: 6 } } }),
      hStyle("Heading3", "Heading 3", 28, BLUE, 320, 140, 2),
      hStyle("Heading4", "Heading 4", 26, NAVY, 240, 100, 3),
      { id: "TOC1", name: "toc 1", basedOn: "Normal", next: "Normal", run: { font: FONT, size: 24, bold: true, color: NAVY }, paragraph: { spacing: { before: 200, after: 60 } } },
      { id: "TOC2", name: "toc 2", basedOn: "Normal", next: "Normal", run: { font: FONT, size: 24, bold: true }, paragraph: { spacing: { before: 100, after: 40 }, indent: { left: 280 } } },
      { id: "TOC3", name: "toc 3", basedOn: "Normal", next: "Normal", run: { font: FONT, size: 23 }, paragraph: { spacing: { before: 0, after: 30 }, indent: { left: 640 } } },
    ],
  },
  numbering: { config: [
    { reference: "bul", levels: [
      { level: 0, format: LevelFormat.BULLET, text: "•", alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 500, hanging: 280 } } } },
      { level: 1, format: LevelFormat.BULLET, text: "–", alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 960, hanging: 280 } } } },
      { level: 2, format: LevelFormat.BULLET, text: "◦", alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 1400, hanging: 280 } } } },
    ] },
    { reference: "ol", levels: [{ level: 0, format: LevelFormat.DECIMAL, text: "%1.", alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 520, hanging: 340 } } } }] },
  ] },
  sections: [
    { // bìa: không đầu trang, không số trang, khung viền kép
      properties: { page: { size: { width: P_W, height: P_H }, margin: { top: 1134, bottom: 1134, left: 1418, right: 1418 },
        borders: { pageBorderTop: gb, pageBorderBottom: gb, pageBorderLeft: gb, pageBorderRight: gb,
          pageBorders: { display: PageBorderDisplay.ALL_PAGES, offsetFrom: PageBorderOffsetFrom.PAGE } } } },
      children: cover,
    },
    { // nội dung: số trang bắt đầu từ 1
      properties: { page: { size: { width: P_W, height: P_H }, margin: MARG, pageNumbers: { start: 1 } } },
      headers: { default: new Header({ children: [new Paragraph({ alignment: AlignmentType.RIGHT,
        border: { bottom: { style: BorderStyle.SINGLE, size: 4, color: "BFBFBF", space: 4 } },
        children: [new TextRun({ text: cfg.dau_trang, font: FONT, size: 18, italics: true, color: GREY })] })] }) },
      footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER,
        children: [new TextRun({ children: ["— ", PageNumber.CURRENT, " —"], font: FONT, size: 20, color: GREY })] })] }) },
      children: [...toc, ...body],
    },
  ],
});
Packer.toBuffer(doc).then(b => { fs.writeFileSync(OUT, b); console.log("Đã ghi", OUT, "| khối nội dung:", body.length); });
