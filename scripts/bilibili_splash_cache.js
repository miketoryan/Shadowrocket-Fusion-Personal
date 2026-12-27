// Dedicated Bilibili splash endpoints contain startup ads only.
// Replace the complete ad payload so unfamiliar nested fields cannot retain creatives.
(function () {
  try {
    const url = String(($request && $request.url) || "");
    if (!/^https?:\/\/app\.bilibili\.com\/x\/v2\/splash\/(?:list|show|brand\/list|event\/list2)\/?(?:\?|$)/.test(url)) return $done({});
    let obj;
    try {
      obj = JSON.parse(($response && $response.body) || "{}");
    } catch (_) {
      obj = {};
    }
    if (!obj || typeof obj !== "object" || Array.isArray(obj)) obj = {};
    const originalType = Array.isArray(obj.data) ? "array" : typeof obj.data;
    const originalKeys = Object.keys(obj).length;
    // A dedicated splash response may also carry new top-level creative fields.
    obj = {code: 0, message: "0", ...(obj.status === undefined ? {} : {status: obj.status})};
    obj.data = {list: [], max_time: 0, min_interval: 0, pull_interval: 0};
    // Do not tell the app to retain its previous splash configuration for a year.
    const headers = {...(($response && $response.headers) || {})};
    for (const key of Object.keys(headers)) {
      if (/^(content-length|content-encoding|etag|last-modified|cache-control|expires|content-type)$/i.test(key)) delete headers[key];
    }
    headers["Content-Type"] = "application/json; charset=utf-8";
    headers["Cache-Control"] = "no-store, no-cache, must-revalidate";
    headers["Expires"] = "0";
    console.log("bili_splash_empty v20261227 path=" + url.split("?")[0] +
      " status=" + String($response.status || $response.statusCode || "unknown") +
      " data_type=" + originalType + " envelope_keys=" + originalKeys);
    return $done({body: JSON.stringify(obj), headers});
  } catch (_) {
    return $done({});
  }
})();
