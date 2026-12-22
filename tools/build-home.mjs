// מחולל home.html מהתוכן שפורסם במערכת הקרן (berelovitz-system ⟶ מסך "האתר" ⟶ "פרסום לאתר").
// מחליף רק שני אזורים בקובץ: טבלת הטקסטים (var TEXT) וקיר הלוגואים של השותפים. כל השאר (עיצוב, קוד) לא נוגע.
//
// שימוש:
//   node tools/build-home.mjs                       # קורא מ-https://berelovitz-system.vercel.app/api/public/site
//   node tools/build-home.mjs --from snapshot.json  # קורא מקובץ (לבדיקה)
//   --check  = לא כותב, רק מדווח אם יש שינוי (קוד יציאה 1 כשיש)
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import crypto from "node:crypto";

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const FILE = path.join(ROOT, "home.html");
const API = process.env.SITE_API ?? "https://berelovitz-system.vercel.app/api/public/site";

const args = process.argv.slice(2);
const fromIdx = args.indexOf("--from");
const check = args.includes("--check");

async function loadSnapshot() {
  if (fromIdx >= 0) return JSON.parse(fs.readFileSync(args[fromIdx + 1], "utf8"));
  const res = await fetch(API, { headers: { accept: "application/json" } });
  if (!res.ok) throw new Error(`API ${res.status}`);
  return res.json();
}

const esc = (s) =>
  String(s).replace(/&/g, "&amp;").replace(/"/g, "&quot;").replace(/</g, "&lt;").replace(/>/g, "&gt;");

// מחרוזת JS בטוחה בתוך <script>: אסור שטקסט יסגור את תגית הסקריפט
const jsString = (v) => JSON.stringify(v).replace(/<\/(script)/gi, "<\\/$1").replace(/<!--/g, "<\\!--");

// רק קישורי http(s) או נתיב יחסי בריפו (partners/x.png). אין javascript: ודומיו
const safeUrl = (u) => /^https?:\/\//i.test(u) || /^[\w./-]+$/.test(u);

// texts = מערך [{key, he, en}] בסדר של האתר
function textBlock(texts, nl) {
  const lang = (code) =>
    `  ${code}: {${nl}` +
    texts.map((t) => `    ${t.key}:${jsString(t[code])}`).join(`,${nl}`) +
    `${nl}  }`;
  return `var TEXT = {${nl}${lang("he")},${nl}${lang("en")}${nl}};`;
}

function partnersBlock(partners, nl) {
  return partners
    .map((p) => {
      const title = esc(p.nameHe);
      const img = `<img src="${esc(p.logoUrl)}" alt="${title}" loading="lazy">`;
      return p.url
        ? `      <a class="logo-cell" href="${esc(p.url)}" target="_blank" rel="noopener" title="${title}">${img}</a>`
        : `      <span class="logo-cell" title="${title}">${img}</span>`;
    })
    .join(nl);
}

function validate(s) {
  const t = s?.texts;
  if (!Array.isArray(t)) throw new Error("snapshot without texts");
  if (t.length < 50) throw new Error(`too few texts (${t.length}), refusing to publish a broken page`);
  const bad = t.filter((x) => !/^[A-Za-z_$][\w$]*$/.test(x.key) || typeof x.he !== "string" || typeof x.en !== "string");
  if (bad.length) throw new Error("bad texts: " + bad.map((x) => x.key).join(", "));
  if (new Set(t.map((x) => x.key)).size !== t.length) throw new Error("duplicate text keys");
  if (!Array.isArray(s.partners)) throw new Error("snapshot without partners");
  const badP = s.partners.filter((p) => !p.nameHe || !safeUrl(p.logoUrl ?? "") || (p.url && !/^https?:\/\//i.test(p.url)));
  if (badP.length) throw new Error("bad partners: " + badP.map((p) => p.nameHe).join(", "));
}

const snap = await loadSnapshot();
validate(snap);

// לוגו שהועלה מהמערכת מגיע ככתובת מלאה: מורידים עותק לריפו (partners/uploaded/) כדי שהאתר לא יהיה תלוי במערכת
const EXT = { "image/png": "png", "image/jpeg": "jpg", "image/webp": "webp" };
const toWrite = [];
for (const p of snap.partners) {
  if (!/^https?:\/\//i.test(p.logoUrl)) continue;
  const res = await fetch(p.logoUrl);
  const ext = EXT[(res.headers.get("content-type") ?? "").split(";")[0]];
  if (!res.ok || !ext) throw new Error(`logo download failed for ${p.nameHe}: ${res.status}`);
  const buf = Buffer.from(await res.arrayBuffer());
  const rel = `partners/uploaded/${crypto.createHash("sha1").update(buf).digest("hex").slice(0, 16)}.${ext}`;
  if (!fs.existsSync(path.join(ROOT, rel))) toWrite.push([rel, buf]);
  p.logoUrl = rel;
}

const original = fs.readFileSync(FILE, "utf8");
const nl = original.includes("\r\n") ? "\r\n" : "\n";
let html = original;

// 1) טבלת הטקסטים
const tStart = html.indexOf("var TEXT = {");
const tEnd = html.indexOf(`${nl}};`, tStart);
if (tStart < 0 || tEnd < 0) throw new Error("TEXT block not found");
html = html.slice(0, tStart) + textBlock(snap.texts, nl) + html.slice(tEnd + nl.length + 2);

// 2) קיר הלוגואים
const wallOpen = '<div class="logo-wall">';
const wStart = html.indexOf(wallOpen);
const wEnd = html.indexOf(`${nl}      </div>`, wStart);
if (wStart < 0 || wEnd < 0) throw new Error("logo wall not found");
html = html.slice(0, wStart + wallOpen.length) + nl + partnersBlock(snap.partners, nl) + html.slice(wEnd);

const changed = html !== original;
if (check) {
  console.log(changed ? "CHANGED" : "UNCHANGED");
  process.exitCode = changed ? 1 : 0; // לא process.exit: בחלונות זה מפיל את node כשחיבור fetch עוד פתוח
} else {
  for (const [rel, buf] of toWrite) {
    fs.mkdirSync(path.dirname(path.join(ROOT, rel)), { recursive: true });
    fs.writeFileSync(path.join(ROOT, rel), buf);
  }
  if (changed) fs.writeFileSync(FILE, html);
  console.log(JSON.stringify({ changed, texts: snap.texts.length, partners: snap.partners.length, publishId: snap.publishId ?? null }));
}
