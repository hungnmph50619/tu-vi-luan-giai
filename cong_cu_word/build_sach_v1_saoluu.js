const fs = require("fs");
const {
  Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, WidthType, ShadingType,
  AlignmentType, HeadingLevel, Footer, Header, PageNumber, TableOfContents, BorderStyle,
  LevelFormat, VerticalAlign, PageBreak,
} = require("docx");

const SRC = process.argv[2], OUT = process.argv[3];
const lines = fs.readFileSync(SRC, "utf8").replace(/\r/g, "").split("\n");

const FONT = "Times New Roman", EMOJI = "Segoe UI Emoji";
const BODY = 26, TBL = 22;
const P_W = 11906, P_H = 16838;
const MARG = { top: 1304, bottom: 1247, left: 1588, right: 1247, header: 624, footer: 567 };
const CW = P_W - MARG.left - MARG.right; // 9071
const NAVY = "1F3864", BLUE = "2E75B6", GREY = "595959";

// ---------- inline runs ----------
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

// ---------- callouts ----------
const CALL = [
  { re: /^\*\*Cảnh báo/, fill: "FCE4E1", border: "C00000" },
  { re: /^\*\*Quan trọng/, fill: "FFF2CC", border: "BF8F00" },
  { re: /^\*\*Lưu ý/, fill: "E3EEFA", border: BLUE },
  { re: /^\*\*Mẫu/, fill: "F2F2F2", border: "7F7F7F" },
  { re: /^\*\*Tóm tắt/, fill: "E2F0D9", border: "548235" },
];
function callout(text) {
  const m = CALL.find(c => c.re.test(text)) || CALL[2];
  return new Paragraph({
    children: runs(text),
    alignment: AlignmentType.JUSTIFIED,
    shading: { type: ShadingType.CLEAR, color: "auto", fill: m.fill },
    border: {
      left: { style: BorderStyle.SINGLE, size: 24, color: m.border, space: 8 },
      top: { style: BorderStyle.SINGLE, size: 4, color: m.fill, space: 4 },
      bottom: { style: BorderStyle.SINGLE, size: 4, color: m.fill, space: 4 },
      right: { style: BorderStyle.SINGLE, size: 4, color: m.fill, space: 8 },
    },
    indent: { left: 180, right: 180 },
    spacing: { before: 160, after: 200, line: 300 },
  });
}

