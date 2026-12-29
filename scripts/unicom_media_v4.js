// Shadowrocket | China Unicom | v4 iOS 13.2 INIT ad-media test + v3 diagnostics
// No network calls or storage. Limit new filtering to media on already blocked Unicom ad hosts.
(function () {
  "use strict";
  const endpoint = /^https:\/\/m\.client\.10010\.com\/mobileService\/customer\/getclientconfig\.htm\?(?:[^&#]*&)*version=iphone_c(?:@|%40)13\.0200(?:&|$)/;
  const adKey = /^(?:splash|splashscreen|openscreen|start|startup|startscreen|boot|bootscreen|launch|launchscreen|welcome|welcomescreen|kaiping)(?:ad|ads|adv|advert|advertise|advertisement|advertising)(?:list|data|info|config|url|image|imageurl|videourl|material|materials)?$/;
  const switchKey = /^(?:is|show|isshow|enable|isenable|open|isopen)?(?:splash|splashscreen|openscreen|start|startup|startscreen|boot|bootscreen|launch|launchscreen|welcome|welcomescreen|kaiping)(?:ad|ads|adv|advert|advertise|advertisement|advertising)(?:open|show|enabled|enable|switch|flag|isopen|isshow)?$/;
  function replacement(key, raw) {
    const name = key.replace(/[_-]/g, "").toLowerCase();
    if (!adKey.test(name) && !switchKey.test(name)) return raw;
    const val = JSON.parse(raw);
    if (val === null || val === false || val === 0 || val === "") return raw;
    if (val === true) return "false";
    if (val === 1) return "0";
    if (typeof val === "string") {
      if (val === "1") return '"0"';
      if (/^true$/i.test(val)) return '"false"';
      if (/^on$/i.test(val)) return '"off"';
      if (/^yes$/i.test(val)) return '"no"';
      if (/^Y$/i.test(val)) return '"N"';
      if (!adKey.test(name)) return raw;
      if (/^(?:https?:)?\/\//i.test(val)) return '""';
      if (/^\s*[\[{]/.test(val)) {
        const inner = JSON.parse(val);
        if (inner && Object.keys(inner).length) return Array.isArray(inner) ? '"[]"' : '"{}"';
      }
    }
    if (adKey.test(name) && typeof val === "object" && Object.keys(val).length) {
      return Array.isArray(val) ? "[]" : "{}";
    }
    return raw;
  }

  // Keep untouched JSON bytes, including long numeric IDs and escape sequences.
  function filter(body) {
    const doc = JSON.parse(body);
    if (!doc || Array.isArray(doc) || typeof doc !== "object") return null;
    const token = /"(?:\\[\s\S]|[^"\\])*"|[{}\[\]:,]|[^\s{}\[\]:,"]+/g;
    let cursor = 0, changed = 0, matched = 0, out = "", m;
    while ((m = token.exec(body)) !== null) {
      if (m[0][0] !== '"' || m[0].length > 96) continue;
      const key = JSON.parse(m[0]);
      if (!/(?:ad|kai|splash|launch|start|boot|welcome|screen)/i.test(key)) continue;
      const name = key.replace(/[_-]/g, "").toLowerCase();
      if (!adKey.test(name) && !switchKey.test(name)) continue;
      const after = token.lastIndex;
      const colon = token.exec(body);
      if (!colon || colon[0] !== ":") { token.lastIndex = after; continue; }
      const first = token.exec(body);
      if (!first) return null;
      const start = first.index;
      let depth = first[0] === "[" || first[0] === "{" ? 1 : 0;
      while (depth > 0) {
        const next = token.exec(body);
        if (!next) return null;
        if (next[0] === "[" || next[0] === "{") depth++;
        if (next[0] === "]" || next[0] === "}") depth--;
      }
      const end = token.lastIndex;
      const raw = body.slice(start, end);
      matched++;
      let value = raw;
      try { value = replacement(key, raw); } catch (_) { continue; }
      if (value !== raw) {
        out += body.slice(cursor, start) + value;
        cursor = end;
        changed++;
      }
    }
    if (!changed) return {matched, changed};
    const result = out + body.slice(cursor);
    JSON.parse(result);
    return {matched, changed, body:result};
  }

  // Temporary local diagnostics. Never print keys, values, URLs, IDs or errors.
  const observe = /^https:\/\/m\.client\.10010\.com\/(?:mobileService\/activity\/getClientNoticeProIds\.htm|mobileService\/customer\/getDynamicData\.htm|video_recommend\/content\/screenSwitch|clientIndex\/homefusion\/fuInter|clientIndex\/api\/v1\/index\/queryIndexCfig\/[0-9]+\/[0-9]+|mobileserviceNine\/api\/v1\/index\/queryCfig)(?:\?|$)/;
  function route(url) {
    if (endpoint.test(url)) return "INIT";
    if (!observe.test(url)) return "";
    const path = url.split("?")[0];
    if (/\/getClientNoticeProIds\.htm$/.test(path)) return "NOTICE";
    if (/\/getDynamicData\.htm$/.test(path)) return "DYNAMIC";
    if (/\/screenSwitch$/.test(path)) return "SCREEN";
    if (/\/fuInter$/.test(path)) return "FUSION";
    if (/\/queryIndexCfig\//.test(path)) return "INDEX";
    if (/\/queryCfig$/.test(path)) return "MATERIAL";
    return "";
  }
  function inspect(code, body) {
    let splash=0, ad=0, timer=0, material=0, sdk=0, media=0, host=0;
    let fmt="empty", left=10000, nested=0, limited=false, wrapped=0;
    function visit(x, depth) {
      if (--left < 0 || depth > 18) { limited=true; return; }
      if (typeof x === "string") {
        if (x.length > 65536) { limited=true; return; }
        const t=x.trim();
        if (/^[{\[]/.test(t) && nested+t.length <= 262144) {
          try {
            const child=JSON.parse(t);
            nested+=t.length;
            visit(child, depth+1);
            return;
          } catch (_) {}
        }
        if (t.length >= 160 && /^[a-zA-Z0-9+/_=-]+$/.test(t)) wrapped++;
        if (/(?:穿山甲|优量汇|pangolin-sdk|pangle|gdtmob|csjads|ksad[s]?dk)/i.test(t)) sdk++;
        if (/(?:开屏|启动广告|启动页广告|欢迎页广告|splash[_-]?ad|ad[_-]?splash|launch[_-]?ad|kaiping)/i.test(t)) splash++;
        if (/^(?:https?:)?\/\//i.test(t)) {
          if (/\.(?:jpe?g|png|gif|mp4|webp|webm|mov|m3u8)(?:[?#]|$)/i.test(t)) media++;
          if (/^(?:https?:)?\/\/(?:smartad\.10010\.com|(?:[a-z0-9.-]+\.)?ad\.10010\.com|(?:[a-z0-9.-]+\.)?gdt\.qq\.com|[a-z0-9.-]*pangolin-sdk[a-z0-9.-]*\.com)(?:[/:?#]|$)/i.test(t)) host++;
        }
        return;
      }
      if (!x || typeof x !== "object") return;
      for (const k of Object.keys(x)) {
        if (left <= 0) { limited=true; break; }
        if (!Array.isArray(x)) {
          const key=k.slice(0,96).replace(/[-_.]/g, "").toLowerCase();
          if (/splash|kaiping|openscreen|launchscreen|startscreen|welcomescreen|startpage|开屏|启动页|欢迎页/.test(key) || adKey.test(key) || switchKey.test(key)) splash++;
          if (/advert|^ad(?:s|v|slist|list|slot|id|url|unit|code|placement|type|config|position|data|info|image|switch)?$|广告/.test(key)) ad++;
          if (/skiptime|showtime|countdown|skippable|skipsecond|skipbtn|倒计时/.test(key)) timer++;
          if (/material|creative|campaign|banner|poster|素材/.test(key)) material++;
          if (/pangolin|pangle|gdtad|csjad|adnetwork|adprovider|adsource|adsdk|ksad|穿山甲|优量汇/.test(key)) sdk++;
        }
        visit(x[k],depth+1);
      }
    }
    if (body != null && body !== "") {
      if (typeof body !== "string") fmt="binary";
      else if (body.length > 1048576) fmt="oversize";
      else {
        const s=body.trim().replace(/^\uFEFF/,"");
        try {
          const doc=JSON.parse(s);
          fmt=Array.isArray(doc)?"array":doc && typeof doc==="object"?"object":"scalar";
          visit(doc,0);
        } catch (_) {
          fmt=s.startsWith("<")?"markup":/^[a-zA-Z0-9+/_=-]{80,}$/.test(s)?"opaque":"text";
        }
      }
    }
    if (nested) fmt+="+json";
    if (wrapped) fmt+="+opaque";
    if (limited) fmt+="+partial";
    console.log("unicom_diag_v3 "+code+" fmt="+fmt+" splash="+splash+" ad="+ad+
      " timer="+timer+" material="+material+" sdk="+sdk+" media="+media+" host="+host);
  }
  let target="";
  try {
    target=route($request.url);
    if (target) inspect(target,$response.body);
  } catch (_) {}
  // The six additional routes are read-only. The original v2 filter follows for INIT.
  if (target!=="INIT") { $done({}); return; }

  // V4: only a URL string value whose own host and media path both match.
  // Ignore ordinary image servers, query-string filenames and object keys.
  const unicomMedia = /^(?:https?:)?\/\/(?:smartad\.10010\.com|(?:[a-z0-9-]+\.)*ad\.10010\.com)(?::(?:80|443))?\/[^\s?#\\]*\.(?:jpe?g|png|gif|mp4|webp|webm|mov|m3u8)(?:[?#][^\s]*)?$/i;
  function mediaPass(text, level, cap) {
    // Read JSON strings without re-serializing account numbers or the full document.
    const scan = /"(?:\\[\s\S]|[^"\\])*"/g;
    let m, pos=0, rewritten="", count=0;
    while ((m=scan.exec(text))!==null) {
      if (m[0].length<16 || m[0].length>131072) continue;
      let after=scan.lastIndex;
      while (/\s/.test(text.charAt(after))) after++;
      if (text.charAt(after)===":") continue;
      const str=JSON.parse(m[0]);
      const trimmed=str.trim();
      let replace=null;
      if (unicomMedia.test(trimmed)) {
        replace='""';
        count++;
      } else if (level<3 && /^[{\[]/.test(trimmed) && cap.left>=str.length) {
        cap.left-=str.length;
        try {
          JSON.parse(str);
          const inner=mediaPass(str,level+1,cap);
          if (inner.count) { replace=JSON.stringify(inner.text); count+=inner.count; }
        } catch (_) { continue; }
      }
      if (replace!==null) {
        rewritten+=text.slice(pos,m.index)+replace;
        pos=scan.lastIndex;
      }
    }
    if (!count) return {text,count:0};
    const updated=rewritten+text.slice(pos);
    JSON.parse(updated);
    return {text:updated,count};
  }

  let cleared=0;
  let response = {}, matched = 0, changed = 0;
  try {
    const body = $response.body;
    const status = parseInt($response.statusCode || $response.status || "200", 10);
    if (endpoint.test($request.url) && status === 200 && typeof body === "string" &&
        body.length > 0 && body.length <= 1048576) {
      const result = filter(body);
      if (result) {
        matched = result.matched;
        changed = result.changed;
        if (changed) response = {body:result.body};
        try {
          const filtered=mediaPass(changed ? result.body : body,0,{left:262144});
          if (filtered.count) {
            response={body:filtered.text};
            cleared=filtered.count;
          }
        } catch (_) {}
      }
    }
  } catch (_) { response = {}; }
  try { console.log("unicom_splash_v2 matched=" + matched + " changed=" + changed); } catch (_) {}
  try { console.log("unicom_media_v4 INIT cleared="+cleared); } catch (_) {}
  $done(response);
})();
