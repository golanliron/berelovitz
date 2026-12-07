/**
 * קרן ברלוביץ׳ — API לניהול מאגר העמותות ומדידת האימפקט
 * Google Apps Script Web App מחובר לגיליון:
 *   "קרן ברלוביץ׳ — מאגר עמותות ומדידת אימפקט"
 *   ID: 1kGjCardDU9b5vcJjCJ6s8mGkkniXM32-Xxk_UDFrrWE
 *
 * נותן API מלא (קריאה + כתיבה) לאתר app.html:
 *   GET  ?action=list           → כל העמותות (JSON)
 *   GET  ?action=meta           → סטטיסטיקות לדשבורד
 *   POST {action:'add', row}    → הוספת עמותה
 *   POST {action:'update', id, row} → עריכת עמותה
 *   POST {action:'delete', id}  → מחיקת עמותה
 *   POST {action:'log_read}     → (פנימי)
 *
 * פריסה: Extensions → Apps Script → Deploy → New deployment →
 *   Web app → Execute as: Me, Who has access: Anyone → Deploy.
 */

var SHEET_ID = '1kGjCardDU9b5vcJjCJ6s8mGkkniXM32-Xxk_UDFrrWE';
var DATA_TAB = 'Sheet1';   // שם לשונית הנתונים (ברירת מחדל של גיליון חדש)
var LOG_TAB  = 'activity_log';

// עמודות המאגר (חייב להתאים לשורת הכותרת בגיליון)
var HEADERS = [
  'id','track','org','project','contact','email','phone','amount',
  'beneficiaries','what_for','problem','results','measurement','budget_use','notes',
  'source_timestamp',
  'approval_status','donation_sent','donation_date','email_sent','email_date',
  'team_status','team_notes'
];

/* ---------- helpers ---------- */

function _ss()   { return SpreadsheetApp.openById(SHEET_ID); }
function _sheet(){
  var ss = _ss();
  var sh = ss.getSheetByName(DATA_TAB);
  if (!sh) sh = ss.getSheets()[0]; // fallback ללשונית הראשונה
  return sh;
}
function _json(obj){
  return ContentService
    .createTextOutput(JSON.stringify(obj))
    .setMimeType(ContentService.MimeType.JSON);
}

function _readAll(){
  var sh = _sheet();
  var values = sh.getDataRange().getValues();
  if (values.length < 2) return { headers: HEADERS, rows: [] };
  var head = values[0].map(function(h){ return String(h).trim(); });
  var rows = [];
  for (var i = 1; i < values.length; i++){
    var r = values[i];
    // דלג על שורות ריקות לגמרי
    if (r.join('').trim() === '') continue;
    var obj = {};
    for (var c = 0; c < head.length; c++){
      obj[head[c]] = r[c];
    }
    obj._rowIndex = i + 1; // מספר השורה בגיליון (1-based)
    rows.push(obj);
  }
  return { headers: head, rows: rows };
}

function _log(action, entity, detail){
  try {
    var ss = _ss();
    var lg = ss.getSheetByName(LOG_TAB);
    if (!lg){
      lg = ss.insertSheet(LOG_TAB);
      lg.appendRow(['timestamp','action','entity','detail']);
    }
    lg.appendRow([new Date(), action, entity || '', detail || '']);
  } catch(e) { /* לוג לא קריטי */ }
}

function _nextId(rows){
  var max = 0;
  rows.forEach(function(r){
    var n = parseInt(r.id, 10);
    if (!isNaN(n) && n > max) max = n;
  });
  return max + 1;
}

function _amountRange(a){
  if (a <= 0) return 'לא ידוע';
  if (a < 10000) return 'עד ₪10,000';
  if (a < 25000) return '₪10,000–25,000';
  if (a < 50000) return '₪25,000–50,000';
  return '₪50,000 ומעלה';
}
/* ---------- מוטבים: טבלה ידנית מאומתת ----------
   שדה beneficiaries הוא טקסט חופשי, וחילוץ אוטומטי טעה שיטתית
   (לקח גיל, שנה, או מספר מדריכים במקום מוטבים).
   כל ערך כאן נקרא ידנית מול הטקסט המקורי ב-1.9.2026.
   kind: people = בני אדם | events = אירועים/פניות | animals = בעלי חיים
   ערך null = אין מספר שמיש, לא נספר.
   כשעמותה תעדכן דרך הטופס, הערך החדש גובר על הטבלה.        */
var BENEF_MANUAL = [
  ['בייסקאמפ',                   300,   'people'],
  ['קיבוץ דפנה',                 111,   'people'],
  ['כפר הנוער הדסה נעורים',       20,    'people'],
  ['סה״ר',                     11700, 'events'],
  ['נירים',                      30,    'people'],
  ['אקדמיית מצמיחים',             280,   'people'],
  ['בית השם',                    78,    'people'],
  ['אור שמחה',                   30,    'people'],
  ['המדרשה למנהיגות',             120,   'people'],
  ['עמותת בית לצפון',             350,   'people'],
  ['פלא יועץ',                   100,   'people'],
  ['אלומה',                      500,   'people'],
  ['מגן המשפחה',                 20,    'people'],
  ['תשתית',                      200,   'people'],
  ['אגודת הידידים בני ציון',       20,    'people'],
  ['עמותת ורטיגו',               136,   'people'],
  ['שינוע חברתי',                15000, 'people'],
  ['ידידים',                     17000, 'events'],
  ['אגודת צער בעלי חיים',         80,    'animals'],
  ['האגודה הישראלית לכפרי ילדים',  150,   'people'],
  ['עמותת פטריציו פאולטי',        50,    'people'],
  ['planetherapy',               477,   'people'],
  ['יום אחד תיקון עולם',          2165,  'people'],
  ['ווסטה צגה',                  100,   'people'],
  ['בית לחם יהודה',              10,    'people'],
  ['פורום נראות',                1000,  'people'],
  ['קיבוץ ניר יצחק',             130,   'people'],
  ['בומרנג',                     null,  ''],
  ['קיבוץ מנרה',                 null,  ''],
  ['הקרן לפיתוח לוד',             null,  ''],
  ['עמותת קווים ומחשבות',         null,  ''],
  ['לשנות עולם',                 null,  ''],
  ['עמותת 121',                  null,  ''],
  ['תבונה',                      null,  '']
];

