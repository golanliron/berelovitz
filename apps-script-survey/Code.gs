/**
 * קרן משפחת ברלוביץ׳ — שאלון סיכום שנת 2026 לעמותות
 * פרויקט Apps Script נפרד מה-API של המאגר (apps-script/Code.gs), כדי לא לגעת בו.
 *
 * התשובות  ⟶ לשונית survey_2026 בגיליון הקרן (אותו גיליון של המאגר)
 * התמונות  ⟶ תיקייה פרטית בדרייב, תת־תיקייה לכל עמותה. הקישורים נשמרים בשורה.
 *
 * GET  ?action=ping            → {ok:true}
 * POST {action:'submit', ...}  → שמירת תשובה + תמונות
 */

var SHEET_ID   = '1kGjCardDU9b5vcJjCJ6s8mGkkniXM32-Xxk_UDFrrWE';
var TAB        = 'survey_2026';
var FOLDER_KEY = 'PHOTOS_FOLDER_ID';
var FOLDER_NAME = 'קרן ברלוביץ׳ — תמונות שאלון סיכום 2026';
var MAX_PHOTOS = 8;
var MAX_PHOTO_BYTES = 6 * 1024 * 1024;

var HEADERS = [
  'נשלח', 'שם העמותה', 'משפט על הארגון והשינוי', 'אזורי פעילות', 'יישובים',
  'מספר מוטבים', 'נושא', 'נושא אחר', 'המוטבים', 'מוטבים אחר',
  'משהו נוסף לספר', 'מספר תמונות', 'תיקיית התמונות', 'קישורי תמונות'
];

function _json(o){
  return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);
}

function _tab(){
  var ss = SpreadsheetApp.openById(SHEET_ID);
  var sh = ss.getSheetByName(TAB);
  if (!sh){
    sh = ss.insertSheet(TAB);
    sh.appendRow(HEADERS);
    sh.setFrozenRows(1);
    sh.getRange(1, 1, 1, HEADERS.length).setFontWeight('bold');
    sh.setRightToLeft(true);
  }
  return sh;
}

function _rootFolder(){
  var props = PropertiesService.getScriptProperties();
  var id = props.getProperty(FOLDER_KEY);
  if (id){ try { return DriveApp.getFolderById(id); } catch(e){} }
  var f = DriveApp.createFolder(FOLDER_NAME);
  props.setProperty(FOLDER_KEY, f.getId());
  return f;
}

function _clean(s, max){
  s = String(s == null ? '' : s).replace(/\u0000/g, '').trim();
  // הגנה מנוסחאות בגיליון
  if (/^[=+\-@]/.test(s)) s = "'" + s;
  return s.slice(0, max || 2000);
}
function _list(a, max){
  if (!Array.isArray(a)) return '';
  return a.map(function(x){ return _clean(x, 80); }).filter(String).slice(0, 20).join(', ').slice(0, max || 600);
}

function doGet(e){
  return _json({ ok: true, service: 'berelowitz-survey-2026' });
}

function doPost(e){
  var b;
  try { b = JSON.parse(e.postData.contents); } catch(err){ return _json({ ok:false, error:'bad_json' }); }
  if (!b || b.action !== 'submit') return _json({ ok:false, error:'bad_action' });
  if (b.website) return _json({ ok:true }); // honeypot

  var org = _clean(b.org, 200);
  var about = _clean(b.about, 1500);
  var benef = _clean(b.beneficiaries, 40);
  if (!org || !about || !benef) return _json({ ok:false, error:'missing_fields' });

  var lock = LockService.getScriptLock();
  try { lock.waitLock(25000); } catch(err){ return _json({ ok:false, error:'busy' }); }
  try {
    var photos = Array.isArray(b.photos) ? b.photos.slice(0, MAX_PHOTOS) : [];
    var folderUrl = '', links = [];
    if (photos.length){
      var stamp = Utilities.formatDate(new Date(), 'Asia/Jerusalem', 'yyyy-MM-dd HH:mm');
      var sub = _rootFolder().createFolder(org.replace(/^'/, '') + ' · ' + stamp);
      folderUrl = sub.getUrl();
      photos.forEach(function(p, i){
        if (!p || typeof p.data !== 'string') return;
        var mime = /^image\/(jpeg|png|webp)$/.test(p.type) ? p.type : 'image/jpeg';
        var bytes = Utilities.base64Decode(p.data);
        if (bytes.length > MAX_PHOTO_BYTES) return;
        var ext = mime === 'image/png' ? 'png' : (mime === 'image/webp' ? 'webp' : 'jpg');
        var name = (i + 1) + '.' + ext;
        var file = sub.createFile(Utilities.newBlob(bytes, mime, name));
        links.push(file.getUrl());
      });
    }

    _tab().appendRow([
      new Date(), org, about,
      _list(b.regions), _clean(b.places, 400),
      benef,
      _list(b.topics), _clean(b.topicOther, 300),
      _list(b.ages), _clean(b.agesOther, 300),
      _clean(b.extra, 3000),
      links.length, folderUrl, links.join('\n')
    ]);
    return _json({ ok:true, photos: links.length });
  } catch(err){
    return _json({ ok:false, error: String(err && err.message || err).slice(0, 200) });
  } finally {
    lock.releaseLock();
  }
}

/** להרצה ידנית פעם אחת מהעורך: מאשרת הרשאות ויוצרת את הלשונית והתיקייה */
function setup(){
  _tab();
  var f = _rootFolder();
  Logger.log('Tab ready. Photos folder: ' + f.getUrl());
}
