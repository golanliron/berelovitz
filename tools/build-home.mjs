// מחולל home.html מהתוכן שפורסם במערכת הקרן (berelovitz-system ⟶ מסך "האתר" ⟶ "פרסום לאתר").
// מחליף רק שלושה דברים בקובץ: טבלת הטקסטים (var TEXT), קיר הלוגואים של השותפים, ו-src של תמונות שמסומנות data-slot.
// כל השאר (עיצוב, קוד) לא נוגע.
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
// home.html הוא עכשיו גרסה 3 החיה (נבנית ב-tools/v3/make_v3.py). הבסיס שהמערכת מעדכנת הוא home-base.html.
const FILE = path.join(ROOT, "home-base.html");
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
      // השם באנגלית מהאדמין. מוצג כשהאתר באנגלית (tools/v3/attr_en.py)
      const en = (a) => (p.nameEn ? ` data-en-${a}="${esc(p.nameEn)}"` : "");
      const img = `<img src="${esc(p.logoUrl)}" alt="${title}"${en("alt")} loading="lazy">`;
      return p.url
        ? `      <a class="logo-cell" href="${esc(p.url)}" target="_blank" rel="noopener" title="${title}"${en("title")}>${img}</a>`
        : `      <span class="logo-cell" title="${title}"${en("title")}>${img}</span>`;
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
  // v3: תמונות במקומות קבועים. נתיב בריפו חייב להיות קובץ קיים, וכתובת מלאה רק https
  for (const sl of s.slots ?? []) {
    if (!/^[A-Za-z]\w*$/.test(sl.key)) throw new Error("bad slot key " + sl.key);
    if (/^https?:\/\//i.test(sl.src)) continue;
    if (!(sl.key === "p_heroVideo" ? /^\w[\w./-]*\.mp4$/i : /^\w[\w./-]*\.(png|jpe?g|webp|svg)$/i).test(sl.src) || sl.src.includes("..")) throw new Error(`bad slot src ${sl.key}`);
    if (!fs.existsSync(path.join(ROOT, sl.src))) throw new Error(`slot ${sl.key}: file not in repo: ${sl.src}`);
  }
}

const snap = await loadSnapshot();
validate(snap);