// מחזיר {n, kind} או null
function _benefRow(r){
  var org = String(r.org || '');
  // 1) אם העמותה עדכנה דרך הטופס — הפורמט אחיד ומנצח את הטבלה
  var raw = String(r.beneficiaries || '');
  var direct = raw.match(/^\s*([0-9][0-9,]*)\s*מוטבים ישירים/);
  if (direct) return { n: parseInt(direct[1].replace(/,/g,''),10), kind:'people' };
  // 2) אחרת — הטבלה הידנית. המפתח הארוך ביותר מנצח,
  //    כדי ש"אגודת הידידים בני ציון" לא ייתפס ע"י "ידידים".
  var best = -1, bestLen = 0;
  for (var i = 0; i < BENEF_MANUAL.length; i++){
    var key = BENEF_MANUAL[i][0];
    if (org.indexOf(key) >= 0 && key.length > bestLen){ best = i; bestLen = key.length; }
  }
  if (best < 0) return null;
  var n = BENEF_MANUAL[best][1];
  return n === null ? null : { n: n, kind: BENEF_MANUAL[best][2], key: BENEF_MANUAL[best][0] };
}

function _benefOf(r){
  var x = _benefRow(r);
  return x ? x.n : null;
}

function _stats(rows){
  var total = 0, benef = 0, benefCount = 0;
  var benefPeople = 0, benefEvents = 0, benefAnimals = 0;
  var benefSeen = {};
  var byTrack = {}, byApproval = {}, byAmount = {}, byTeam = {};
  var statusCounts = {approved:0, sent:0, pending:0};
  rows.forEach(function(r){
    var a = parseFloat(String(r.amount).replace(/[^\d.]/g,''));
    if (isNaN(a)) a = 0;
    total += a;
    // מוטבים: השדה טקסט חופשי, ולכן יש טבלה ידנית מאומתת (ראו BENEF_MANUAL).
    // כל ערך נקרא ואומת מול הטקסט; null = אין מספר שמיש.
    var bx = _benefRow(r);
    // עמותה שקיבלה כמה מענקים מופיעה בכמה שורות — נספרת פעם אחת בלבד
    var bkey = bx ? (bx.key || String(r.org||'')) : '';
    if (bx && !benefSeen[bkey]) {
      benefSeen[bkey] = 1;
      benef += bx.n; benefCount++;
      if (bx.kind === 'people')  benefPeople += bx.n;
      if (bx.kind === 'events')  benefEvents += bx.n;
      if (bx.kind === 'animals') benefAnimals += bx.n;
    }
    // breakdowns
    var t = r.track || 'ללא מסלול';
    byTrack[t] = (byTrack[t] || 0) + 1;
    var ap = String(r.approval_status || '').trim() || 'ממתין לאישור';
    byApproval[ap] = (byApproval[ap] || 0) + 1;
    var ar = _amountRange(a);
    byAmount[ar] = (byAmount[ar] || 0) + 1;
    var tm = String(r.team_status || '').trim() || 'ללא סטטוס';
    byTeam[tm] = (byTeam[tm] || 0) + 1;
    // status tiles
    var st = String(r.approval_status || '').trim();
    if (st === 'אושר') statusCounts.approved++;
    var ds = String(r.donation_sent || '').trim();
    if (ds === 'כן') statusCounts.sent++;
    if (!st || st === 'ממתין לאישור') statusCounts.pending++;
  });
  return {
    count: rows.length,
    totalAmount: total,
    totalBeneficiaries: benef,          // הכל יחד (אנשים + אירועים + בע"ח)
    beneficiariesPeople: benefPeople,   // בני אדם בלבד — המספר להצגה
    beneficiariesEvents: benefEvents,   // אירועים/פניות (סה"ר, ידידים)
    beneficiariesAnimals: benefAnimals,
    beneficiariesReported: benefCount,
    tracks: byTrack,
    trackCount: Object.keys(byTrack).length,
    byApproval: byApproval,
    byAmount: byAmount,
    byTeam: byTeam,
    status: statusCounts
  };
}

/* ---------- GET ---------- */

