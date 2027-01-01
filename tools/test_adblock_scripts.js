// Offline response regressions; these do not emulate the phone's local cache.
const fs = require("node:fs");
const vm = require("node:vm");
const assert = require("node:assert/strict");

function apply(file, url, json) {
  const before = JSON.stringify(json);
  let result;
  const context = {
    $request: {url},
    $response: {body: before},
    $done: (value) => { result = value; }
  };
  vm.runInNewContext(fs.readFileSync(file, "utf8"), context, {timeout: 2000});
  assert.ok(result !== undefined, file + " must call $done");
  return result.body ? JSON.parse(result.body) : JSON.parse(before);
}

const jd = "scripts/jd_ads_only.js";
const jdURL = "https://api.m.jd.com/client.action?functionId=start&client=apple";
const origJD = {images: [{url: "ad.jpg"}], showTimesDaily: 9, cart: [101], login: {token: "untouched"}};
const outJD = apply(jd, jdURL, origJD);
assert.equal(outJD.images.length, 0);
assert.equal(outJD.showTimesDaily, 0);
assert.equal(outJD.cart[0], 101);
assert.equal(outJD.login.token, "untouched");
assert.equal(apply(jd, "https://api.m.jd.com/client.action?functionId=checkout", origJD).images.length, 1);

const fish = "scripts/xianyu_feed_ads.js";
const feedURL = "https://acs.m.goofish.com/gw/mtop.taobao.idlehome.home.nextfresh/1.0/";
const origFish = {data: {sections: [{data: {bizType: "AD"}}, {data: {bizType: "PRODUCT", item: 42}}]}, ret: ["SUCCESS"]};
const outFish = apply(fish, feedURL, origFish);
assert.equal(outFish.data.sections.length, 1);
assert.equal(outFish.data.sections[0].data.item, 42);
assert.equal(outFish.ret[0], "SUCCESS");
assert.equal(apply(fish, "https://acs.m.goofish.com/gw/mtop.trade.order.create/1.0/", origFish).data.sections.length, 2);

const bili = "scripts/bilibili_splash_cache.js";
const origBili = {data: {show: {item: 1}, list: [{image: "ad"}], max_time: 7, min_interval: 0, pull_interval: 0}, status: 200};
const outBili = apply(bili, "https://app.bilibili.com/x/v2/splash/list?x=1", origBili);
assert.equal(Object.prototype.hasOwnProperty.call(outBili.data, "show"), false);
assert.equal(outBili.data.list.length, 0);
assert.equal(outBili.data.max_time, 0);
assert.equal(outBili.data.pull_interval, 0);
assert.equal(outBili.status, 200);
assert.ok(Object.prototype.hasOwnProperty.call(apply(bili, "https://app.bilibili.com/x/v2/feed/index", origBili).data, "show"));

// Entire dedicated ad responses must be empty, even when the server changes shape.
for (const endpoint of ["list", "show", "brand/list", "event/list2"]) {
  for (const data of [
    {list: {show: [{image: "ad"}], preload: [{video: "ad"}]}},
    {new_payload: {campaign: {creative: "ad"}}, pull_interval: 31536000},
    [{image: "ad"}], null
  ]) {
    const url = "https://app.bilibili.com/x/v2/splash/" + endpoint + "?build=91800100";
    const result = apply(bili, url, {code: 0, data});
    assert.equal(result.code, 0);
    assert.equal(result.data.list.length, 0);
    assert.equal(result.data.pull_interval, 0);
    assert.equal(JSON.stringify(result).includes('"ad"'), false, endpoint + " leaked a creative");
  }
}
// Match only the four dedicated splash URLs, not lookalike paths or unrelated hosts.
for (const url of [
  "https://app.bilibili.com/x/v2/feed/index",
  "https://app.bilibili.com/x/v2/splash/listen",
  "https://example.com/x/v2/splash/list"
]) assert.deepEqual(apply(bili, url, origBili), origBili);

for (const raw of ["", "not-json", "null", "[]"]) {
  let output;
  vm.runInNewContext(fs.readFileSync(bili, "utf8"), {
    $request: {url: "https://app.bilibili.com/x/v2/splash/show"},
    $response: {body: raw},
    $done: value => { output = value; }
  }, {timeout: 2000});
  assert.equal(JSON.parse(output.body).code, 0);
  assert.equal(JSON.parse(output.body).data.list.length, 0);
}