// קובץ שהועלה מהמערכת מגיע ככתובת מלאה: מורידים עותק לריפו כדי שהאתר לא יהיה תלוי במערכת.
// שם הקובץ = טביעת התוכן, כך שאותו קובץ לא נשמר פעמיים
const EXT = { "image/png": "png", "image/jpeg": "jpg", "image/webp": "webp", "video/mp4": "mp4" };
const toWrite = [];
async function download(url, dir, what) {
  const res = await fetch(url);
  const ext = EXT[(res.headers.get("content-type") ?? "").split(";")[0]];
  if (!res.ok || !ext || (ext === "mp4") !== (what === "p_heroVideo")) throw new Error(`download failed for ${what}: ${res.status}`);
  const buf = Buffer.from(await res.arrayBuffer());
  const rel = `${dir}/${crypto.createHash("sha1").update(buf).digest("hex").slice(0, 16)}.${ext}`;
  if (!fs.existsSync(path.join(ROOT, rel)) && !toWrite.some(([r]) => r === rel)) toWrite.push([rel, buf]);
  return rel;
}
for (const p of snap.partners) {
  if (/^https?:\/\//i.test(p.logoUrl)) p.logoUrl = await download(p.logoUrl, "partners/uploaded", p.nameHe);
}
for (const sl of snap.slots ?? []) {
  if (/^https?:\/\//i.test(sl.src)) sl.src = await download(sl.src, "media", sl.key);
}

// טקסטים של העמודים הפנימיים ושל גרסה 3 (מפתח x_<עמוד>_<מזהה>) לא נכנסים לטבלת TEXT:
// הם נשמרים ב-tools/v3/admin-texts.json, ו-tools/v3/make_v3.py מחליף אותם בעמודים.
const PAGE_KEY = /^x_[a-z]+_([0-9a-f]{10})$/;
const pageTexts = snap.texts.filter((t) => PAGE_KEY.test(t.key));
snap.texts = snap.texts.filter((t) => !PAGE_KEY.test(t.key));
const OV_FILE = path.join(ROOT, "tools", "v3", "admin-texts.json");
const ovEntries = pageTexts.map((t) => [t.key.match(PAGE_KEY)[1], { he: t.he, en: t.en }]).sort(([a], [b]) => (a < b ? -1 : 1));
const ovBody = ovEntries.length
  ? "{\n" + ovEntries.map(([id, v]) => ` ${JSON.stringify(id)}: ${JSON.stringify(v)}`).join(",\n") + "\n}\n"
  : "{}\n";
const ovOriginal = fs.existsSync(OV_FILE) ? fs.readFileSync(OV_FILE, "utf8").replace(/\r\n/g, "\n") : "";
const ovChanged = ovBody !== ovOriginal;

// תמונות של עמודי גרסה 3 (מפתח p_...) לא מסומנות ב-home-base.html:
// הבחירה נשמרת ב-tools/v3/admin-photos.json, ו-tools/v3/make_v3.py מחליף את הקובץ בעמודים.
const pagePhotos = (snap.slots ?? []).filter((sl) => sl.key.startsWith("p_"));
snap.slots = (snap.slots ?? []).filter((sl) => !sl.key.startsWith("p_"));
const PH_FILE = path.join(ROOT, "tools", "v3", "admin-photos.json");
const phEntries = pagePhotos.map((sl) => [sl.key, sl.src]).sort(([a], [b]) => (a < b ? -1 : 1));
const phBody = phEntries.length
  ? "{\n" + phEntries.map(([k, v]) => ` ${JSON.stringify(k)}: ${JSON.stringify(v)}`).join(",\n") + "\n}\n"
  : "{}\n";
const phOriginal = fs.existsSync(PH_FILE) ? fs.readFileSync(PH_FILE, "utf8").replace(/\r\n/g, "\n") : "";
const phChanged = phBody !== phOriginal;

// סיפורי העשייה: נשמרים ב-tools/v3/admin-stories.json, ו-make_v3.py בונה מהם את עמוד ההשפעה.
// תמונה שהועלתה מהמערכת יורדת לריפו; נתיב בריפו חייב להיות קובץ קיים.
const ST_FILE = path.join(ROOT, "tools", "v3", "admin-stories.json");
const stories = snap.stories ?? [];
for (const st of stories) {
  const pairs = [st.org, st.title, st.text];
  if (!/^[\w-]{1,40}$/.test(st.id ?? "") || !pairs.every((p) => Array.isArray(p) && p.length === 2 && p.every((x) => typeof x === "string" && x.trim())) || !(st.width > 0 && st.height > 0))
    throw new Error(`bad story ${st.id}`);
  if (st.num && !st.cap) throw new Error(`story ${st.id}: number without caption`);
  if (/^https:\/\//i.test(st.photo)) st.photo = await download(st.photo, "media", `story ${st.id}`);
  else if (!/^\w[\w./-]*\.(png|jpe?g|webp)$/i.test(st.photo) || st.photo.includes("..") || !fs.existsSync(path.join(ROOT, st.photo))) throw new Error(`story ${st.id}: bad photo ${st.photo}`);
}
if (new Set(stories.map((s) => s.id)).size !== stories.length) throw new Error("duplicate story ids");
const STORY_KEYS = ["id", "focus", "org", "title", "text", "teaser", "num", "cap", "more", "credit", "source", "orgScope", "photo", "width", "height"];
const stOriginal = fs.existsSync(ST_FILE) ? fs.readFileSync(ST_FILE, "utf8").replace(/\r\n/g, "\n") : "";
// צילום מצב ישן, מלפני הסיפורים: לא נוגעים בקובץ
const stBody = stories.length ? JSON.stringify(stories.map((s) => Object.fromEntries(STORY_KEYS.map((k) => [k, s[k] ?? null]))), null, 1) + "\n" : stOriginal;
const stChanged = stBody !== stOriginal;

// קולות קוראים פתוחים: תמיד לפי המצב במערכת עכשיו, גם בלי פרסום. tools/v3/admin_calls.py מציג אותם.
const CL_FILE = path.join(ROOT, "tools", "v3", "admin-calls.json");
const day = (iso, loc) => new Intl.DateTimeFormat(loc, { day: "numeric", month: "long", year: "numeric", timeZone: "Asia/Jerusalem" }).format(new Date(iso));
const calls = (snap.openCalls ?? []).map((c) => {
  if (!c.name || !/^https:\/\/[\w.-]+\/call\/[\w-]+$/.test(c.url ?? "") || (c.openUntil && Number.isNaN(Date.parse(c.openUntil)))) throw new Error("bad open call " + c.name);
  return {
    name: [c.name, c.nameEn || c.name],
    desc: c.description ? [c.description, c.descriptionEn || ""] : null,
    until: c.openUntil ?? null,
    untilHe: c.openUntil ? day(c.openUntil, "he-IL") : null,
    untilEn: c.openUntil ? day(c.openUntil, "en-US") : null,
    url: c.url,
  };
});
const clOriginal = fs.existsSync(CL_FILE) ? fs.readFileSync(CL_FILE, "utf8").replace(/\r\n/g, "\n") : "";
const clBody = JSON.stringify(calls, null, 1) + "\n";
const clChanged = clBody !== clOriginal;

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

// 3) תמונות במקומות קבועים: רק ה-src של תגית img שמסומנת data-slot="<key>"
for (const sl of snap.slots ?? []) {
  const re = new RegExp(`<img\\b[^>]*\\bdata-slot="${sl.key}"[^>]*>`, "g");
  const tags = html.match(re) ?? [];
  if (!tags.length) throw new Error(`slot ${sl.key} not found in home.html`);
  html = html.replace(re, (tag) => tag.replace(/\bsrc="[^"]*"/, `src="${esc(sl.src)}"`));
}

const changed = html !== original;
if (check) {
  console.log(changed || ovChanged || phChanged || stChanged || clChanged ? "CHANGED" : "UNCHANGED");
  process.exitCode = changed || ovChanged || phChanged || stChanged || clChanged ? 1 : 0; // לא process.exit: בחלונות זה מפיל את node כשחיבור fetch עוד פתוח
} else {
  for (const [rel, buf] of toWrite) {
    fs.mkdirSync(path.dirname(path.join(ROOT, rel)), { recursive: true });
    fs.writeFileSync(path.join(ROOT, rel), buf);
  }
  if (changed) fs.writeFileSync(FILE, html);
  if (ovChanged) fs.writeFileSync(OV_FILE, ovBody);
  if (phChanged) fs.writeFileSync(PH_FILE, phBody);
  if (stChanged) fs.writeFileSync(ST_FILE, stBody);
  if (clChanged) fs.writeFileSync(CL_FILE, clBody);
  console.log(JSON.stringify({ changed, pageTextsChanged: ovChanged, pageTexts: pageTexts.length, pagePhotosChanged: phChanged, pagePhotos: pagePhotos.length, storiesChanged: stChanged, stories: stories.length, openCalls: calls.length, texts: snap.texts.length, partners: snap.partners.length, slots: (snap.slots ?? []).length, publishId: snap.publishId ?? null }));
}