function doGet(e){
  var action = (e && e.parameter && e.parameter.action) || 'list';

  // ---- עדכון פרטים ע"י העמותות ----
  if (action === 'gaplookup'){ return _handleGapLookup(e); }
  if (action === 'survey_list'){ return _handleSurveyList(); }
  if (action === 'survey_photo'){ return _handleSurveyPhoto(e); }
  if (action === 'survey_backfill'){ return _handleSurveyBackfill(); }
  if (action === 'survey_setup'){ // יוצר את קובץ התשובות ומסתיר את לשוניות השאלון במאגר (בטוח להריץ שוב)
    var f = _answersTab().getParent(), m = _ss();
    [SURVEY_TAB, SURVEY_PHOTO_TAB].forEach(function(n){ var t = m.getSheetByName(n); if (t && !t.isSheetHidden()) t.hideSheet(); });
    return _json({ ok:true, url: f.getUrl(), id: f.getId() });
  }

  // ---- auth: בדיקה אם ת.ז מורשית להיכנס ----
  if (action === 'auth'){
    var id = String((e.parameter.id || '')).replace(/\D/g,'');
    var allowed = _isAuthorized(id);
    return _json({ ok:true, allowed: allowed });
  }
  // ---- authorized list (לניהול מהאדמין) ----
  if (action === 'authorized'){
    return _json({ ok:true, authorized: _readAuthorized() });
  }

  var data = _readAll();
  if (action === 'meta'){
    return _json({ ok:true, stats: _stats(data.rows) });
  }
  // ברירת מחדל: list — מחזיר גם את הנתונים, גם סטטיסטיקות, גם רשימת מסלולים
  return _json({
    ok: true,
    headers: data.headers,
    rows: data.rows,
    stats: _stats(data.rows),
    tracks: _readTracks(data.rows)
  });
}

/* ---------- authorized IDs (ת.ז מורשות) ---------- */
var AUTH_TAB = 'authorized';
// נרמול ת.ז להשוואה: ספרות בלבד, בלי אפסים מובילים.
// הגיליון שומר ת.ז כמספר ומוחק את האפס המוביל, אז השוואה טקסטואלית ישירה נכשלת
// (058868290 בקלט מול 58868290 בגיליון). הנרמול פותר גם הקלדה בלי האפס.
function _normId(s){ return String(s).replace(/\D/g,'').replace(/^0+/,''); }
function _authSheet(create){
  var ss = _ss();
  var a = ss.getSheetByName(AUTH_TAB);
  if (!a && create){
    a = ss.insertSheet(AUTH_TAB);
    a.appendRow(['id','name','role']);
  }
  return a;
}
function _readAuthorized(){
  var a = _authSheet(false);
  var out = [];
  if (a){
    var v = a.getDataRange().getValues();
    for (var i=1;i<v.length;i++){
      var id = String(v[i][0]).replace(/\D/g,'');
      if (!id) continue;
      out.push({ id:id, name:v[i][1]||'', role:v[i][2]||'', _rowIndex:i+1 });
    }
  }
  return out;
}
function _isAuthorized(id){
  id = _normId(id);
  if (!id) return false;
  var list = _readAuthorized();
  for (var i=0;i<list.length;i++){ if (_normId(list[i].id) === id) return true; }
  return false;
}

/* ---------- tracks (מסלולים) ---------- */
var TRACKS_TAB = 'tracks';
function _tracksSheet(create){
  var ss = _ss();
  var t = ss.getSheetByName(TRACKS_TAB);
  if (!t && create){
    t = ss.insertSheet(TRACKS_TAB);
    t.appendRow(['name','date','budget','description']);
    // seed with the 5 existing tracks so the list isn't empty
    ['עם כלביא','שאגת הארי','קול קורא 25','דוח מענק 25','השלמת פרטים'].forEach(function(n){
      t.appendRow([n,'','','']);
    });
  }
  return t;
}
// returns [{name,date,budget,description,orgCount}]
function _readTracks(orgRows){
  var counts = {};
  (orgRows||[]).forEach(function(r){ var t=r.track||''; if(t) counts[t]=(counts[t]||0)+1; });
  var t = _tracksSheet(false);
  var defined = [];
  if (t){
    var v = t.getDataRange().getValues();
    for (var i=1;i<v.length;i++){
      if (String(v[i][0]).trim()==='') continue;
      defined.push({ name:String(v[i][0]).trim(), date:v[i][1]||'', budget:v[i][2]||'', description:v[i][3]||'', _rowIndex:i+1 });
    }
  }
  var seen = {};
  var out = defined.map(function(d){ seen[d.name]=true; return {name:d.name,date:d.date,budget:d.budget,description:d.description,orgCount:counts[d.name]||0}; });
  // include any track that exists on orgs but isn't defined yet
  Object.keys(counts).forEach(function(n){ if(!seen[n]) out.push({name:n,date:'',budget:'',description:'',orgCount:counts[n]}); });
  return out;
}

/* ---------- POST ---------- */