// ---------- tables ----------
const cb = { style: BorderStyle.SINGLE, size: 4, color: "9DB3CC" };
const borders = { top: cb, bottom: cb, left: cb, right: cb };
function splitRow(l) {
  return l.trim().replace(/^\|/, "").replace(/\|$/, "").split("|").map(s => s.trim());
}
function plain(s) { return s.replace(/\*\*|\*|`/g, ""); }
function cellFill(t) {
  const p = plain(t);
  if (/^⚠/.test(p)) return "FCE4E1";
  if (/^🔹/.test(p)) return "FFF2CC";
  if (/^📘/.test(p)) return "E3EEFA";
  return null;
}
function widths(rows) {
  const n = rows[0].length;
  const w = Array(n).fill(0);
  for (const r of rows) r.forEach((c, i) => {
    const L = plain(c).length;
    w[i] = Math.max(w[i], Math.min(L, 60)) * 0.35 + (w[i] ? w[i] * 0.65 : 0);
  });
  // average-ish length weight with sqrt dampening
  const avg = Array(n).fill(0);
  for (const r of rows) r.forEach((c, i) => { avg[i] += plain(c).length; });
  const raw = avg.map((a, i) => Math.sqrt(a / rows.length + 4) + 0.02 * w[i]);
  const minW = n >= 5 ? 760 : 900;
  let tot = raw.reduce((a, b) => a + b, 0);
  const maxLen = Array(n).fill(0);
  for (const r of rows) r.forEach((c, i) => { maxLen[i] = Math.max(maxLen[i], plain(c).length); });
  const fixed = maxLen.map(L => L <= 3 ? 560 : (L <= 6 ? 820 : 0));
  const freeW = CW - fixed.reduce((a, b) => a + b, 0);
  tot = raw.reduce((a, b, i) => a + (fixed[i] ? 0 : b), 0);
  let cols = raw.map((x, i) => fixed[i] || Math.max(minW, Math.round(freeW * x / tot)));
  // short code-like first columns get narrow
  rows.forEach(() => {});
  const free = cols.reduce((a, b, i) => a + (fixed[i] ? 0 : b), 0);
  cols = cols.map((c, i) => fixed[i] ? c : Math.round(c * freeW / free));
  cols[cols.length - 1] += CW - cols.reduce((a, b) => a + b, 0);
  return cols;
}
function table(block, grid) {
  const rows = block.filter(l => !/^\|\s*-{2,}/.test(l.trim())).map(splitRow);
  const cols = grid ? Array(4).fill(Math.floor(CW / 4)).map((w, i) => i === 3 ? CW - 3 * Math.floor(CW / 4) : w) : widths(rows);
  const tr = rows.map((r, ri) => new TableRow({
    tableHeader: ri === 0 && !grid,
    cantSplit: true,
    children: r.map((c, ci) => {
      const head = ri === 0 && !grid;
      const center = grid && ri > 0 && ri < 3 && ci > 0 && ci < 3;
      const fill = grid ? (center ? "E3EEFA" : (/MỆNH|THÂN/.test(c) ? "FFF2CC" : "FFFFFF")) : (head ? NAVY : (cellFill(c) || (ri % 2 === 0 ? "F3F6FA" : "FFFFFF")));
      return new TableCell({
        width: { size: cols[ci], type: WidthType.DXA },
        borders, verticalAlign: VerticalAlign.CENTER,
        shading: { type: ShadingType.CLEAR, color: "auto", fill },
        margins: { top: 60, bottom: 60, left: 100, right: 100 },
        children: [new Paragraph({
          children: runs(c, { size: TBL, bold: head, color: head ? "FFFFFF" : undefined }),
          spacing: { before: 0, after: 0, line: 264 },
          alignment: center ? AlignmentType.CENTER : AlignmentType.LEFT,
        })],
      });
    }),
  }));
  return new Table({ width: { size: CW, type: WidthType.DXA }, columnWidths: cols, rows: tr });
}

// ---------- body ----------
const body = [];
let olInstance = 0, inOl = false;
let first = true;
let title = ""; let gridNext = false;
for (let i = 0; i < lines.length; i++) {
  const l = lines[i];
  if (!l.trim()) { inOl = false; continue; }
  if (l.trim() === "<!-- grid -->") { gridNext = true; continue; }
  if (l.startsWith("# ")) {
    const t = l.slice(2).trim(); if (!title) title = t;
    body.push(new Paragraph({ heading: HeadingLevel.HEADING_1, alignment: AlignmentType.CENTER, children: runs(t, { size: 36, bold: true, color: NAVY }) }));
    first = false; continue;
  }
  if (l.startsWith("## ")) {
    const t = l.slice(3).trim();
    body.push(new Paragraph({ heading: HeadingLevel.HEADING_2, children: runs(t, { size: 32, bold: true, color: NAVY }), pageBreakBefore: true }));
    continue;
  }
  if (l.startsWith("### ")) {
    body.push(new Paragraph({ heading: HeadingLevel.HEADING_3, children: runs(l.slice(4).trim(), { size: 28, bold: true, color: BLUE }) }));
    continue;
  }
  if (l.trim().startsWith("|")) {
    const blk = [];
    while (i < lines.length && lines[i].trim().startsWith("|")) blk.push(lines[i++]);
    i--;
    body.push(table(blk, gridNext)); gridNext = false;
    body.push(new Paragraph({ children: [], spacing: { before: 0, after: 80 } }));
    continue;
  }
  if (l.startsWith("> ")) { body.push(callout(l.slice(2).trim())); continue; }
  let m;
  if ((m = l.match(/^(\s*)- (.*)$/))) {
    const lvl = Math.min(2, Math.floor(m[1].length / 2));
    body.push(new Paragraph({ numbering: { reference: "bul", level: lvl }, children: runs(m[2]),
      alignment: AlignmentType.JUSTIFIED, spacing: { before: 0, after: 60, line: 300 } }));
    continue;
  }
  if ((m = l.match(/^(\d+)\. (.*)$/))) {
    if (!inOl) { olInstance++; inOl = true; }
    body.push(new Paragraph({ numbering: { reference: "ol", level: 0, instance: olInstance }, children: runs(m[2]),
      alignment: AlignmentType.JUSTIFIED, spacing: { before: 0, after: 60, line: 300 } }));
    continue;
  }
  inOl = false;
  const isNote = /^\*[^*]/.test(l.trim()) && /\*$/.test(l.trim());
  body.push(new Paragraph({
    children: runs(l.trim(), isNote ? { color: GREY } : {}),
    keepNext: /:\**$/.test(l.trim()),
    alignment: AlignmentType.JUSTIFIED,
    spacing: { before: 60, after: 120, line: 312 },
  }));
}

// ---------- cover + toc ----------
const cover = [
  new Paragraph({ children: [], spacing: { before: 2600 } }),
  new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 240 },
    border: { bottom: { style: BorderStyle.SINGLE, size: 12, color: NAVY, space: 12 } },
    children: [new TextRun({ text: "LUẬN GIẢI TỬ VI", font: FONT, size: 48, bold: true, color: NAVY })] }),
  new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 200 },
    children: [new TextRun({ text: "TOÀN BỘ CUỘC ĐỜI", font: FONT, size: 40, bold: true, color: NAVY })] }),
  new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 1400 },
    children: [new TextRun({ text: "PHẦN I. CHUẨN BỊ ĐỌC — bản trình duyệt", font: FONT, size: 30, italics: true, color: BLUE })] }),
  new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 120 },
    children: [new TextRun({ text: "Hệ an sao: Nam phái Việt Nam (hệ thường gắn với Tử Vi Đẩu Số Tân Biên)", font: FONT, size: 24 })] }),
  new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 120 },
    children: [new TextRun({ text: "Ngày sinh theo giấy tờ: 25/10/1998 · Giờ Mão (sau 05:00, theo lời gia đình)", font: FONT, size: 24 })] }),
  new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 1600 },
    children: [new TextRun({ text: "Lập ngày 17/12/2026", font: FONT, size: 24 })] }),
  callout("**Quan trọng:** Đây là Phần I của sách, gửi để duyệt; các phần sau chưa viết. Mọi nhận định Tử Vi là quan niệm truyền thống hoặc diễn giải, không phải kết quả khoa học, không thay thế tư vấn y tế, tài chính hay pháp lý."),
  new Paragraph({ children: [new PageBreak()] }),
  new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 240 },
    children: [new TextRun({ text: "MỤC LỤC", font: FONT, size: 32, bold: true, color: NAVY })] }),
  new TableOfContents("Mục lục", { hyperlink: true, headingStyleRange: "1-3" }),
  new Paragraph({ children: [new PageBreak()] }),
];

const doc = new Document({
  creator: "Sách Tử Vi",
  title: title,
  features: { updateFields: true },
  styles: {
    default: { document: { run: { font: FONT, size: BODY }, paragraph: { spacing: { line: 312 } } } },
    paragraphStyles: [
      { id: "Heading1", name: "Heading 1", basedOn: "Normal", next: "Normal", quickFormat: true,
        run: { font: FONT, size: 36, bold: true, color: NAVY },
        paragraph: { spacing: { before: 240, after: 240 }, keepNext: true, keepLines: true, outlineLevel: 0 } },
      { id: "Heading2", name: "Heading 2", basedOn: "Normal", next: "Normal", quickFormat: true,
        run: { font: FONT, size: 32, bold: true, color: NAVY },
        paragraph: { spacing: { before: 120, after: 200 }, keepNext: true, keepLines: true, outlineLevel: 1,
          border: { bottom: { style: BorderStyle.SINGLE, size: 8, color: BLUE, space: 4 } } } },
      { id: "Heading3", name: "Heading 3", basedOn: "Normal", next: "Normal", quickFormat: true,
        run: { font: FONT, size: 28, bold: true, color: BLUE },
        paragraph: { spacing: { before: 280, after: 120 }, keepNext: true, keepLines: true, outlineLevel: 2 } },
    ],
  },
  numbering: {
    config: [
      { reference: "bul", levels: [
        { level: 0, format: LevelFormat.BULLET, text: "•", alignment: AlignmentType.LEFT,
          style: { paragraph: { indent: { left: 500, hanging: 280 } } } },
        { level: 1, format: LevelFormat.BULLET, text: "–", alignment: AlignmentType.LEFT,
          style: { paragraph: { indent: { left: 960, hanging: 280 } } } },
        { level: 2, format: LevelFormat.BULLET, text: "◦", alignment: AlignmentType.LEFT,
          style: { paragraph: { indent: { left: 1400, hanging: 280 } } } },
      ] },
      { reference: "ol", levels: [
        { level: 0, format: LevelFormat.DECIMAL, text: "%1.", alignment: AlignmentType.LEFT,
          style: { paragraph: { indent: { left: 520, hanging: 340 } } } },
      ] },
    ],
  },
  sections: [{
    properties: { page: { size: { width: P_W, height: P_H }, margin: MARG }, titlePage: true },
    headers: {
      default: new Header({ children: [new Paragraph({ alignment: AlignmentType.RIGHT,
        border: { bottom: { style: BorderStyle.SINGLE, size: 4, color: "BFBFBF", space: 4 } },
        children: [new TextRun({ text: "Luận giải Tử Vi toàn bộ cuộc đời — Phần I. Chuẩn bị đọc", font: FONT, size: 18, italics: true, color: GREY })] })] }),
      first: new Header({ children: [new Paragraph({ children: [] })] }),
    },
    footers: {
      default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER,
        children: [new TextRun({ children: ["Trang ", PageNumber.CURRENT, " / ", PageNumber.TOTAL_PAGES], font: FONT, size: 20, color: GREY })] })] }),
      first: new Footer({ children: [new Paragraph({ children: [] })] }),
    },
    children: [...cover, ...body],
  }],
});

Packer.toBuffer(doc).then(b => { fs.writeFileSync(OUT, b); console.log("written", OUT, body.length); });