console.log("Ad response regression tests passed (JD/Goofish/Bilibili).");



const safe = "scripts/json_ads_safe.js";
const doub = {splash_ad: {image: {url: "ad"}, id: 1}, normal: {id: 7}};
const dout = apply(safe, "https://api.douban.com/v2/feed", doub);
assert.deepEqual(dout.splash_ad, {}); assert.equal(dout.normal.id, 7);
const feed = {data:{items:[{id:1},{card_type:"ad",id:2}]}};
assert.equal(apply(safe, "https://app.bilibili.com/x/v2/feed/index?x=1", feed).data.items.length,1);
const amap = {data:{SplashScreenControl:{value:"ad"}, map:{value:42}}, code:0};
const amapout = apply("scripts/amap_splash_config.js", "https://m5.amap.com/ws/shield/frogserver/aocs/updatable/1?x=1", amap);
assert.equal(amapout.data.SplashScreenControl.value, ""); assert.equal(amapout.data.map.value,42);
const xyurl = "https://acs.m.goofish.com/gw/mtop.taobao.idlecommerce.splash.ads/2.0/";
const xy = {api:"mtop.taobao.idlecommerce.splash.ads",ret:["SUCCESS::调用成功"],data:{adMap:{a:1},cacheAd:[{id:9}],normal:{id:4}}};
const xyout=apply("scripts/xianyu_splash.js",xyurl,xy);
assert.deepEqual(xyout.data.adMap,{}); assert.equal(xyout.data.cacheAd.length,0); assert.equal(xyout.data.normal.id,4);
assert.deepEqual(apply("scripts/xianyu_splash.js",xyurl,{...xy,ret:["FAIL"]}),{...xy,ret:["FAIL"]});
assert.equal(apply(jd,"https://api.m.jd.com/client.action?client=apple&functionId=start",origJD).images.length,0);

// B站首页仅移除明确广告卡和广告横幅，保留普通内容与嵌套数据。
const biliFeed = {data:{items:[{id:1,card_type:'small_cover',nested:{is_ad:true}},{id:2,card_goto:'ad_web'},{id:3,is_ad:true},{id:4,card_type:'banner_v8',banner_item:[{type:'ad',id:'a'},{type:'normal',id:'b'}]}]}};
const feedClean=apply(safe,'https://app.bilibili.com/x/v2/feed/index?x=1',biliFeed);
assert.deepEqual(feedClean.data.items.map(x=>x.id),[1,4]);
assert.equal(feedClean.data.items[0].nested.is_ad,true);
assert.deepEqual(feedClean.data.items[1].banner_item,[{type:'normal',id:'b'}]);
assert.deepEqual(apply(safe,'https://app.bilibili.com/x/v2/feed/index/story?x=1',biliFeed),biliFeed);

function applyHtml(url,body) {
 let result; vm.runInNewContext(fs.readFileSync('scripts/wechat_article_ads.js','utf8'), {
   $request:{url},$response:{body},$done:x=>{result=x;}
 }, {timeout:2000});
 assert.ok(result !== undefined);return result.body === undefined ? body : result.body;
}
const article='<html><script>const t="<div id=\'js_bottom_ad_area\'>";</script><div id="main">正文<div>嵌套内容</div></div><div id="js_bottom_ad_area"><div>广告</div><div>第二层<div>嵌套</div></div></div><div id="related">推荐文章</div></html>';
const wx=applyHtml('https://mp.weixin.qq.com/s?__biz=test',article);
assert.ok(wx.includes('正文<div>嵌套内容</div>'));assert.ok(wx.includes('推荐文章'));assert.ok(!wx.includes('第二层'));
assert.equal(applyHtml('https://mp.weixin.qq.com/s?x=1','<div data-id="js_bottom_ad_area">正文</div>'),'<div data-id="js_bottom_ad_area">正文</div>');
assert.equal(applyHtml('https://mp.weixin.qq.com/s?x=1','<div id="js_bottom_ad_area"><div>正文'),'<div id="js_bottom_ad_area"><div>正文');
assert.equal(applyHtml('https://example.com/s?x=1',article),article);

