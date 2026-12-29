// Shadowrocket | China Unicom iOS 13.2 | getclientconfig.htm only
// No network calls or storage. Only exact splash-ad keys are eligible.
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
      }
    }
  } catch (_) { response = {}; }
  try { console.log("unicom_splash_v2 matched=" + matched + " changed=" + changed); } catch (_) {}
  $done(response);
})();
