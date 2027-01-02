// 仅处理已确认的列表层级。保留原始数字文本，避免长微博 ID 被舍入。
(function () {
  try {
    const match = /^https:\/\/api\.weibo\.cn\/2\/(comments\/mix_comments|statuses\/container_detail_(?:comment|mix)|searchall|statuses\/container_timeline_topic(?:page)?)(?:\?|$)/.exec($request.url);
    const raw = $response.body;
    if (!match || typeof raw !== "string" || raw.length > 4000000) return $done({});
    const numbers = [];
    const marker = "__wb_original_number_";
    const protectedBody = raw.replace(/"(?:[^"\\]|\\.)*"|-?\d+(?:\.\d+)?(?:[eE][+-]?\d+)?/g, s => {
      if (s[0] === '"') {
        if (JSON.parse(s).startsWith(marker)) throw Error("reserved value");
        return s;
      }
      if (s.length < 16 && Number.isFinite(Number(s))) return s;
      return '"' + marker + (numbers.push(s) - 1) + '"';
    });
    const obj = JSON.parse(protectedBody);
    if (!obj || obj.error_code || obj.error) return $done({});
    let changed = false;
    function filter(parent, key, ad) {
      if (!parent || !Array.isArray(parent[key])) return;
      const kept = parent[key].filter(x => !x || !ad(x));
      if (kept.length !== parent[key].length) {
        parent[key] = kept;
        changed = true;
      }
    }
    if (match[1] === "comments/mix_comments") {
      filter(obj, "datas", x => x.adType === "广告");
    } else if (match[1].startsWith("statuses/container_detail_")) {
      filter(obj, "items", x => x.commentAdType === "广告" || x.commentAdType === 1 || x.commentAdType === true);
    } else {
      const flagged = x => x.data && (x.data.mblogtypename === "广告" ||
        x.data.is_ad === 1 || x.data.is_ad === true ||
        (match[1] === "searchall" && x.data.ad_state === 1));
      filter(obj, "items", flagged);
      if (match[1] === "searchall" && Array.isArray(obj.items)) {
        for (const group of obj.items) filter(group, "items", flagged);
      }
    }
    if (!changed) return $done({});
    const body = JSON.stringify(obj).replace(/"(?:[^"\\]|\\.)*"/g, token => {
      const id = /^"__wb_original_number_(\d+)"$/.exec(token);
      return id ? numbers[id[1]] : token;
    });
    return $done({body});
  } catch (_) { return $done({}); }
})();