// Splash responses must discard new envelope creatives and stale cache headers.
let splashOutput;
vm.runInNewContext(fs.readFileSync(bili, 'utf8'), {
  $request: {url: 'https://app.bilibili.com/x/v2/splash/list?private=test'},
  $response: {status: 200, headers: {'content-length': '900', 'Content-Encoding': 'gzip', ETag: 'old', 'cache-control': 'max-age=999'}, body: JSON.stringify({data: {}, creative: 'ad'})},
  $done: value => { splashOutput = value; }
}, {timeout: 2000});
assert.equal(JSON.parse(splashOutput.body).creative, undefined);
assert.equal(splashOutput.headers['Cache-Control'], 'no-store, no-cache, must-revalidate');
assert.ok(!Object.keys(splashOutput.headers).some(key => /^(content-length|content-encoding|etag)$/i.test(key)));
const amapScript = 'scripts/amap_splash_config.js';
const amapX = 'https://m5-x.amap.com/ws/shield/frogserver/aocs/updatable/1?x=1';
assert.equal(apply(amapScript, amapX, amap).data.SplashScreenControl.value, '');
for (const url of [amapX.replace('/1?', '/10?'), amapX.replace('m5-x.amap.com', 'example.com'), amapX.replace('frogserver/aocs/updatable/1', 'navigation/route')]) {
  assert.deepEqual(apply(amapScript, url, amap), amap);
}
for (const raw of ['', 'broken', 'null', '[]']) {
  let calls = 0;
  vm.runInNewContext(fs.readFileSync(amapScript, 'utf8'), {
    $request: {url: amapX}, $response: {body: raw}, $done: () => {calls++;}
  }, {timeout: 2000});
  assert.equal(calls, 1);
}
console.log('Splash envelope, cache headers, and Amap alternate-host regressions passed.');

// Verify real dispatch paths as well as individual transformations.
for (const suffix of ['/A1b-C_d', '/A1b-C_d?scene=1', '/A1b-C_d/']) {
  assert.equal(applyHtml('https://mp.weixin.qq.com/s'+suffix,article),wx);
}
for (const suffix of ['afety','/a/b','/a.html','/']) {
  assert.equal(applyHtml('https://mp.weixin.qq.com/s'+suffix,article),article);
}
for (const api of [xy.api,'mtop.taobao.idlecommerce.splash.async.ads']) {
  for (const v of ['1.0','2.0']) {
    const url = 'https://g-acs.m.goofish.com/gw/'+api+'/'+v+'/?t=1';
    const sample = {...xy,api,v};
    const clean = apply('scripts/xianyu_splash.js',url,sample);
    assert.deepEqual(clean.data,{adMap:{},cacheAd:[],normal:{id:4}});
    for (const other of [{...sample, v:'3.0'}, {...sample,api:'other'}, {...sample,ret:['FAIL']},
      {...sample,data:{unrecognized:1}}]) {
      assert.deepEqual(apply('scripts/xianyu_splash.js',url,other),other);
    }
  }
}
const travel={data:{flight:'test',ticket:{id:1},ads:[1]}};
assert.deepEqual(apply(safe,'https://home.umetrip.com/gateway/api/umetrip/native',travel),
  {data:{flight:'test',ticket:{id:1},ads:[]}});
assert.equal(apply(amapScript,amapX.replace('/1?', '/1/?'),amap).data.SplashScreenControl.value,'');
assert.deepEqual(apply(bili,'https://app.bilibili.com/x/v2/splash/event/list2/?x=1',origBili).data.list,[]);
assert.deepEqual(apply('scripts/zhuzher_ads_empty.js','https://api.5th.zone/ads/v3/type/8/items/',{}).result.data,[]);
console.log('WeChat, Goofish versions, travel, splash and ordinary data checks passed.');

const storyUrl = 'https://app.bilibili.com/x/v2/feed/index/story?build=1';
const ordinary = {card_goto:'vertical_av',ad_info:{},image_infos:[1],course_info:{id:3},
  story_cart_icon:{icon:'cart'},game_info:{name:'game'},free_flow_toast:'test'};
