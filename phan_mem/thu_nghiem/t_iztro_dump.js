// Chạy iztro (npm 2.7.1) trên danh sách đầu vào, ghi kết quả JSON. Không gửi dữ liệu ra mạng.
// node t_iztro_dump.js <vao.json> <ra.json>
const fs = require('fs');
const { astro } = require('iztro');
const [, , fin, fout] = process.argv;
const ds = JSON.parse(fs.readFileSync(fin, 'utf8'));

function chart(a) {
  return {
    soul: a.soul, body: a.body, cuc: a.fiveElementsClass,
    lunar: a.rawDates && a.rawDates.lunarDate ? {
      y: a.rawDates.lunarDate.lunarYear, m: a.rawDates.lunarDate.lunarMonth,
      d: a.rawDates.lunarDate.lunarDay, leap: a.rawDates.lunarDate.isLeap } : null,
    chinese: a.chineseDate,
    palaces: a.palaces.map(p => ({
      b: p.earthlyBranch, name: p.name, body: p.isBodyPalace,
      stars: [...p.majorStars, ...p.minorStars, ...p.adjectiveStars].map(s => [s.name, s.brightness || '', s.mutagen || '']),
      cs: p.changsheng12, bs: p.boshi12, tt: p.suiqian12,
    })),
  };
}

const out = [];
for (const x of ds) {
  const r = { id: x.id };
  for (const lang of ['vi-VN', 'zh-CN']) {
    try {
      const a = x.mode === 'lunar'
        ? astro.byLunar(x.date, x.t, x.gender, !!x.leap, false, lang)
        : astro.bySolar(x.date, x.t, x.gender, false, lang);
      r[lang] = chart(a);
    } catch (e) { r[lang] = { error: String(e) }; }
  }
  out.push(r);
}
fs.writeFileSync(fout, JSON.stringify(out));
console.log('iztro', out.length, 'la so');