function doPost(e){
  var body = {};
  try { body = JSON.parse(e.postData.contents); } catch(err){
    return _json({ ok:false, error:'bad json' });
  }
  var action = body.action;
  if (action === 'survey_submit'){ return _handleSurveySubmit(body); }
  var sh = _sheet();
  var data = _readAll();

  if (action === 'add'){
    var id = _nextId(data.rows);
    var row = HEADERS.map(function(h){
      if (h === 'id') return id;
      if (h === 'source_timestamp' && !body.row[h]) return new Date();
      return (body.row && body.row[h] != null) ? body.row[h] : '';
    });
    sh.appendRow(row);
    _log('add', 'org#' + id, (body.row && body.row.org) || '');
    return _json({ ok:true, id: id });
  }

  if (action === 'update'){
    var target = null;
    data.rows.forEach(function(r){ if (String(r.id) === String(body.id)) target = r; });
    if (!target) return _json({ ok:false, error:'not found' });
    var head = data.headers;
    for (var c = 0; c < head.length; c++){
      var key = head[c];
      if (key === 'id') continue;
      if (body.row && body.row.hasOwnProperty(key)){
        sh.getRange(target._rowIndex, c + 1).setValue(body.row[key]);
      }
    }
    _log('update', 'org#' + body.id, (body.row && body.row.org) || '');
    return _json({ ok:true });
  }

  if (action === 'delete'){
    var tgt = null;
    data.rows.forEach(function(r){ if (String(r.id) === String(body.id)) tgt = r; });
    if (!tgt) return _json({ ok:false, error:'not found' });
    sh.deleteRow(tgt._rowIndex);
    _log('delete', 'org#' + body.id, (tgt.org) || '');
    return _json({ ok:true });
  }

  // ---- bulk import: מוסיף מספר עמותות בבת אחת (מאקסל/CSV) ----
  if (action === 'import'){
    var items = body.rows || [];
    var nextId = _nextId(data.rows);
    var added = 0;
    items.forEach(function(item){
      if (!item || !String(item.org||'').trim()) return; // דלג על שורות בלי שם עמותה
      var rid = nextId++;
      var newRow = HEADERS.map(function(h){
        if (h === 'id') return rid;
        if (h === 'source_timestamp') return item[h] || new Date();
        return (item[h] != null) ? item[h] : '';
      });
      sh.appendRow(newRow);
      added++;
    });
    _log('import', 'orgs', added + ' עמותות');
    return _json({ ok:true, added: added });
  }

  // ---- tracks: הוספה/עריכה/מחיקה של מסלול ----
  if (action === 'track_add'){
    var t = _tracksSheet(true);
    t.appendRow([body.name||'', body.date||'', body.budget||'', body.description||'']);
    _log('track_add', body.name||'', '');
    return _json({ ok:true });
  }
  if (action === 'track_update'){
    var t2 = _tracksSheet(true);
    var vv = t2.getDataRange().getValues();
    for (var i=1;i<vv.length;i++){
      if (String(vv[i][0]).trim() === String(body.origName||body.name).trim()){
        t2.getRange(i+1,1,1,4).setValues([[body.name||'', body.date||'', body.budget||'', body.description||'']]);
        _log('track_update', body.name||'', '');
        return _json({ ok:true });
      }
    }
    // לא נמצא -> הוסף
    t2.appendRow([body.name||'', body.date||'', body.budget||'', body.description||'']);
    return _json({ ok:true });
  }
  if (action === 'track_delete'){
    var t3 = _tracksSheet(true);
    var v3 = t3.getDataRange().getValues();
    for (var j=v3.length-1;j>=1;j--){
      if (String(v3[j][0]).trim() === String(body.name).trim()){ t3.deleteRow(j+1); }
    }
    _log('track_delete', body.name||'', '');
    return _json({ ok:true });
  }

  // ---- authorized IDs: הוספה/מחיקה של ת.ז מורשית ----
  if (action === 'auth_add'){
    var aid = String(body.id||'').replace(/\D/g,'');
    if (!_normId(aid)) return _json({ ok:false, error:'no id' });
    var as = _authSheet(true);
    // מנע כפילות (בהשוואה מנורמלת)
    var existing = _readAuthorized();
    for (var k=0;k<existing.length;k++){ if (_normId(existing[k].id)===_normId(aid)) return _json({ ok:true, dup:true }); }
    as.appendRow([aid, body.name||'', body.role||'']);
    // שמירת הת.ז כטקסט כדי לא לאבד אפס מוביל בתצוגה
    var lastRow = as.getLastRow();
    as.getRange(lastRow,1).setNumberFormat('@').setValue(aid);
    _log('auth_add', aid, body.name||'');
    return _json({ ok:true });
  }
  if (action === 'auth_delete'){
    var did = _normId(body.id||'');
    var as2 = _authSheet(true);
    var v2 = as2.getDataRange().getValues();
    for (var m=v2.length-1;m>=1;m--){
      if (_normId(v2[m][0]) === did){ as2.deleteRow(m+1); }
    }
    _log('auth_delete', did, '');
    return _json({ ok:true });
  }

  if (action === 'gapsubmit'){ return _handleGapSubmit(body); }

  return _json({ ok:false, error:'unknown action' });
}


/* ============================================================
   עדכון פרטים על ידי העמותות — לינק אחיד + זיהוי
   נוסף 1.9.2026. לא משנה שום פונקציה קיימת.

   לינק אחד לכל העמותות. העמותה מזדהה בטלפון איש הקשר
   או במספר העמותה (ע"ר), לפי מה שנוח לה.

   GET  ?action=gaplookup&q=<טלפון או ע"ר>  → מציאת העמותה + מה חסר
   POST {action:'gapsubmit', token, fields:{...}}  → שמירה לגיליון

   הטוקן מונפק רק אחרי זיהוי מוצלח, ונגזר מ-id + סוד.
   ============================================================ */

var GAP_SECRET  = 'brlvz-2026-gap';
var GAP_LOG_TAB = 'gap_submissions';
var AMUTA_COL   = 'amuta_no';   // עמודת מספר עמותה — נוצרת אוטומטית אם חסרה

// מספרים שחולצו מגוף הדיווח (לא נמסרו בשדה הייעודי) — מוצגים לאישור העמותה
var GAP_RECOVERED = {
  'planetherapy': 477,
  'יום אחד תיקון עולם': 2165,
  'ווסטה צגה': 100,
  'אור שמחה': 30
};

function _gapRecovered(org){
  var name = String(org || ''), hit = '';
  Object.keys(GAP_RECOVERED).forEach(function(k){
    if (name.indexOf(k) >= 0) hit = GAP_RECOVERED[k];
  });
  return hit;
}

/* ---------- זיהוי ---------- */