const story = {code:0,data:{cursor:7,items:[ordinary,{card_goto:'vertical_ad_av'},
  {card_goto:'vertical_ad_live'}, {card_goto:'vertical_ad_picture'},null]}};
assert.deepEqual(apply(safe,storyUrl,story), {code:0,data:{cursor:7,items:[ordinary,null]}});
assert.deepEqual(apply(safe,storyUrl,{...story,code:-1}),{...story,code:-1});
assert.deepEqual(apply(safe,storyUrl.replace('story?', 'story/detail?'),story),story);

// X app and web: keep ordinary replies, cursors and text.
{
  const file = "scripts/x_timeline_ads.js";
  const url = "https://x.com/i/api/graphql/a-B_4/TweetDetail?variables=1";
  const normal = {entryId:"tweet-1",content:{itemContent:{text:"promoted-tweet-2 Ad"}}};
  const cursor = {entryId:"cursor-bottom-3"};
  const ad = {entryId:"promoted-tweet-2"};
  const nested = {item:{itemContent:{tweet_results:{result:{promotedMetadata:{id:"4"}}}}}};
  const event = {item:{clientEventInfo:{details:{timelinesDetails:{injectionType:"ForYouPromoted"}}}}};
  const moduleOf = items => ({entryId:"thread-1",content:{items}});
  const doc = (entries,moduleItems) => ({data:{thread:{instructions:[{entries},{moduleItems}]},other:[normal]}});
  const input = doc([ad,normal,moduleOf([nested,normal]),moduleOf([event]),cursor],[nested,event,normal]);
  const expected = doc([normal,moduleOf([normal]),cursor],[normal]);
  const moduleText = fs.readFileSync("Module.sgmodule","utf8");
  const pattern = new RegExp(moduleText.match(/^x_timeline_ads .*?pattern=([^,]+)/m)[1]);
  for (const op of ["TweetDetail","ConversationTimeline","HomeTimeline","HomeLatestTimeline","SearchTimeline","UserTweets","UserTweetsAndReplies","ListLatestTweetsTimeline","CommunityTweetsTimeline","ExplorePage"]) {
    for (const host of ["x.com","twitter.com","api.x.com","api.twitter.com"]) {
      const target = url.replace("TweetDetail",op).replace("x.com",host);
      assert.ok(pattern.test(target));
      assert.deepEqual(apply(file,target,input),expected);
    }
  }
  for (const target of [url.replace("x.com","api.x.com.example.org"),url.replace("x.com","user.twitter.com"),url.replace("TweetDetail","TweetDetailOther"),url.replace("TweetDetail","DMInbox")]) {
    assert.ok(!pattern.test(target));
    assert.deepEqual(apply(file,target,input),input);
  }
  for (const body of ["","{promoted",JSON.stringify(expected),JSON.stringify(input).replace('"thread"', '"__srXInt_1234567890123456789"')]) {
    const calls=[];
    vm.runInNewContext(fs.readFileSync(file,"utf8"),{$request:{url},$response:{body},$done:v=>calls.push(v)});
    assert.equal(JSON.stringify(calls),"[{}]");
  }
  const withId = value => JSON.stringify(value).replace('"thread"', '"id":1234567890123456789,"otherId":"1234567890123456789","thread"');
  let precise;
  vm.runInNewContext(fs.readFileSync(file,"utf8"),{$request:{url},$response:{body:withId(input)},$done:v=>precise=v});
  assert.equal(precise.body,withId(expected));
  const cursorWithAdId = {entryId:"cursor-ad-3"};
  const organic = {entryId:"tweet-22",content:{itemContent:{text:"广告",monetizable:true,impression_id:"123",advertiser_results:{}}}};
  const promoted = [
    {entry_id:"promoted-carousel-1"}, {entryId:"ad-2"},
    {content:{promoted_metadata:{}}}, {content:{item_content:{is_promoted:true}}},
    {item:{client_event_info:{details:{timelines_details:{injection_type:"PromotedReply"}}}}},
    {content:{itemContent:{tweet_results:{result:{tweet:{legacy:{scribe_key:"ad"}}}}}}},
    {content:{itemContent:{tweet_results:{result:{__typename:"TimelineTweetPromoted"}}}}},
    {content:{itemContent:{socialContext:{text:"Sponsored"}}}}
  ];
  const more = {data:{instructions:[
    {entry:ad},{replaceEntry:{entry:promoted[0]}},
    {addToModule:{moduleItems:[normal,...promoted]}},
    {entries:[cursorWithAdId,organic,moduleOf([normal,...promoted]),...promoted]}
  ]}};
  const clean = {data:{instructions:[{addToModule:{moduleItems:[normal]}},
    {entries:[cursorWithAdId,organic,moduleOf([normal])]}]}};
  for (const op of ["HomeTimelineUrt","ForYouTimeline","FollowingTimeline","ListRankedTweetsTimeline","UserMedia","Bookmarks","GenericTimelineById","homeTimeline"]) {
    const target = "https://albtls.t.co/graphql/abc/"+op;
    assert.ok(pattern.test(target));
    assert.deepEqual(apply(file,target,more),clean);
  }
  const legacyURL = "https://twitter.com/2/timeline/conversation/12.json?count=20";
  const oldDoc = entries => ({globalObjects:{tweets:{"5":{promoted_metadata:{}}}},timeline:{instructions:[{addEntries:{entries}}]}});
  assert.ok(pattern.test(legacyURL));
  assert.deepEqual(apply(file,legacyURL,oldDoc([normal,{content:{item:{tweet:{id:"5"}}}},cursor])),oldDoc([normal,cursor]));
  for (const host of ["ads-twitter.com","p.twitter.com","scribe.twitter.com","syndication.twitter.com","syndication-o.twitter.com","urls.api.twitter.com"]) {
    assert.ok(moduleText.includes("DOMAIN-SUFFIX,"+host+",REJECT,"));
  }
  assert.ok(moduleText.includes("DOMAIN,ads-api.x.com,REJECT,"));
  assert.ok(!moduleText.includes("DOMAIN,api.twitter.com,REJECT,"));
  const hosts = moduleText.match(/^hostname = (.*)$/m)[1].split(",");
  for (const host of ["x.com","twitter.com","albtls.t.co","api.x.com"]) assert.ok(hosts.includes(host));
  for (const host of ["api.twitter.com","*.twitter.com","*.x.com"]) assert.ok(!hosts.includes(host));
  const raw = [ad,normal,{item:{advertiser_results:{result:{id:"42"}}}},
    {entryId:"promotedFoo-1"},{content:{itemContent:{clientEventInfo:{action:"ad_click"}}}},
    {content:{itemContent:{tweet_results:{result:{legacy:{extended_entities:{media:[
      {additional_media_info:{monetizable:true}}
    ]}}}}}}},cursor];
  for (const target of ["https://api.twitter.com/graphql/q123/TweetDetail?x=1",
     "https://api.x.com/2/timeline/conversation/123.json",
     "https://api.x.com/graphql/q123/HomeTimelineV2"]) {
    assert.ok(pattern.test(target));
    assert.deepEqual(apply(file,target,{payload:{replies:raw}}),{payload:{replies:[normal,cursor]}});
    assert.deepEqual(apply(file,target,raw),[normal,cursor]);
  }
  for (const [target,body,match] of [
    ["https://api.x.com/graphql/SECRET/TweetDetailV2?token=SECRET",JSON.stringify(input),/api\.x\.com TweetDetail json lists=\d+ removed=5$/],
    ["https://api.twitter.com/i/api/2/timeline/conversation/123456789.json","SECRET",/legacy-replies not-json lists=0 removed=0$/],
    [url,JSON.stringify({data:{text:"SECRET"}}),/TweetDetail json lists=0 removed=0$/]
  ]) {
    assert.ok(pattern.test(target));
    const lines=[];
    vm.runInNewContext(fs.readFileSync(file,"utf8"),{$request:{url:target},$response:{body},console:{log:m=>lines.push(m)},$done:()=>{}});
    assert.equal(lines.length,1);
    assert.match(lines[0],match);
    assert.doesNotMatch(lines[0],/SECRET|123456789/);
  }
  console.log("X native API and web response fixtures passed.");
}
