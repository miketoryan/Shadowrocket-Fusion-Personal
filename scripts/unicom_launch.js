// China Unicom iOS | Filter launch placements locally. No logging, storage or network calls.
(function () {
  "use strict";
  const endpoint = /^https:\/\/m\.client\.10010\.com\/mobileService\/customer\/getclientconfig\.htm\?(?:[^&#]*&)*version=iphone_c(?:@|%40)13\.0200(?:&|$)/;
  const adKey = /^(?:splash|splashscreen|openscreen|start|startup|startscreen|boot|bootscreen|launch|launchscreen|welcome|welcomescreen|kaiping)(?:ad|ads|adv|advert|advertise|advertisement|advertising)(?:list|data|info|config|url|image|imageurl|videourl|material|materials)?$/;
  const switchKey = /^(?:is|show|isshow|enable|isenable|open|isopen)?(?:splash|splashscreen|openscreen|start|startup|startscreen|boot|bootscreen|launch|launchscreen|welcome|welcomescreen|kaiping)(?:ad|ads|adv|advert|advertise|advertisement|advertising)(?:open|show|enabled|enable|switch|flag|isopen|isshow)?$/;
  const unicomMedia = /^(?:https?:)?\/\/(?:smartad\.10010\.com|(?:[a-z0-9-]+\.)*ad\.10010\.com)(?::(?:80|443))?\/[^\s?#\\]*\.(?:jpe?g|png|gif|mp4|webp|webm|mov|m3u8)(?:[?#][^\s]*)?$/i;
  const home = /^https:\/\/m\.client\.10010\.com\/clientIndex\/api\/v1\/index\/queryIndexCfig\/[0-9]+\/[0-9]+(?:\?|$)/;
  const account = /^https:\/\/m\.client\.10010\.com\/mobileService\/customer\/accountListData\.htm(?:\?|$)/;
  const placement = /^(?:(?:is|has|show|enable|open|use|khd|unicom|enabled|isshow|isenable|isopen|app|home|ios|client|get|default|new|index|cold|hot|launch|first|dynamic|preload|advertise|ad|advert|advertising|ads|adv)){0,3}(?:splash(?:screen|page)?|kaiping(?:ye)?|openscreen|launchscreen|startscreen|startpage|startuppage|launchpage|welcomescreen|welcomepage|开屏(?:页广告|广告位|广告|页)?|启动页广告|欢迎页广告)(?:ad|ads|adv|advert|advertise|advertisement|advertising|gg)?(?:config|conf|cfg|cfig|list|setting|settings|advert|ads|ad|adv|state|showtime|interval|position|model|detail|value|param|params|json|dto|vo|info|data|content|material|materials|position|slot|pic|picture|img|image|images|video|resource|banner|poster|url|link|path|code|id|ids|type|time|duration|countdown|switch|flag|enable|enabled|show|open|isopen|isshow|status|display|开关|图片|列表|配置|地址){0,3}(?:v?\d{1,3})?$/;
  const slotLabel = /^(?:开屏(?:页|广告|广告位|页广告)?|启动页广告|启动广告|欢迎页广告|(?:app|home|index|cold|hot)?(?:splash(?:screen)?|kaiping|openscreen|launchscreen|startscreen)(?:ad|ads|adv|advert|advertise|advertisement|banner)?|(?:ad|ads|adv)splash|(?:launch|welcome|startup|start)ad)$/;
  const labelKey = /^(?:(?:ad|adv|advert|advertise|banner|position|placement|floor|module|slot|scene|resource|material|page|business|display|show|area|location|space|channel|config|element|component|template|tag|block|item|type|activity|marketing|image|pic|poster|creative|data|card|title|name|code|key|label|desc|text|remark|content)){1,3}$/;
  const asset = /^(?:(?:ad|adv|advert|advertise|banner|image|img|pic|picture|material|video|media|poster|background|bg|resource|creative|target|jump|action|click|redirect|detail|landing|link|url|path|file|src|source|icon|cover|list|data|content|button|h5|show|is|enable|enabled|switch|flag|countdown|duration|display|open|time|skip)){1,4}$/;
  const protect = /account|user|phone|mobile|login|token|payment|payinfo|balance|subscriber|identity|credential|avatar|nickname|password|order|实名|手机号|账号|支付/i;
  const normalize = k=>k.toLowerCase().replace(/[\s_.-]/g,"");
  const init=endpoint.test($request.url), index=home.test($request.url), acct=account.test($request.url);
  if (!init && !index && !acct) { $done({}); return; }
  function disabled(raw) {
    if (raw[0]==="{") return "{}";
    if (raw[0]==="[") return "[]";
    if (raw==="null" || raw==="false") return raw;
    if (raw==="true") return "false";
    if (raw[0]!=='"') return "0";
    const x=JSON.parse(raw).trim();
    if (/^(0|1|\d+)$/.test(x)) return '"0"';
    if (/^(?:true|false)$/i.test(x)) return '"false"';
    if (/^(?:on|off)$/i.test(x)) return '"off"';
    if (/^(?:yes|no)$/i.test(x)) return '"no"';
    if (/^[yn]$/i.test(x)) return '"N"';
    return x[0]==="["?'"[]"':x[0]==="{"?'"{}"':'""';
  }
  // Splice only selected values. Never round long numeric identifiers or re-encode unrelated fields.
  let remaining=262144;
  function clean(text,level) {
    JSON.parse(text);
    const tok=/"(?:\\[\s\S]|[^"\\])*"|[{}\[\]:,]|[^\s{}\[\]:,"]+/g;
    function next() { const m=tok.exec(text); if (!m) throw Error(); return m; }
    function read(m,depth,key) {
      if (depth>48) throw Error();
      const start=m.index, raw=m[0], array=raw==="[";
      if (array || raw==="{") {
        let pieces=[], tagged=false, keep=protect.test(key), cursor=start, out="", changed=false;
        let item=next();
        while (item[0]!=="]" && item[0]!=="}") {
          let k="";
          if (!array) {
            k=normalize(JSON.parse(item[0]));
            next(); item=next();
            if (protect.test(k)) keep=true;
          }
          const value=read(item,depth+1,k);
          if (!array && value.sensitive) keep=true;
          if (!array && labelKey.test(k) && item[0][0]==='"' && item[0].length<512) {
            const v=normalize(JSON.parse(item[0]));
            if (slotLabel.test(v) || /流量越用越便宜|充话费返购机券包/.test(v)) tagged=true;
          }
          pieces.push({key:k,start:item.index,end:tok.lastIndex,value});
          item=next();
          if (item[0]===",") item=next();
        }
        const end=tok.lastIndex;
        if (tagged && !keep && depth>0 && !protect.test(key) && /^(?:ads?|advs?|advertise|advertisement|banner|creative|poster|promotion|advert|adinfo|adconfig|admaterial)$/.test(key)) return {edit:"{}",tagged:true};
        if (array && pieces.some(p=>p.value.tagged)) {
          const kept=pieces.filter(p=>!p.value.tagged).map(p=>p.value.edit===undefined?text.slice(p.start,p.end):p.value.edit);
          return {edit:"["+kept.join(",")+"]"};
        }
        for (const p of pieces) {
          let edit=p.value.edit;
          const k=p.key;
          const explicit=adKey.test(k)||switchKey.test(k)||placement.test(k)||(!protect.test(k) && /(?:splash|kaiping|openscreen|launchscreen|startscreen|welcomescreen|startpage|开屏|启动页|欢迎页)/.test(k) && /(?:advert|adv|adlist|adurl|adinfo|adimage|adconfig|adswitch|广告|图片)/.test(k));
          if (explicit || (tagged && !keep && asset.test(k) && !/^(?:data|list|content)$/.test(k))) {
            edit=disabled(text.slice(p.start,p.end));
          }
          if (edit!==undefined) {
            out+=text.slice(cursor,p.start)+edit;
            cursor=p.end; changed=true;
          }
        }
        return {edit:changed?out+text.slice(cursor,end):undefined,tagged:tagged&&!keep,sensitive:keep};
      }
      if (raw[0]==='"' && raw.length<=262144 && (init || !protect.test(key))) {
        const value=JSON.parse(raw), x=value.trim();
        if (init && unicomMedia.test(x)) return {edit:'""'};
        if (/^(?:https?:)?\/\//i.test(x) && /(?:^|[\/_.-])(?:splash(?:ad|screen)?|kaiping|launchad|startadv|openscreen|welcomead)(?:[\/_.-]|$)/i.test(x.split(/[?#]/)[0]) && /\.(?:jpe?g|gif|png|webp|mp4|mov|m3u8|avif)(?:[?#]|$)/i.test(x)) return {edit:'""'};
        if (level<3 && /^[{\[]/.test(x) && remaining>=value.length) {
          remaining-=value.length;
          try { const inner=clean(value,level+1); if (inner!==value) return {edit:JSON.stringify(inner)}; } catch (_) {}
        }
      }
      return {};
    }
    const first=next();
    const result=read(first,0,"");
    if (result.edit===undefined) return text;
    const body=text.slice(0,first.index)+result.edit+text.slice(tok.lastIndex);
    JSON.parse(body);
    return body;
  }
  let response={};
  try {
    const body=$response.body;
    const status=parseInt($response.statusCode || $response.status || "200",10);
    if (status===200 && typeof body==="string" && body.length<=1048576 && /^\s*[\[{]/.test(body)) {
      const updated=clean(body,0);
      if (updated!==body) response={body:updated};
    }
  } catch (_) {}
  $done(response);
})();
