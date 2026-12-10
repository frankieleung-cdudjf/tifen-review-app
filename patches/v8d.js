/* ===== PATCH-V8D-v1: 真题演练模式 + 考点匹配出题 + 真题结构化（组 D） =====
 * 结构化试点 4 套：2025/2026 新高考II卷数学、2025/2026 北京卷物理。
 * 事实：2022-2026 年新高考 I/II 卷全国统一命题只有语数英，没有物化生地单科卷；
 * 北京卷是北京卷，不是 II 卷；2026 年 II 卷数学无官方答案解析文件，本组答案为据题重算。
 * 演练倒计时取结构化试卷 duration（数学 120、北京卷物理 90）；英语含听力 30 分钟但无音频（试点无英语卷，逻辑已留）。
 * 主观题无自建云端批改服务器：有 DeepSeek/豆包 Key 时调 AI 批改（复用 tifen-ai-key-v1，界面明示按量计费、仅供参考），无 Key 时判“待自评”。
 * 合成 PDF：本地 html2canvas + jsPDF（vendor/ 内，不引 CDN），中文以图片形式入 PDF；失败时走本地 HTML 导出 + 系统打印转 PDF 兜底。
 * 匹配池 = 本地 9115 道题库 + 已结构化真题；未下载的结构化真题只走 GitHub raw 拉取。
 */