// נרמול: ספרות בלבד, בלי אפס מוביל, בלי קידומת 972
function _gapNorm(s){
  var t = String(s || '').replace(/\D/g, '');
  t = t.replace(/^972/, '');
  t = t.replace(/^0+/, '');
  return t;
}

function _gapToken(id){
  var raw = Utilities.computeHmacSha256Signature(String(id), GAP_SECRET);
  return raw.map(function(b){
    var v = (b < 0 ? b + 256 : b).toString(16);
    return v.length === 1 ? '0' + v : v;
  }).join('').substring(0, 12);
}

// נרמול שם עמותה להשוואה: בלי ניקוד, גרשיים, ורווחים כפולים.
// נדרש כי אותה עמותה מופיעה לעיתים בשני כתיבים ("נראות" מול "נראוּת").
function _gapNormName(s){
  return String(s || '')
    .replace(/[֑-ׇ]/g, '')      // ניקוד וטעמים
    .replace(/["'׳״]/g, '')
    .replace(/\s+/g, ' ')
    .trim();
}

// מחפש עמותה לפי טלפון או ע"ר.
// מחזיר null אם לא נמצא, מערך אם לעמותה יותר ממענק אחד,
// או 'ambiguous' אם מדובר בשתי עמותות שונות באמת.
function _gapFind(q){
  var n = _gapNorm(q);
  if (n.length < 7) return null;          // קצר מדי מכדי לזהות
  var hits = [];
  _readAll().rows.forEach(function(r){
    if (!String(r.org || '').trim()) return;
    var phone = _gapNorm(r.phone);
    var amuta = _gapNorm(r[AMUTA_COL]);
    if ((phone && phone === n) || (amuta && amuta === n)) hits.push(r);
  });
  if (!hits.length) return null;

  // אותה עמותה (גם אם נכתבה מעט אחרת) — לא התנגשות
  var names = {};
  hits.forEach(function(h){ names[_gapNormName(h.org)] = 1; });
  if (Object.keys(names).length > 1) return 'ambiguous';

  return hits.length === 1 ? hits[0] : hits;   // מערך = כמה מענקים לאותה עמותה
}

function _gapFindByToken(token){
  var data = _readAll(), found = null;
  data.rows.forEach(function(r){
    if (_gapToken(r.id) === String(token)) found = r;
  });
  return found;
}

/* ---------- מה חסר ---------- */

function _gapsFor(r){
  var g = [];
  var ben = String(r.beneficiaries || '').trim();
  var nums = ben.match(/[0-9][0-9,]*/g);
  if (!nums || !nums.length) g.push('beneficiaries');
  else if (nums.length > 1 || /[-–]/.test(ben)) g.push('beneficiaries_confirm');

  var res = String(r.results || '').trim();
  if (!res) g.push('results');
  else if (/\d+(\.\d+)?%/.test(res)) g.push('baseline');

  if (!String(r.problem || '').trim())    g.push('problem');
  if (!String(r.budget_use || '').trim()) g.push('budget_use');
  return g;
}

function _gapLogSheet(){
  var ss = _ss();
  var sh = ss.getSheetByName(GAP_LOG_TAB);
  if (!sh){
    sh = ss.insertSheet(GAP_LOG_TAB);
    sh.appendRow(['timestamp','org_id','org','field','before','after']);
  }
  return sh;
}

/* ---------- doGet: זיהוי ---------- */

function _gapPayload(r){
  return {
    ok: true,
    token: _gapToken(r.id),
    org: r.org,
    track: r.track,
    amount: r.amount,
    what_for: r.what_for,
    current: {
      beneficiaries: r.beneficiaries || '',
      results:       r.results || '',
      problem:       r.problem || '',
      budget_use:    r.budget_use || ''
    },
    gaps: _gapsFor(r),
    recovered: _gapRecovered(r.org)
  };
}

function _handleGapLookup(e){
  var q = String((e.parameter.q || '')).trim();
  if (!q) return _json({ ok:false, error:'empty' });

  // אם נבחר מענק מסוים מתוך כמה — נכנסים ישירות אליו
  var pick = String((e.parameter.grant || '')).trim();
  if (pick){
    var byId = null;
    _readAll().rows.forEach(function(r){ if (String(r.id) === pick) byId = r; });
    if (byId) return _json(_gapPayload(byId));
  }

  var r = _gapFind(q);
  if (r === 'ambiguous') return _json({ ok:false, error:'ambiguous' });
  if (!r)                return _json({ ok:false, error:'notfound' });

  // לעמותה יש כמה מענקים — מחזירים רשימה לבחירה
  if (Array.isArray(r)){
    return _json({
      ok: true,
      multi: true,
      org: r[0].org,
      grants: r.map(function(x){
        return { id: x.id, track: x.track, amount: x.amount,
                 what_for: String(x.what_for || '').slice(0, 90) };
      })
    });
  }

  return _json(_gapPayload(r));
}

/* ---------- doPost: שמירה ---------- */

function _handleGapSubmit(body){
  var r = _gapFindByToken(body.token);
  if (!r) return _json({ ok:false, error:'bad token' });

  var sh   = _sheet();
  var head = _readAll().headers;
  var f    = body.fields || {};
  var log  = _gapLogSheet();
  var now  = new Date();
  var written = [];

  // מוטבים -> שדה אחיד
  var dir = String(f.beneficiaries_direct   || '').replace(/[^0-9]/g,'');
  var ind = String(f.beneficiaries_indirect || '').replace(/[^0-9]/g,'');
  if (dir){
    var txt = dir + ' מוטבים ישירים';
    if (ind) txt += '; ' + ind + ' מוטבים עקיפים';
    _gapWrite(sh, head, r, 'beneficiaries', txt, log, now, written);
  }

  // תוצאות + קו בסיס
  var res  = String(f.results  || '').trim();
  var base = String(f.baseline || '').trim();
  if (res || base){
    var merged = res || String(r.results || '').trim();
    if (base) merged += (merged ? ' ' : '') + '[נקודת מוצא: ' + base + ']';
    _gapWrite(sh, head, r, 'results', merged, log, now, written);
  }

  ['problem','budget_use'].forEach(function(k){
    var v = String(f[k] || '').trim();
    if (v) _gapWrite(sh, head, r, k, v, log, now, written);
  });

  // "מה לא עבד" -> נספח ל-notes
  if (String(f.not_worked || '').trim()){
    var notes = String(r.notes || '').trim();
    notes += (notes ? '\n' : '') + 'מה לא עבד: ' + f.not_worked;
    _gapWrite(sh, head, r, 'notes', notes, log, now, written);
  }

  _log('gap_submit', 'org#' + r.id, r.org + ' → ' + written.join(', '));
  return _json({ ok:true, updated: written });
}

// כותב לתא + מתעד את הערך הקודם, כדי שתמיד אפשר לשחזר
function _gapWrite(sh, head, r, key, value, log, now, written){
  if (['beneficiaries','results','problem','budget_use','notes'].indexOf(key) < 0) return;
  var col = head.indexOf(key);
  if (col < 0) return;
  var before = r[key] == null ? '' : String(r[key]);
  sh.getRange(r._rowIndex, col + 1).setValue(value);
  log.appendRow([now, r.id, r.org, key, before, value]);
  written.push(key);
}

/* ---------- כלי ניהול ---------- */

// מוסיף עמודת amuta_no לגיליון אם אינה קיימת. להריץ פעם אחת.
function addAmutaColumn(){
  var sh = _sheet();
  var head = sh.getRange(1, 1, 1, sh.getLastColumn()).getValues()[0]
               .map(function(h){ return String(h).trim(); });
  if (head.indexOf(AMUTA_COL) >= 0){
    Logger.log('העמודה כבר קיימת');
    return;
  }
  var col = sh.getLastColumn() + 1;
  sh.getRange(1, col).setValue(AMUTA_COL);
  sh.getRange(2, col, Math.max(sh.getLastRow() - 1, 1), 1).setNumberFormat('@');
  Logger.log('נוספה עמודת ' + AMUTA_COL + ' בעמודה ' + col);
}

// מדפיס מי יוכל להזדהות ומי לא. להריץ לפני השליחה.
function gapReadiness(){
  var data = _readAll();
  var ok = [], missing = [], phones = {};
  data.rows.forEach(function(r){
    if (!String(r.org || '').trim()) return;
    var p = _gapNorm(r.phone), a = _gapNorm(r[AMUTA_COL]);
    if (p) phones[p] = (phones[p] || 0) + 1;
    (p || a ? ok : missing).push(r.org);
  });
  var dup = Object.keys(phones).filter(function(k){ return phones[k] > 1; });
  Logger.log('יכולות להזדהות: ' + ok.length +
             '\nללא טלפון וללא ע"ר: ' + missing.length + '\n  ' + missing.join('\n  ') +
             '\nטלפונים שחוזרים ביותר מעמותה אחת: ' + (dup.length ? dup.join(', ') : 'אין'));
  return { ok: ok.length, missing: missing, duplicatePhones: dup };
}


/* =====================================================================
   שאלון סיכום שנת 2026 לעמותות (survey-2026.html) — נוסף 6.12.2026
   בלי הרשאות חדשות: התשובות בלשונית survey_2026, והתמונות נשמרות
   כטקסט base64 בלשונית survey_2026_photos (מחולקות לתאים של 45K תווים).
   עמוד הצפייה: survey-2026-results.html
   ===================================================================== */
var SURVEY_TAB = 'survey_2026';
var SURVEY_PHOTO_TAB = 'survey_2026_photos';
// התשובות נשמרות בקובץ גיליון נפרד (רק תשובות + תמונות), כדי שאפשר לשתף אותו בלי המאגר.
var SURVEY_FILE_NAME = 'קרן משפחת ברלוביץ׳ — תשובות שאלון סיכום 2026';
var SURVEY_FILE_KEY = 'SURVEY_ANSWERS_FILE_ID';
var SURVEY_ANSWERS_TAB = 'תשובות';
var SURVEY_HEADERS = ['מזהה','נשלח','שם הארגון','שם הפרויקט המשותף','מספר עמותה','איש קשר','טלפון','מייל',
  'משפט על הארגון והשינוי','איפה הפרויקט פעל','יישובים','מוטבים השנה בפרויקט',
  'נושא','נושא אחר','גיל המוטבים','אוכלוסייה מיוחדת','אוכלוסייה אחר','סיפור או ציטוט','משהו נוסף לספר',
  'מספר תמונות','אישור שימוש בתמונות','קרדיט צלם','צפייה עם התמונות',
  'תמונה 1','תמונה 2','תמונה 3','תמונה 4'];
var SURVEY_KEYS = ['id','sent','org','projectName','amutaNo','contactName','contactPhone','contactEmail',
  'about','regions','places','beneficiaries',
  'topics','topicOther','ages','pops','popsOther','story','extra',
  'photos','photoConsent','photoCredit'];
var SURVEY_RESULTS_URL = 'https://golanliron.github.io/berelovitz/survey-2026-results.html';
var SURVEY_CHUNK = 40000, SURVEY_MAX_PHOTOS = 4, SURVEY_MAX_B64 = 900000;

function _surveyFile(){
  var props = PropertiesService.getScriptProperties(), id = props.getProperty(SURVEY_FILE_KEY);
  if (id){ try { return SpreadsheetApp.openById(id); } catch(e){} }
  var ss = SpreadsheetApp.create(SURVEY_FILE_NAME);
  props.setProperty(SURVEY_FILE_KEY, ss.getId());
  return ss;
}
function _answersTab(){
  var ss = _surveyFile(), sh = ss.getSheetByName(SURVEY_ANSWERS_TAB);
  if (!sh){
    sh = ss.getSheets()[0];
    if (sh.getLastRow() > 0) sh = ss.insertSheet(SURVEY_ANSWERS_TAB); else sh.setName(SURVEY_ANSWERS_TAB);
    sh.getRange(1, 1, 1, SURVEY_HEADERS.length).setValues([SURVEY_HEADERS]).setFontWeight('bold')
      .setBackground('#352D4A').setFontColor('#F3F0E8');
    sh.setFrozenRows(1); sh.setFrozenColumns(3);
    sh.setRightToLeft(true);
    sh.hideColumns(1);                       // המזהה — טכני
    sh.setColumnWidth(3, 200); sh.setColumnWidth(9, 320);
  } else if (sh.getLastRow() <= 1){
    // אין עדיין תשובות: מיישרים את שורת הכותרת לשאלון הנוכחי (שינוי 7.12: שם פרויקט, 4 תמונות)
    var cur = sh.getLastColumn() ? sh.getRange(1, 1, 1, sh.getLastColumn()).getValues()[0].join('|') : '';
    if (cur !== SURVEY_HEADERS.join('|')){
      if (sh.getLastColumn() > SURVEY_HEADERS.length) sh.getRange(1, SURVEY_HEADERS.length + 1, 1, sh.getLastColumn() - SURVEY_HEADERS.length).clearContent().setBackground(null);
      sh.getRange(1, 1, 1, SURVEY_HEADERS.length).setValues([SURVEY_HEADERS]).setFontWeight('bold')
        .setBackground('#352D4A').setFontColor('#F3F0E8');
      sh.setColumnWidth(3, 200); sh.setColumnWidth(4, 200); sh.setColumnWidth(9, 320);
    }
  }
  return sh;
}
function _surveyTab(name, headers){
  var ss = _ss(), sh = ss.getSheetByName(name);
  if (!sh){
    sh = ss.insertSheet(name);
    sh.appendRow(headers);
    sh.setFrozenRows(1);
    sh.getRange(1, 1, 1, headers.length).setFontWeight('bold');
    sh.setRightToLeft(true);
    if (name === SURVEY_PHOTO_TAB) sh.hideSheet();
  } else if (sh.getLastColumn() < headers.length){
    // הלשונית קיימת עם פחות עמודות: מעדכנים רק את שורת הכותרת
    sh.getRange(1, 1, 1, headers.length).setValues([headers]).setFontWeight('bold');
  }
  return sh;
}
function _sClean(s, max){
  s = String(s == null ? '' : s).replace(/\u0000/g, '').trim();
  if (/^[=+\-@]/.test(s)) s = "'" + s;
  return s.slice(0, max || 2000);
}
function _sList(a){
  if (!Array.isArray(a)) return '';
  return a.map(function(x){ return _sClean(x, 80); }).filter(String).slice(0, 20).join(', ');
}

function _handleSurveySubmit(b){
  if (b.website) return _json({ ok:true });               // honeypot
  var org = _sClean(b.org, 200), project = _sClean(b.projectName, 200), about = _sClean(b.about, 1500), benef = _sClean(b.beneficiaries, 40);
  var photosIn = Array.isArray(b.photos) ? b.photos.length : 0;
  if (photosIn && b.photoConsent !== true) return _json({ ok:false, error:'photo_consent' });
  if (!org || !project || !about || !benef) return _json({ ok:false, error:'missing_fields' });

  var lock = LockService.getScriptLock();
  try { lock.waitLock(150000); } catch(e){ return _json({ ok:false, error:'busy' }); } // עד 2.5 דק' אם עמותה אחרת שולחת באותו רגע
  try {
    var sid = 'S' + Utilities.formatDate(new Date(), 'Asia/Jerusalem', 'yyMMddHHmmss') + Math.floor(Math.random()*90+10);
    var photos = Array.isArray(b.photos) ? b.photos.slice(0, SURVEY_MAX_PHOTOS) : [];
    var saved = 0, keep = [];
    if (photos.length){
      var ps = _surveyTab(SURVEY_PHOTO_TAB, ['מזהה','מספר','סוג','חלקים','נתונים']);
      photos.forEach(function(p, i){
        if (!p || typeof p.data !== 'string' || !/^[A-Za-z0-9+\/=]+$/.test(p.data)) return;
        if (p.data.length > SURVEY_MAX_B64) return;
        var type = /^image\/(jpeg|png|webp)$/.test(p.type) ? p.type : 'image/jpeg';
        var parts = [];
        // קידומת b: כדי שהגיליון לא יפרש חלק שמתחיל ב-+ או = כנוסחה
        for (var k = 0; k < p.data.length; k += SURVEY_CHUNK) parts.push('b:' + p.data.slice(k, k + SURVEY_CHUNK));
        ps.appendRow([sid, i + 1, type, parts.length].concat(parts));
        saved++;
        keep.push({ type: type, data: p.data });
      });
    }
    var st = _answersTab();
    st.appendRow([
      sid, Utilities.formatDate(new Date(), 'Asia/Jerusalem', 'dd/MM/yyyy HH:mm'), org, project,
      _sClean(b.amutaNo, 20), _sClean(b.contactName, 120), _sClean(b.contactPhone, 30), _sClean(b.contactEmail, 160),
      about, _sList(b.regions), _sClean(b.places, 400), benef,
      _sList(b.topics), _sClean(b.topicOther, 300), _sList(b.ages), _sList(b.pops), _sClean(b.popsOther, 300),
      _sClean(b.story, 1500), _sClean(b.extra, 3000),
      saved, saved ? (b.photoConsent === true ? 'כן' : 'לא') : '', _sClean(b.photoCredit, 120),
      '=HYPERLINK("' + SURVEY_RESULTS_URL + '#' + sid + '","פתיחה")'
    ]);
    if (keep.length) _surveyPutImages(st, st.getLastRow(), keep);
    _log('survey_submit', sid, org + ' · ' + saved + ' photos');
    return _json({ ok:true, id: sid, photos: saved });
  } catch(err){
    return _json({ ok:false, error: String(err && err.message || err).slice(0, 200) });
  } finally {
    lock.releaseLock();
  }
}

// התמונות עצמן בתוך תאים בגיליון (עמודות "תמונה 1".."תמונה 4")
function _surveyPutImages(sh, row, list){
  var col0 = SURVEY_HEADERS.indexOf('תמונה 1') + 1;
  list.slice(0, SURVEY_MAX_PHOTOS).forEach(function(p, i){
    var col = col0 + i;
    try {
      var img = SpreadsheetApp.newCellImage().setSourceUrl('data:' + p.type + ';base64,' + p.data)
        .setAltTextTitle('תמונה ' + (i + 1)).build();
      sh.getRange(row, col).setValue(img);
    } catch(e){
      try { // גיבוי: תמונה צפה מעל התא
        var im = sh.insertImage(Utilities.newBlob(Utilities.base64Decode(p.data), p.type, 'p.jpg'), col, row);
        var w = im.getWidth(), h = im.getHeight(), k = Math.min(150 / w, 110 / h, 1);
        im.setWidth(Math.round(w * k)).setHeight(Math.round(h * k));
      } catch(e2){ sh.getRange(row, col).setValue('שגיאה: ' + String(e2).slice(0, 80)); }
    }
    sh.setColumnWidth(col, 160);
  });
  sh.setRowHeight(row, 120);
}

// ממלא תמונות בשורות שעוד אין להן (בטוח להריץ שוב). ?action=survey_backfill
function _handleSurveyBackfill(){
  var sh = _answersTab(), ps = _ss().getSheetByName(SURVEY_PHOTO_TAB);
  if (!ps) return _json({ ok:true, filled: 0 });
  var col0 = SURVEY_HEADERS.indexOf('תמונה 1') + 1;
  var v = sh.getDataRange().getValues(), pv = ps.getDataRange().getValues(), filled = 0;
  for (var i = 1; i < v.length; i++){
    var sid = String(v[i][0]).trim(); if (!sid) continue;
    if (sh.getRange(i + 1, col0).getValue() !== '' ) continue;
    var list = [];
    for (var j = 1; j < pv.length; j++){
      if (String(pv[j][0]).trim() !== sid) continue;
      var cnt = Number(pv[j][3]) || 0, data = '';
      for (var c = 0; c < cnt; c++) data += String(pv[j][4 + c]).replace(/^b:/, '');
      list[Number(pv[j][1]) - 1] = { type: pv[j][2], data: data };
    }
    list = list.filter(Boolean);
    if (list.length){ _surveyPutImages(sh, i + 1, list); filled++; }
  }
  return _json({ ok:true, filled: filled });
}

// כל התשובות, בלי התמונות עצמן
function _handleSurveyList(){
  var sh = _answersTab();
  var sheetUrl = sh.getParent().getUrl();
  var v = sh.getDataRange().getDisplayValues(), keys = SURVEY_KEYS;
  var rows = [];
  for (var i = 1; i < v.length; i++){
    if (!String(v[i][0]).trim()) continue;
    var o = {}; keys.forEach(function(k, c){ o[k] = String(v[i][c]).replace(/^'/, ''); });
    rows.push(o);
  }
  return _json({ ok:true, rows: rows, sheetUrl: sheetUrl });
}

// תמונה אחת: ?action=survey_photo&ref=..&n=..&k=..
function _handleSurveyPhoto(e){
  var sid = String(e.parameter.ref || ''), n = String(e.parameter.n || '');
  var sh = _ss().getSheetByName(SURVEY_PHOTO_TAB);
  if (!sh || !sid) return _json({ ok:false, error:'notfound' });
  var v = sh.getDataRange().getValues();
  for (var i = 1; i < v.length; i++){
    if (String(v[i][0]).trim() === sid && String(v[i][1]).trim() === n){
      // חלק אחד בכל בקשה (&k=0,1,...) — תשובה גדולה מדי לא עוברת דרך גוגל
      var cnt = Number(v[i][3]) || 0, k = Math.max(0, Number(e.parameter.k) || 0);
      if (k >= cnt) return _json({ ok:false, error:'bad_part' });
      return _json({ ok:true, type: v[i][2], parts: cnt, k: k, data: String(v[i][4 + k]).replace(/^b:/, '') });
    }
  }
  return _json({ ok:false, error:'notfound', rows: v.length - 1 });
}