var STRUCT_RAW_BASE = "https://raw.githubusercontent.com/frankieleung-cdudjf/tifen-review-app/main/www/data/papers-structured/";
var STRUCT = { index: null, loading: false, loaded: {}, byId: {} };
var EXAM = { paper: null, qs: [], answers: {}, photos: {}, aiGrades: {}, results: null, left: 0, timer: 0, auto: false };
var MATCH = { query: "", results: [], selected: {}, selectMode: false, current: null, currentSel: [], currentFill: "", ansOpen: false };
var SYNTH_KEY = "tifen-synth-v1";
var EXAM_REC_KEY = "tifen-exam-records-v1";
function structLoadIndex(){
  if (STRUCT.index) return Promise.resolve(STRUCT.index);
  if (STRUCT.loading) return Promise.resolve(null);
  STRUCT.loading = true;
  return fetch("./data/papers-structured/index.json").then(function(r){ if (!r.ok) throw new Error("HTTP " + r.status); return r.json(); })
    .catch(function(){ return fetch(STRUCT_RAW_BASE + "index.json").then(function(r){ if (!r.ok) throw new Error("HTTP " + r.status); return r.json(); }); })
    .then(function(d){
      STRUCT.index = d; STRUCT.loading = false;
      (d.papers || []).forEach(function(p){ if (p && p.id) STRUCT.byId[p.id] = p; });
      return d;
    }).catch(function(){ STRUCT.loading = false; return null; });
}
function structLoadPaper(paperId){
  if (STRUCT.loaded[paperId]) return Promise.resolve(STRUCT.loaded[paperId]);
  var meta = STRUCT.byId[paperId];
  if (!meta || !meta.file) return Promise.resolve(null);
  var online = false;
  return fetch("./data/papers-structured/" + meta.file).then(function(r){ if (!r.ok) throw new Error("HTTP " + r.status); return r.json(); })
    .catch(function(){ online = true; return fetch(STRUCT_RAW_BASE + meta.file).then(function(r){ if (!r.ok) throw new Error("HTTP " + r.status); return r.json(); }); })
    .then(function(d){
      var list = (d && d.questions) || [];
      list.forEach(function(q){ q.chapter = "真题·" + (d.paper.province || "") + d.paper.year + "·" + (q.tags && q.tags[0] ? q.tags[0] : q.type); });
      if (typeof exAddPackQuestions === "function") exAddPackQuestions("papers-structured", "真题结构化", list);
      list.forEach(function(q){
        var eq = (typeof exFind === "function") ? exFind(q.id) : null;
        if (eq){ eq.tags = q.tags || []; eq.paperId = paperId; eq.no = q.no; eq.score = q.score; eq.local = !online; eq.online = online; eq.year = q.year; eq.province = q.province; }
      });
      STRUCT.loaded[paperId] = d;
      return d;
    }).catch(function(){ return null; });
}
function structLoadAll(){
  return structLoadIndex().then(function(d){
    if (!d || !d.papers) return [];
    var jobs = d.papers.filter(function(p){ return p.bundled; }).map(function(p){ return structLoadPaper(p.id); });
    return Promise.all(jobs);
  });
}
function structPaperIndexIds(paperId){
  var meta = STRUCT.byId[paperId];
  return (meta && meta.paperIndexIds) || [];
}
/* 试卷索引 id -> 结构化试卷 id（北京卷索引 id 与结构化 id 不同，需显式映射，见 index.json 的 paperIndexIds） */
function examStructIdForIndexId(indexId){
  var out = null;
  Object.keys(STRUCT.byId).forEach(function(pid){
    if ((STRUCT.byId[pid].paperIndexIds || []).indexOf(indexId) >= 0) out = pid;
  });
  return out;
}
function examPaperMeta(paperId){ return STRUCT.byId[paperId] || null; }
function examOpen(){
  var v = $("g-exam-view"); if (!v) return;
  v.style.display = "flex";
  examRenderPicker();
  window.scrollTo(0, 0);
}
function examClose(){
  var v = $("g-exam-view"); if (!v) return;
  if (EXAM.timer){ try { clearInterval(EXAM.timer); } catch (e) {} EXAM.timer = 0; }
  v.style.display = "none";
  EXAM.paper = null; EXAM.results = null;
}
function examRenderPicker(){
  var body = $("g-exam-body"); if (!body) return;
  var t = $("g-exam-title"); if (t) t.textContent = "真题演练";
  var tm = $("g-exam-timer"); if (tm) tm.textContent = "";
  var sb = $("g-exam-submit"); if (sb) sb.style.display = "none";
  var list = (STRUCT.index && STRUCT.index.papers) || [];
  var h = '<p class="g-note" style="margin:0 0 12px">已结构化、可离线演练的真题（试点 4 套）。倒计时按试卷时长：数学 120 分钟，北京卷物理 90 分钟；英语含听力 30 分钟但本演练无听力音频。未结构化的试卷只有 PDF，暂不能演练。</p>';
  if (!list.length){
    h += '<div class="g-card g-empty"><div style="font-size:15px">结构化索引加载中…</div><p class="g-note">若一直加载不出，请确认已更新到最新版。</p></div>';
    body.innerHTML = h;
    structLoadIndex().then(function(){ if ($("g-exam-view") && $("g-exam-view").style.display !== "none" && !EXAM.paper) examRenderPicker(); });
    return;
  }
  list.forEach(function(p){
    h += '<div class="g-card glass-card" style="margin-bottom:10px;padding:14px 16px"><div style="display:flex;justify-content:space-between;gap:10px;align-items:flex-start"><div style="flex:1;min-width:0"><b>' + esc(p.year) + "年" + esc(p.province) + esc(p.subject) + '</b>'
      + '<div class="g-note" style="margin:4px 0 0">' + esc(p.count) + ' 道题 · ' + esc(p.duration) + ' 分钟 · 满分 ' + esc(p.totalScore) + ' 分'
      + (p.subject === "英语" ? ' · 含听力 30 分钟（无音频）' : '')
      + (p.answerNote ? ' · ' + esc(p.answerNote) : '') + '</div></div>'
      + '<button class="g-btn small" type="button" data-exam-start="' + esc(p.id) + '">开始演练</button></div></div>';
  });
  h += '<p class="g-note" style="text-align:center">仅 PDF 未结构化的试卷见搜索页下方清单，暂不可演练、暂不可匹配。</p>';
  body.innerHTML = h;
}
function examStartFromPaper(indexId){
  var pid = examStructIdForIndexId(indexId);
  if (!pid){ toast("这份试卷尚未结构化，暂不能演练（只有 PDF）"); return; }
  examOpen();
  examStart(pid);
}
function examStart(paperId){
  structLoadPaper(paperId).then(function(d){
    if (!d){ toast("结构化试卷加载失败"); return; }
    EXAM.paper = d.paper; EXAM.qs = (d.questions || []).slice().sort(function(a, b){ return a.no - b.no; });
    EXAM.answers = {}; EXAM.photos = {}; EXAM.aiGrades = {}; EXAM.results = null; EXAM.auto = false;
    EXAM.left = (d.paper.duration || 75) * 60;
    var t = $("g-exam-title"); if (t) t.textContent = d.paper.year + "年" + d.paper.province + d.paper.subject + " · 真题演练";
    var sb = $("g-exam-submit"); if (sb) sb.style.display = "";
    examRender();
    if (EXAM.timer){ try { clearInterval(EXAM.timer); } catch (e) {} }
    EXAM.timer = setInterval(examTick, 1000);
    examTick();
    window.scrollTo(0, 0);
  });
}
function examFmtTime(s){
  s = Math.max(0, s);
  var m = Math.floor(s / 60), ss = s % 60;
  return (m < 10 ? "0" + m : "" + m) + ":" + (ss < 10 ? "0" + ss : "" + ss);
}
function examTick(){
  if (!EXAM.paper) return;
  EXAM.left--;
  var tm = $("g-exam-timer");
  if (tm){ tm.textContent = "剩余 " + examFmtTime(EXAM.left); tm.style.color = EXAM.left < 300 ? "#FF3B30" : ""; }
  if (EXAM.left <= 0){ EXAM.auto = true; examSubmit(true); }
}
function examIsObjective(q){ return q.type === "单选" || q.type === "多选" || q.type === "填空"; }
function examNormalizeFill(s){
  var t = String(s == null ? "" : s).replace(/　/g, " ").replace(/\s+/g, "").replace(/，/g, ",").replace(/；/g, ";").toLowerCase();
  t = t.replace(/[０-９]/g, function(ch){ return String.fromCharCode(ch.charCodeAt(0) - 0xFEE0); });
  return t;
}
function examFillEqual(given, answer){
  var g = examNormalizeFill(given), a = examNormalizeFill(answer);
  if (!g) return false;
  if (g === a) return true;
  var num = function(x){
    if (/^-?\d+(\.\d+)?$/.test(x)) return parseFloat(x);
    var m = /^(-?\d+)\/(\d+)$/.exec(x);
    if (m) return parseFloat(m[1]) / parseFloat(m[2]);
    return null;
  };
  var gn = num(g), an = num(a);
  if (gn !== null && an !== null) return Math.abs(gn - an) < 1e-9;
  return false;
}
function examGradeQuestion(q){
  var a = EXAM.answers[q.id];
  if (q.type === "单选"){
    return { ok: (a || "") === (q.answer || ""), given: a || "" };
  }
  if (q.type === "多选"){
    var ga = (a || []).slice().sort().join(""), aa = String(q.answer || "").split("").sort().join("");
    return { ok: ga === aa && ga.length > 0, given: (a || []).join("") };
  }
  if (q.type === "填空"){
    return { ok: examFillEqual(a || "", q.answer || ""), given: a || "" };
  }
  return { ok: null, given: a || "" };
}
function examRender(){
  var body = $("g-exam-body"); if (!body || !EXAM.paper) return;
  var h = "";
  if (EXAM.paper.subject === "英语") h += '<p class="g-note" style="margin:0 0 12px">英语含听力 30 分钟，但本演练无听力音频，听力题请按题干作答。</p>';
  h += '<p class="g-note" style="margin:0 0 12px">粉笔式作答：选择题点选项，填空题键盘输入，大题键盘输入或拍照导入（照片作为该题作答附件）。到时自动交卷，也可提前交卷。</p>';
  EXAM.qs.forEach(function(q, i){
    h += '<div class="g-card" style="margin-bottom:12px;padding:14px 16px;background:#fff;color:#111"><div style="display:flex;justify-content:space-between;gap:8px"><b style="font-size:15px">第 ' + q.no + ' 题 · ' + esc(q.type) + ' · ' + esc(q.score) + ' 分</b><span style="font-size:13px;color:#666">' + esc((q.tags || []).join(" / ")) + '</span></div>'
      + '<div style="font-size:15.5px;line-height:1.75;margin-top:6px">' + exTex(q.stem) + '</div>';
    if (q.options && q.options.length){
      var sel = EXAM.answers[q.id] || [];
      q.options.forEach(function(opt, oi){
        var letter = String(opt).charAt(0);
        var on = sel.indexOf(letter) >= 0;
        h += '<button type="button" class="g-ex-opt' + (on ? " sel-correct" : "") + '" data-exam-opt="' + esc(q.id) + '" data-exam-letter="' + esc(letter) + '" data-exam-multi="' + (q.type === "多选" ? "1" : "0") + '" style="background:' + (on ? "#e8f1ff" : "#f5f5f7") + ';color:#111">' + exTex(opt) + '</button>';
      });
      if (q.type === "多选") h += '<p class="g-note" style="margin:6px 0 0;color:#666">多选题：点选多个选项，全部选对得分。</p>';
    } else if (q.type === "填空"){
      h += '<div style="display:flex;gap:8px;margin-top:10px"><input class="g-input ex-fill-input" data-exam-fill="' + esc(q.id) + '" type="text" placeholder="在此输入答案" autocomplete="off" value="' + esc(EXAM.answers[q.id] || "") + '" style="background:#f5f5f7;color:#111"></div>';
    } else {
      h += '<div style="margin-top:10px"><textarea class="g-input" data-exam-text="' + esc(q.id) + '" rows="4" placeholder="在此输入作答过程（键盘输入）" style="width:100%;background:#f5f5f7;color:#111">' + esc(EXAM.answers[q.id] || "") + '</textarea></div>';
      h += '<div style="display:flex;gap:8px;margin-top:8px;flex-wrap:wrap"><button class="g-btn ghost small" type="button" data-exam-photo="' + esc(q.id) + '">📷 拍照导入作答</button><span class="g-note" style="align-self:center;color:#666">照片作为该题作答附件保存</span></div>';
      if (EXAM.photos[q.id]) h += '<div style="margin-top:8px"><img src="' + EXAM.photos[q.id] + '" style="max-width:100%;border-radius:8px" alt="作答照片"></div>';
    }
    h += '</div>';
  });
  body.innerHTML = h;
  /* 填空/大题输入框：输入即记答案（不重渲染，避免丢焦点） */
  body.querySelectorAll("[data-exam-fill]").forEach(function(inp){
    inp.addEventListener("input", function(){ EXAM.answers[inp.getAttribute("data-exam-fill")] = inp.value; });
  });
  body.querySelectorAll("[data-exam-text]").forEach(function(ta){
    ta.addEventListener("input", function(){ EXAM.answers[ta.getAttribute("data-exam-text")] = ta.value; });
  });
}
function examPickOpt(qid, letter, multi){
  var cur = EXAM.answers[qid];
  if (multi){
    cur = Array.isArray(cur) ? cur.slice() : [];
    var i = cur.indexOf(letter);
    if (i >= 0) cur.splice(i, 1); else cur.push(letter);
    EXAM.answers[qid] = cur;
  } else {
    EXAM.answers[qid] = letter;
  }
  examRender();
}
function examPhoto(qid){
  var cam = (typeof capPlugin === "function") ? capPlugin("Camera") : null;
  var done = function(dataUrl){
    EXAM.photos[qid] = dataUrl;
    examRender();
    toast("照片已作为该题作答附件");
  };
  if (cam && cam.getPhoto){
    cam.getPhoto({ quality: 85, allowEditing: false, resultType: "dataUrl", source: "CAMERA" }).then(function(photo){
      var u = (photo && (photo.dataUrl || photo.webPath)) || "";
      if (!u && photo && photo.base64String) u = "data:image/jpeg;base64," + photo.base64String;
      if (u) done(u); else toast("未取到图片");
    }).catch(function(){
      examPhotoViaPicker(qid, done);
    });
    return;
  }
  examPhotoViaPicker(qid, done);
}
function examPhotoViaPicker(qid, done){
  var input = document.createElement("input");
  input.type = "file"; input.accept = "image/*";
  input.onchange = function(){
    var file = input.files && input.files[0];
    if (!file) return;
    var reader = new FileReader();
    reader.onload = function(){ done(String(reader.result || "")); };
    reader.readAsDataURL(file);
  };
  input.click();
}
function examSubmit(auto){
  if (!EXAM.paper) return;
  if (EXAM.timer){ try { clearInterval(EXAM.timer); } catch (e) {} EXAM.timer = 0; }
  var tm = $("g-exam-timer"); if (tm) tm.textContent = auto ? "时间到，已自动交卷" : "已交卷";
  var sb = $("g-exam-submit"); if (sb) sb.style.display = "none";
  var total = 0, got = 0, res = [];
  EXAM.qs.forEach(function(q){
    var g = examGradeQuestion(q);
    var r = { id: q.id, no: q.no, type: q.type, score: q.score, ok: g.ok, given: g.given, q: q };
    total += q.score;
    if (g.ok === true) got += q.score;
    if (g.ok === false && typeof exMarkRecord === "function") exMarkRecord(q.id, false);
    if (g.ok === true && typeof exMarkRecord === "function") exMarkRecord(q.id, true);
    res.push(r);
  });
  EXAM.results = { total: total, got: got, auto: !!auto, list: res, at: Date.now(), paperId: EXAM.paper.id };
  var recs = loadJSON(EXAM_REC_KEY, []);
  if (!Array.isArray(recs)) recs = [];
  recs.unshift({ paperId: EXAM.paper.id, year: EXAM.paper.year, province: EXAM.paper.province, subject: EXAM.paper.subject, got: got, total: total, at: Date.now(), auto: !!auto });
  if (recs.length > 50) recs.length = 50;
  saveJSON(EXAM_REC_KEY, recs);
  examRenderScore();
}
function examRenderScore(){
  var body = $("g-exam-body"); if (!body || !EXAM.results) return;
  var r = EXAM.results;
  var nObj = 0, nObjOk = 0, nSubj = 0;
  r.list.forEach(function(x){ if (examIsObjective(x.q)) { nObj++; if (x.ok) nObjOk++; } else nSubj++; });
  var h = '<div class="g-card glass-card" style="margin-bottom:12px;padding:16px"><div style="font-size:20px;font-weight:700">成绩单 · ' + esc(r.got) + ' / ' + esc(r.total) + ' 分</div>'
    + '<div class="g-note" style="margin-top:6px">客观题答对 ' + nObjOk + ' / ' + nObj + ' 道；主观题 ' + nSubj + ' 道不计入自动分（有 Key 可 AI 批改，无 Key 为待自评，对照答案自评）。' + (r.auto ? '（时间到自动交卷）' : '') + '答错的客观题已进错题本。</div></div>';
  r.list.forEach(function(x, i){
    var q = x.q;
    var mark = x.ok === true ? '<span style="color:#34C759;font-weight:700">✓ 答对</span>' : (x.ok === false ? '<span style="color:#FF3B30;font-weight:700">✗ 答错 · 已进错题本</span>' : '<span style="color:#FF9500;font-weight:700">待自评 / 待批改</span>');
    h += '<div class="g-card" style="margin-bottom:12px;padding:14px 16px;background:#fff;color:#111"><div style="display:flex;justify-content:space-between;gap:8px"><b>第 ' + q.no + ' 题 · ' + esc(q.type) + ' · ' + esc(q.score) + ' 分</b><span>' + mark + '</span></div>'
      + '<div style="font-size:15px;line-height:1.7;margin-top:6px">' + exTex(q.stem) + '</div>';
    if (q.options && q.options.length) h += '<div style="margin-top:6px;font-size:14px;color:#333">你的答案：<b>' + esc(x.given || "（未作答）") + '</b>　正确答案：<b>' + esc(q.answer) + '</b></div>';
    else if (q.type === "填空") h += '<div style="margin-top:6px;font-size:14px;color:#333">你的答案：<b>' + esc(x.given || "（未作答）") + '</b>　正确答案：<b>' + esc(q.answer) + '</b></div>';
    else {
      h += '<div style="margin-top:6px;font-size:14px;color:#333">你的作答：' + esc(x.given ? String(x.given).slice(0, 200) : "（未作答）") + (EXAM.photos[q.id] ? '（附照片 1 张）' : '') + '</div>';
      if (EXAM.aiGrades[q.id]) h += '<div style="margin-top:8px;font-size:14px;background:#f5f5f7;border-radius:8px;padding:10px">AI 批改（仅供参考）：' + esc(EXAM.aiGrades[q.id]) + '</div>';
      else if (aiKey && aiKey()) h += '<div style="margin-top:8px"><button class="g-btn ghost small" type="button" data-exam-ai="' + esc(q.id) + '">AI 批改（按量计费，结果仅供参考）</button></div>';
      else h += '<div style="margin-top:8px;font-size:13px;color:#666">未填写 AI Key：本题为“待自评”，请对照下方答案自评；或去设置 → AI 解题填写 DeepSeek / 豆包 Key 后再点 AI 批改。</div>';
    }
    h += '<div style="margin-top:10px"><button class="g-btn ghost small" type="button" data-exam-ans-toggle="' + i + '">查看答案</button></div>'
      + '<div id="g-exam-ans-' + i + '" style="display:none;margin-top:10px;font-size:14.5px;line-height:1.7;background:#f5f5f7;border-radius:8px;padding:10px 12px">答案：<b>' + esc(q.answer) + '</b><div style="margin-top:6px">' + exTex(q.analysis || "") + '</div></div></div>';
  });
  h += '<div style="display:flex;gap:8px;margin:6px 0 20px"><button class="g-btn small" type="button" data-exam-again>再练一次</button><button class="g-btn ghost small" type="button" data-exam-close>返回搜索</button></div>';
  body.innerHTML = h;
  window.scrollTo(0, 0);
}
function examAiGrade(qid){
  var q = null;
  (EXAM.qs || []).forEach(function(x){ if (x.id === qid) q = x; });
  if (!q) return;
  if (typeof aiKey !== "function" || !aiKey()){ toast("请先去设置 → AI 解题填写 Key"); return; }
  var cfg = (typeof aiCfg === "function") ? aiCfg() : { channel: "deepseek", model: "deepseek-chat" };
  var ep = (typeof AI_ENDPOINTS !== "undefined" && AI_ENDPOINTS[cfg.channel]) ? AI_ENDPOINTS[cfg.channel] : "https://api.deepseek.com/v1/chat/completions";
  var prompt = "你是高中理科阅卷老师。请按高考阅卷标准批改下面这道题的学生作答，给出得分（满分 " + q.score + " 分）、扣分点和简短评语，只批改这道题。\n题目：" + q.stem + "\n参考答案：" + q.answer + "\n学生作答：" + (EXAM.answers[qid] || "（未作答文字）") + (EXAM.photos[qid] ? "（学生另附作答照片，无法在此展示，请按文字作答批改并注明未见照片）" : "");
  toast("AI 批改中…（按量计费，结果仅供参考）");
  fetch(ep, { method: "POST", headers: { "Content-Type": "application/json", "Authorization": "Bearer " + aiKey() }, body: JSON.stringify({ model: cfg.model || "deepseek-chat", messages: [{ role: "user", content: prompt }] }) })
    .then(function(r){ if (!r.ok) throw new Error("HTTP " + r.status); return r.json(); })
    .then(function(j){
      var txt = (((j.choices || [])[0] || {}).message || {}).content || "";
      EXAM.aiGrades[qid] = String(txt || "AI 未返回批改结果").slice(0, 2000);
      examRenderScore();
    }).catch(function(e){ toast("AI 批改失败：" + (e && e.message ? e.message : "网络错误")); });
}
/* ---------- 考点匹配出题 ---------- */
function matchPoolReady(){
  return Promise.all([(typeof exLoad === "function" ? exLoad() : Promise.resolve()), structLoadAll()]);
}
function matchTokens(q){
  return String(q || "").toLowerCase().replace(/[\s,，。；;、\/\\()（）《》"“”'‘’]+/g, " ").split(" ").filter(function(s){ return s.length > 0; });
}
function matchScore(q, tokens, phrase){
  var stem = String(q.stem || ""), tags = (q.tags || []).join(" "), chap = String(q.chapter || ""), ana = String(q.analysis || "");
  var hayStem = (stem + " " + tags + " " + chap).toLowerCase().replace(/\s+/g, "");
  var hayAll = (stem + " " + tags + " " + chap + " " + ana).toLowerCase().replace(/\s+/g, "");
  var score = 0, hitStem = 0;
  tokens.forEach(function(tk){
    var t = tk.replace(/\s+/g, "");
    if (!t) return;
    if (hayStem.indexOf(t) >= 0){ score += 3; hitStem++; }
    else if (hayAll.indexOf(t) >= 0){ score += 1; }
    else score -= 2;
  });
  if (phrase && hayStem.indexOf(phrase.replace(/\s+/g, "")) >= 0) score += 2;
  return { score: score, hitStem: hitStem };
}
function matchSearch(){
  var inp = $("g-match-input");
  var q = inp ? inp.value : MATCH.query;
  MATCH.query = q;
  if (!q || !String(q).trim()){ toast("请输入考点关键词，如：异面直线夹角、椭圆动点、弦长"); return; }
  toast("正在扫描匹配池…");
  matchPoolReady().then(function(){
    var tokens = matchTokens(q);
    var phrase = String(q).toLowerCase();
    var scored = [];
    (EX.questions || []).forEach(function(x){
      var s = matchScore(x, tokens, phrase);
      if (s.score > 0 && s.hitStem > 0) scored.push({ q: x, score: s.score });
    });
    scored.sort(function(a, b){ return b.score - a.score; });
    MATCH.results = scored.slice(0, 50).map(function(s){ return s.q; });
    MATCH.selected = {};
    matchRender();
  });
}
function matchRender(){
  var host = $("g-match-results"); if (!host) return;
  var h = "";
  if (!MATCH.results.length){
    h = '<div class="g-card g-empty"><div style="font-size:15px">没有找到强相关题目</div><p class="g-note">换个考点关键词试试，如“异面直线夹角”“椭圆动点”“弦长”。匹配池 = 本地题库 + 已结构化真题。</p></div>';
    host.innerHTML = h;
    return;
  }
  h = '<div style="display:flex;justify-content:space-between;align-items:center;gap:8px;margin:10px 0"><b style="font-size:15px">匹配到 ' + MATCH.results.length + ' 道强相关题</b>'
    + '<span style="display:flex;gap:6px"><button class="g-btn ghost small" type="button" data-match-select-mode>' + (MATCH.selectMode ? "完成选择" : "选择") + '</button>'
    + (MATCH.selectMode ? '<button class="g-btn small" type="button" data-match-synth>合成新套题 PDF</button>' : '') + '</span></div>';
  MATCH.results.forEach(function(q, i){
    var sel = !!MATCH.selected[q.id];
    var src = q.packId === "papers-structured" ? (q.online ? "在线题（GitHub raw）" : "本地题 · 真题") : "本地题 · 题库";
    var kpText = (q.tags && q.tags.length) ? q.tags.join(" / ") : (q.chapter || "");
    h += '<div class="g-card" style="margin-bottom:8px;padding:12px 14px;cursor:pointer" data-match-open="' + esc(q.id) + '">'
      + '<div style="display:flex;justify-content:space-between;gap:8px;align-items:flex-start"><div style="flex:1;min-width:0"><b style="font-size:14.5px">第 ' + (i + 1) + ' 题 · ' + esc(q.subject || "") + ' · ' + esc(kpText) + '</b>'
      + '<div class="g-note" style="margin-top:4px">' + esc(q.type || "习题") + ' · 难度：未标注 · ' + esc(src) + ' · ' + esc(q.source || "") + '</div>'
      + '<div style="font-size:14.5px;line-height:1.6;margin-top:6px;color:var(--label)">' + esc(String(q.stem || "").replace(/\$[^$]*\$/g, "〔公式〕").slice(0, 120)) + (String(q.stem || "").length > 120 ? "…" : "") + '</div></div>'
      + (MATCH.selectMode ? '<button class="g-btn ' + (sel ? "" : "ghost") + ' small" type="button" data-match-check="' + esc(q.id) + '" style="flex:none">' + (sel ? "✓ 已选" : "选择") + '</button>' : '<span class="g-chev">›</span>')
      + '</div></div>';
  });
  host.innerHTML = h;
}
function matchOpen(qid){
  var q = (typeof exFind === "function") ? exFind(qid) : null;
  if (!q){
    (EX.questions || []).forEach(function(x){ if (x.id === qid) q = x; });
  }
  if (!q){ toast("找不到这道题"); return; }
  MATCH.current = q; MATCH.currentSel = []; MATCH.currentFill = ""; MATCH.ansOpen = false;
  var v = $("g-match-view"); if (!v) return;
  v.style.display = "flex";
  matchRenderDetail();
  window.scrollTo(0, 0);
}
function matchClose(){ var v = $("g-match-view"); if (v) v.style.display = "none"; MATCH.current = null; }
function matchRenderDetail(){
  var q = MATCH.current; if (!q) return;
  var body = $("g-match-body"); if (!body) return;
  var t = $("g-match-title"); if (t) t.textContent = "试题详情 · " + (q.subject || "") + " · " + (q.type || "习题");
  var src = q.packId === "papers-structured" ? (q.online ? "在线题（GitHub raw 拉取）" : "本地题 · 真题") : "本地题 · 题库";
  var h = '<div style="background:#fff;color:#111;border-radius:12px;padding:16px">'
    + '<div style="font-size:13px;color:#666">' + esc(q.source || "") + ' · ' + esc(src) + ' · 考点：' + esc((q.tags && q.tags.length ? q.tags.join(" / ") : (q.chapter || ""))) + '</div>'
    + '<div style="font-size:16px;line-height:1.8;margin-top:10px">' + exTex(q.stem) + '</div>';
  if (q.options && q.options.length){
    q.options.forEach(function(opt){
      var letter = String(opt).charAt(0);
      var on = MATCH.currentSel.indexOf(letter) >= 0;
      h += '<button type="button" class="g-ex-opt' + (on ? " sel-correct" : "") + '" data-match-opt="' + esc(letter) + '" data-match-multi="' + ((String(q.answer || "").length > 1) ? "1" : "0") + '" style="background:' + (on ? "#e8f1ff" : "#f5f5f7") + ';color:#111">' + exTex(opt) + '</button>';
    });
    h += '<div style="margin-top:8px;font-size:14px;color:#333">已选：<b>' + esc(MATCH.currentSel.join("") || "（未选）") + '</b></div>';
  } else if (q.type === "填空"){
    h += '<div style="display:flex;gap:8px;margin-top:12px"><input class="g-input" id="g-match-fill" type="text" placeholder="键盘输入答案" autocomplete="off" value="' + esc(MATCH.currentFill) + '" style="background:#f5f5f7;color:#111"></div>';
  } else {
    h += '<p class="g-note" style="color:#666">主观题：请在纸上作答后查看解析。</p>';
  }
  h += '<div style="display:flex;gap:8px;margin-top:14px;flex-wrap:wrap"><button class="g-btn ghost small" type="button" data-match-ans>立即查看解析</button>'
    + '<button class="g-btn ghost small" type="button" data-match-fav="' + esc(q.id) + '">☆ 收藏</button>'
    + '<button class="g-btn ghost small" type="button" data-match-wrong="' + esc(q.id) + '">＋ 错题本</button></div>';
  if (MATCH.ansOpen){
    h += '<div style="margin-top:12px;font-size:15px;line-height:1.75;background:#f5f5f7;border-radius:8px;padding:12px">答案：<b>' + esc(q.answer || "") + '</b><div style="margin-top:8px">' + exTex(q.analysis || "") + '</div></div>';
  }
  h += '</div>';
  body.innerHTML = h;
  var fi = $("g-match-fill");
  if (fi) fi.addEventListener("input", function(){ MATCH.currentFill = fi.value; });
}
/* ---------- 合成套题 ---------- */
function synthList(){ var v = loadJSON(SYNTH_KEY, []); return Array.isArray(v) ? v : []; }
function synthSave(v){ saveJSON(SYNTH_KEY, v); }
function synthCreate(name){
  var ids = Object.keys(MATCH.selected).filter(function(id){ return MATCH.selected[id]; });
  if (!ids.length){ toast("请先在“选择”模式下勾选题目"); return null; }
  var qs = [];
  ids.forEach(function(id){
    var q = (typeof exFind === "function") ? exFind(id) : null;
    if (q) qs.push({ id: q.id, subject: q.subject, type: q.type, stem: q.stem, options: q.options || [], answer: q.answer, analysis: q.analysis, source: q.source, tags: q.tags || [], chapter: q.chapter });
  });
  if (!qs.length){ toast("选中的题目找不到了"); return null; }
  var nm = (name || "").trim() || ("合成套题 " + new Date().toISOString().slice(0, 10) + " " + qs.length + " 道");
  var item = { id: "synth-" + Date.now(), name: nm, at: Date.now(), count: qs.length, questions: qs };
  var list = synthList();
  list.unshift(item);
  synthSave(list);
  MATCH.selected = {}; MATCH.selectMode = false;
  matchRender();
  renderSynthCard();
  toast("已合成“" + nm + "”，归入设置 → 合成套题");
  return item;
}
function renderSynthCard(){
  var card = $("g-synth-card"); if (!card) return;
  var list = synthList();
  card.innerHTML = '<div class="g-row" data-synth-open style="cursor:pointer"><div class="g-ic">📑</div><div class="g-t"><b>合成套题</b><span>' + (list.length ? "已合成 " + list.length + " 套 · 点击查看" : "还没有合成套题，去搜索页用考点匹配出题后合成") + '</span></div><span class="g-chev">›</span></div>';
}
function synthOpenView(){
  var v = $("g-synth-view"); if (!v) return;
  switchTab("me");
  var mv = $("g-me-main"); if (mv) mv.style.display = "none";
  var sv = $("g-settings-view"); if (sv) sv.classList.remove("active");
  v.classList.add("active");
  synthRenderList();
  window.scrollTo(0, 0);
}
function synthCloseView(){
  var v = $("g-synth-view"); if (v) v.classList.remove("active");
  var mv = $("g-me-main"); if (mv) mv.style.display = "";
}
function synthRenderList(){
  var body = $("g-synth-body"); if (!body) return;
  var list = synthList();
  if (!list.length){ body.innerHTML = '<div class="g-card g-empty"><div style="font-size:15px">还没有合成套题</div><p class="g-note">去搜索页 → 考点匹配出题 → 点右上角“选择”勾选题 → 一键合成新套题 PDF。</p></div>'; return; }
  var h = "";
  list.forEach(function(s){
    h += '<div class="g-card glass-card" style="margin-bottom:10px;padding:14px 16px"><div style="display:flex;justify-content:space-between;gap:10px;align-items:flex-start"><div style="flex:1;min-width:0"><b>' + esc(s.name) + '</b><div class="g-note" style="margin-top:4px">' + esc(s.count) + ' 道题 · ' + esc(new Date(s.at).toLocaleDateString()) + '</div></div></div>'
      + '<div style="display:flex;gap:8px;margin-top:10px;flex-wrap:wrap"><button class="g-btn ghost small" type="button" data-synth-detail="' + esc(s.id) + '">打开</button><button class="g-btn ghost small" type="button" data-synth-share="' + esc(s.id) + '">分享 PDF</button><button class="g-btn ghost small" type="button" data-synth-del="' + esc(s.id) + '">删除</button></div></div>';
  });
  body.innerHTML = h;
}
function synthDetailHTML(s){
  var h = '<div style="display:flex;gap:8px;margin:4px 0 12px"><button class="g-btn ghost small" type="button" data-synth-back>‹ 返回合成套题</button><b style="font-size:16px">' + esc(s.name) + '</b></div>';
  s.questions.forEach(function(q, i){
    h += '<div class="g-card" style="margin-bottom:12px;padding:14px 16px;background:#fff;color:#111"><b>第 ' + (i + 1) + ' 题 · ' + esc(q.subject || "") + ' · ' + esc(q.type || "习题") + '</b><div class="g-note" style="color:#666;margin-top:4px">来源：' + esc(q.source || "") + ' · 考点：' + esc((q.tags && q.tags.length ? q.tags.join(" / ") : (q.chapter || ""))) + '</div>'
      + '<div style="font-size:15.5px;line-height:1.75;margin-top:6px">' + exTex(q.stem) + '</div>';
    if (q.options && q.options.length) q.options.forEach(function(opt){ h += '<div style="font-size:15px;line-height:1.7;margin-top:2px">' + exTex(opt) + '</div>'; });
    h += '<div style="margin-top:10px"><button class="g-btn ghost small" type="button" data-synth-ans="' + i + '">查看答案</button></div>'
      + '<div id="g-synth-ans-' + s.id + '-' + i + '" style="display:none;margin-top:10px;font-size:14.5px;line-height:1.7;background:#f5f5f7;border-radius:8px;padding:10px 12px">答案：<b>' + esc(q.answer || "") + '</b><div style="margin-top:6px">' + exTex(q.analysis || "") + '</div></div></div>';
  });
  return h;
}
function synthOpenDetail(id){
  var s = null;
  synthList().forEach(function(x){ if (x.id === id) s = x; });
  if (!s) return;
  var body = $("g-synth-body"); if (!body) return;
  body.innerHTML = synthDetailHTML(s);
  window.scrollTo(0, 0);
}
function synthDelete(id){
  synthSave(synthList().filter(function(x){ return x.id !== id; }));
  renderSynthCard();
  synthRenderList();
  toast("已删除该合成套题");
}
function synthPrintHTML(s){
  var h = '<div style="font-family:sans-serif;color:#111;background:#fff;padding:24px;max-width:760px"><h1 style="font-size:20px;text-align:center">' + esc(s.name) + '</h1><p style="text-align:center;color:#666;font-size:13px">StudyBot 合成套题 · ' + esc(s.count) + ' 道题 · ' + esc(new Date(s.at).toLocaleDateString()) + '</p>';
  s.questions.forEach(function(q, i){
    h += '<div style="margin:18px 0;padding-top:12px;border-top:1px solid #ddd"><b>第 ' + (i + 1) + ' 题（' + esc(q.subject || "") + ' · ' + esc(q.type || "习题") + '）</b><div style="font-size:12px;color:#666;margin-top:4px">来源：' + esc(q.source || "") + ' · 考点：' + esc((q.tags && q.tags.length ? q.tags.join(" / ") : (q.chapter || ""))) + '</div>'
      + '<div style="font-size:15px;line-height:1.7;margin-top:8px">' + exTex(q.stem) + '</div>';
    if (q.options && q.options.length) q.options.forEach(function(opt){ h += '<div style="font-size:14.5px;line-height:1.7">' + exTex(opt) + '</div>'; });
    h += '<div style="font-size:14px;margin-top:8px">答案：<b>' + esc(q.answer || "") + '</b></div><div style="font-size:13.5px;line-height:1.7;margin-top:6px">' + exTex(q.analysis || "") + '</div></div>';
  });
  return h + '</div>';
}
function synthSharePdf(id){
  var s = null;
  synthList().forEach(function(x){ if (x.id === id) s = x; });
  if (!s){ toast("找不到该合成套题"); return; }
  var fileName = s.name.replace(/[\\/:*?"<>|]/g, "_") + ".pdf";
  toast("正在生成 PDF…（本地渲染，中文以图片形式入 PDF）");
  var host = document.createElement("div");
  host.id = "g-synth-print";
  host.style.cssText = "position:fixed;left:-99999px;top:0;width:760px;background:#fff;color:#111;z-index:1";
  host.innerHTML = synthPrintHTML(s);
  document.body.appendChild(host);
  var finish = function(){ try { if (host.parentNode) host.parentNode.removeChild(host); } catch (e) {} };
  var fallbackHtml = function(){
    /* 兜底：本地 HTML 导出 + 系统打印转 PDF（不引外部库） */
    try {
      var blob = new Blob(["<!DOCTYPE html><html><head><meta charset='utf-8'><title>" + s.name + "</title></head><body>" + synthPrintHTML(s) + "</body></html>"], { type: "text/html" });
      if (typeof shareBlobFile === "function"){ shareBlobFile(s.name + ".html", blob, "text/html"); toast("PDF 组件不可用，已导出 HTML 文件，请用系统打印存为 PDF"); }
      else toast("PDF 组件不可用，请重试");
    } catch (e) { toast("导出失败：" + (e && e.message ? e.message : "")); }
    finish();
  };
  if (!window.html2canvas || !window.jspdf || !window.jspdf.jsPDF){ fallbackHtml(); return; }
  window.html2canvas(host, { backgroundColor: "#ffffff", scale: 2 }).then(function(cv){
    try {
      var pdf = new window.jspdf.jsPDF({ orientation: "p", unit: "pt", format: "a4" });
      var pw = pdf.internal.pageSize.getWidth(), ph = pdf.internal.pageSize.getHeight();
      var iw = cv.width, ih = cv.height, scale = Math.min(pw / iw, ph / ih);
      var pages = Math.max(1, Math.ceil((ih * scale) / ph));
      for (var p = 0; p < pages; p++){
        if (p > 0) pdf.addPage();
        var sy = p * ph / scale;
        var sh = Math.min(ih - sy, ph / scale);
        var tmp = document.createElement("canvas"); tmp.width = iw; tmp.height = Math.max(1, Math.round(sh));
        tmp.getContext("2d").drawImage(cv, 0, sy, iw, sh, 0, 0, iw, Math.round(sh));
        pdf.addImage(tmp.toDataURL("image/png"), "PNG", 0, 0, iw * scale, sh * scale);
      }
      if (typeof shareBlobFile === "function") shareBlobFile(fileName, pdf.output("blob"), "application/pdf");
      else toast("PDF 已生成，但当前环境不支持分享");
      toast("合成套题 PDF 已生成（html2canvas + 本地 jsPDF，中文正常显示）");
    } catch (e) { fallbackHtml(); return; }
    finish();
  }).catch(function(){ fallbackHtml(); });
}
