# 广告规则审核

北京时间 2027-01-02 09:40

本次新增或变化待审 **0** 项，未处理 **0** 项。另有 28 条接口已由域名拦截，单独归档。

分类共 4401 条上游记录。直接采用 3，缩小范围后采用 19，已有对应处理 22，不采用 118，保留观察 4239。多条候选可能对应同一条本地规则。保留观察包含尚待判断的变化。

## 新增或变化

本次没有新增待审项。

## 上游差异

未检测到上游规则变化。

## 开屏关键词命中 68 项

脚本名称也可能命中关键词，包括正常业务。归类按实际用途复核，不能按命中数推算广告数。

<details>
<summary>缩小范围后采用（5 项）</summary>

- **酷狗 · DOMAIN-KEYWORD**　酷狗开屏素材，仅拦主机，不按关键词拦截

  `DOMAIN-KEYWORD,splashimgbssdl.yun.kugou.com,REJECT`　编号 729a0a3011df
- **腾讯视频 · DOMAIN-SUFFIX**　腾讯视频开屏素材，仅拦主机，不扩展子域

  `DOMAIN-SUFFIX,splashqqlive.gtimg.com,REJECT`　编号 146adb1bc3c2
- **淘宝系 · Map Local**　一淘查询只匹配明确的 tao_splash 参数值

  `^https:\/\/acs\.m\.taobao\.com\/gw\/mtop\.etao\.noah\.query\/.+tao_splash data-type=text data="{}" header="Content…`　编号 2e871e9e9b37
- **淘宝系 · Map Local**　一淘查询只匹配明确的 tao_splash 参数值

  `^https?:\/\/acs\.m\.taobao\.com\/gw\/mtop\.etao\.noah\.query\/.+tao_splash data-type=text data="{}" header="Conten…`　编号 907e5b66ac59
- **淘宝系 · URL Rewrite**　一淘查询只匹配明确的 tao_splash 参数值

  `^https?:\/\/acs\.m\.taobao\.com\/gw\/mtop\.etao\.noah\.query\/.+tao_splash - reject`　编号 b43eae669f22

</details>

<details>
<summary>已有对应处理（8 项）</summary>

- **闲鱼 · Map Local**　闲鱼已处理已知 1.0 和 2.0 开屏响应，未知版本不强制替换

  `^https:\/\/acs\.m\.goofish\.com\/gw\/mtop\.taobao\.idlecommerce\.splash\.ads data-type=text data="{}" header="Cont…`　编号 622b91b84df7
- **高德 · Map Local**　高德 m5 启动广告已处理

  `^https?:\/\/m5\.amap\.com\/ws\/shield\/dsp\/app\/startup\/init\? data-type=text data="{}" header="Content-Type:app…`　编号 7873d0fd89fd
- **联通 · Map Local**　联通两个开屏入口已处理，保留账户信息

  `^https?:\/\/m\.client\.10010\.com\/uniAdmsInterface\/(getHomePageAd|getWelcomeAd) data-type=tiny-gif`　编号 9b596fdc74f6
- **微店 · Map Local**　微店开屏已有指定路径拦截

  `^https?:\/\/thor\.weidian\.com\/ares\/home\.splash data-type=text data=" "`　编号 91d842207f63
- **B站 · Script**　B站开屏已有四个独立路径的空响应脚本

  `http-response-jq ^https:\/\/app\.bilibili\.com\/x\/v2\/splash\/(list|show|event\/list2)\? '.data |= with_entries(i…`　编号 b16cec82415b
- **淘宝系 · Script**　淘宝启动接口已使用固定提交的脚本

  `淘宝 = type=http-response, pattern=^https?:\/\/guide-acs\.m\.taobao\.com\/gw\/mtop\.taobao\.(cloudvideo\.video\.quer…`　编号 78ad9171cb04
- **淘宝系 · Script**　淘宝启动接口已使用固定提交的脚本

  `阿里巴巴广告 = type=http-response, pattern=^https:\/\/guide-acs\.m\.taobao\.com\/gw\/mtop\.taobao\.(cloudvideo\.video\.q…`　编号 76b741f7dbd5
- **美图 · URL Rewrite**　美图开屏已有指定路径拦截

  `^https?:\/\/mea\.meitudata\.com\/kaiping - reject`　编号 946d9d7e8e05

</details>

<details>
<summary>不采用（11 项）</summary>

- **其他 · Map Local**　不干预登录、银行及支付链路

  `^https?:\/\/creditcardapp\.bankcomm\.(com|cn)\/mappweb_interface\/common\/(qryPopAds|qryLaunchAds)\.do data-type=t…`　编号 78a413b26cd4
- **联通 · Map Local**　不能用广告空响应替代账户、初始化、搜索或分类数据

  `^https?:\/\/m\.client\.10010\.com\/mobileService\/(activity|customer)\/(accountListData|get_client_adv|get_startad…`　编号 1112dab8a746
- **其他 · Script**　保留普通推荐、访问记录、订单、结算与搜索功能

  `朴朴超市 = type=http-response, pattern=^https:\/\/j1\.pupuapi\.com\/client\/order\/orders\/list\/v4, script-path=https…`　编号 c7a959b723a4
- **其他 · Script**　保留普通推荐、访问记录、订单、结算与搜索功能

  `朴朴超市 = type=http-response, pattern=^https:\/\/j1\.pupuapi\.com\/client\/order_settlement\/detail, script-path=http…`　编号 6a2b8413bc85
- **其他 · Script**　保留普通推荐、访问记录、订单、结算与搜索功能

  `朴朴超市 = type=http-response, pattern=^https:\/\/j1\.pupuapi\.com\/client\/search\/hot_keywords\/v3, script-path=http…`　编号 9d7d645704a3
- **其他 · Script**　保留普通推荐、访问记录、订单、结算与搜索功能

  `朴朴超市 = type=http-response, pattern=^https:\/\/j1\.pupuapi\.com\/client\/search\/hub\/search_box\/products\/v6, scr…`　编号 b29c98d9b2b9
- **其他 · URL Rewrite**　不接受跨主机通配或混合正常配置的整组拒绝

  `^https?:\/\/((25[0-5]|2[0-4]\d|1\d{2}|[1-9]?\d)\.){3}(25[0-5]|2[0-4]\d|1\d{2}|[1-9]?\d)\/music\/common\/upload\/t_…`　编号 fec81733830b
- **其他 · URL Rewrite**　不接受跨主机通配或混合正常配置的整组拒绝

  `^https?:\/\/.+?\/music\/common\/upload\/t_splash_info\/ - reject`　编号 e5a411d97e7a
- **其他 · URL Rewrite**　不接受跨主机通配或混合正常配置的整组拒绝

  `^https?:\/\/mapi\.dianping\.com\/mapi\/operating\/(?>indexopsmodules|loadsplashconfig) - reject`　编号 0f76ac9a6bbf
- **其他 · URL Rewrite**　不接受跨主机通配或混合正常配置的整组拒绝

  `^https?:\/\/r\.inews\.qq\.com\/(getBannerAds|getNewsRemoteConfig|getSplash|searchHotCatList|upLoadLoc) - reject`　编号 7d721c41217f
- **其他 · URL Rewrite**　不接受跨主机通配或混合正常配置的整组拒绝

  `https?:\/\/helper\.2bulu\.com\/(greenPea\/queryTasks|proSpecial\/allData|saveSplashFrequencyStatistics|getPopInfo|…`　编号 eb632cdc857f

</details>

<details>
<summary>保留观察（44 项）</summary>

- **其他 · DOMAIN-SUFFIX**　启动资源并不必然是广告，暂不阻断

  `DOMAIN-SUFFIX,startup.oupeng.com,REJECT`　编号 941cd4fb77ed
- **其他 · Map Local**　启动资源并不必然是广告，暂不阻断

  `^https:\/\/gateway\.benewtech\.cn\/resources-app\/app\/startup\/prepage data-type=text data="{}" header="Content-T…`　编号 88bd833c5d33
- **其他 · Map Local**　当前未解密该接口主机，缺少实机证据，保留观察

  `^https:\/\/qiye\.gaoding\.com\/api\/v3\/oc\/v2\/delivery-pits\/ios-splash\/ data-type=text data="{}" header="Conte…`　编号 68a36292bd82
- **其他 · Map Local**　当前未解密该接口主机，缺少实机证据，保留观察

  `^https?:\/\/4gimg\.map\.qq\.com\/mwaSplash\/ data-type=text data=" "`　编号 d27425a8ffdb
- **其他 · Map Local**　当前未解密该接口主机，缺少实机证据，保留观察

  `^https?:\/\/api\.fengshows\.com\/api\/launchAD data-type=tiny-gif`　编号 beef0398a47f
- **其他 · Map Local**　当前未解密该接口主机，缺少实机证据，保留观察

  `^https?:\/\/api\.mcd\.cn\/bff\/portal\/home\/splash data-type=text data=" "`　编号 ecaa401558fc
- **其他 · Map Local**　有金融或登录业务风险，保持观察

  `^https?:\/\/api\.touker\.com\/v2\/IAdvertisementAPI\.queryStartAdvertisement data-type=text data=" "`　编号 65a870e1d1a6
- **其他 · Map Local**　当前未解密该接口主机，缺少实机证据，保留观察

  `^https?:\/\/homefront\.qunar\.com\/front\/splash\/ad data-type=text data="{}" header="Content-Type:application/jso…`　编号 9848a2292a3f
- **其他 · Map Local**　返利图片路径多条重叠，暂不扩大素材域名解密

  `^https?:\/\/l[0-9]{1}\.51fanli\.net\/app\/images\/splash\/2022\/0[4-9]{1}\/.*.jpg data-type=text data=" "`　编号 010737982af6
- **其他 · Map Local**　返利图片路径多条重叠，暂不扩大素材域名解密

  `^https?:\/\/l[0-9]{1}\.51fanli\.net\/app\/images\/splash\/2022\/1[0-2]{1}\/.*.jpg data-type=text data=" "`　编号 f1731a72e907
- **其他 · Map Local**　返利图片路径多条重叠，暂不扩大素材域名解密

  `^https?:\/\/l[0-9]{1}\.51fanli\.net\/app\/images\/splash\/202\d{1}\/\d{2}\/.*.jpg data-type=text data=" "`　编号 6e17b3633613
- **其他 · Map Local**　当前未解密该接口主机，缺少实机证据，保留观察

  `^https?:\/\/m\.tuniu\.com\/api\/operation\/splash\/ data-type=text data=" "`　编号 c0ee357f6097
- **其他 · Map Local**　当前未解密该接口主机，缺少实机证据，保留观察

  `^https?:\/\/mall\.meituan\.com\/api\/c\/homepage\/splash data-type=text data="{}" header="Content-Type:application…`　编号 a9fd2c814992
- **其他 · Map Local**　当前未解密该接口主机，缺少实机证据，保留观察

  `^https?:\/\/pic\.edaijia\.cn\/adsplash\/ data-type=text data=" "`　编号 cad4e8a96845
- **其他 · Map Local**　当前未解密该接口主机，缺少实机证据，保留观察

  `^https?:\/\/portal-xunyou\.qingcdn\.com\/api\/v\d\/ios\/configs\/(?>splash_ad|ad_urls) data-type=text data=" "`　编号 acaa9c399cf3
- **京东相关 · Map Local**　当前未解密该接口主机，缺少实机证据，保留观察

  `^https?:\/\/router-app-api\.jdcloud\.com\/v\d\/board\/routerAppSplash data-type=text data=" "`　编号 ed6a1fdaf8e7
- **其他 · Map Local**　有金融或登录业务风险，保持观察

  `^https?:\/\/static.xyzq.cn\/image\/splash\/opera3.*.jpg data-type=text data=" "`　编号 842dc654c9d5
- **其他 · Map Local**　当前未解密该接口主机，缺少实机证据，保留观察

  `^https?:\/\/wcprd\.hilton\.com\.cn\/app-middleware\/graphql\?type=splashAd data-type=text data=" "`　编号 b07eb9b0b62d
- **其他 · Map Local**　启动资源并不必然是广告，暂不阻断

  `^https?:\/\/www\.ahzs10000\.com\/palmhall\/client\/base\/newVerson_getStartUp\.action data-type=text data=" "`　编号 d87428d71785
- **其他 · Map Local**　当前未解密该接口主机，缺少实机证据，保留观察

  `^https?:\/\/xyst\.yuanfudao\.com\/iphone\/splashesV\d data-type=text data=" "`　编号 cf953812696c
- **其他 · Script**　需审查实际响应和脚本范围，不直接替换配置或播放数据

  `http-response ^https?:\/\/lcen\.xiaote\.net\/api\/graphql screenSplashAd fmz200`　编号 f384aad81343
- **其他 · Script**　需审查实际响应和脚本范围，不直接替换配置或播放数据

  `http-response-jq ^https?:\/\/p\.kuaidi100\.com\/mobile\/mobileapi\.do$ 'delpaths([["adsplash"]])'`　编号 ea0bb0924bfb
- **其他 · Script**　需审查实际响应和脚本范围，不直接替换配置或播放数据

  `优酷开屏广告 = type=http-response, pattern=^https?:\/\/un-acs\.youku\.com\/gw\/mtop\.youku\.play\.ups\.appinfo\.get, scr…`　编号 4edacb6525cc
- **其他 · Script**　需审查实际响应和脚本范围，不直接替换配置或播放数据

  `小红书开屏广告 = type=http-response, pattern=^https?:\/\/edith\.(xiaohongshu|rnote)\.com\/api\/sns\/v\d+\/system_service\…`　编号 d12e7e65ab3e
- **其他 · Script**　需审查实际响应和脚本范围，不直接替换配置或播放数据

  `小红书开屏广告 = type=http-response, pattern=^https?:\/\/edith\.(xiaohongshu|rnote)\.com\/api\/sns\/v\d+\/system_service\…`　编号 b687de61462a
- **其他 · Script**　需审查实际响应和脚本范围，不直接替换配置或播放数据

  `朴朴超市 = type=http-response, pattern=^https:\/\/j1\.pupuapi\.com\/client\/app_resource\/resource_preload\/list_h5_re…`　编号 3948f6b26e90
- **其他 · Script**　需审查实际响应和脚本范围，不直接替换配置或播放数据

  `朴朴超市 = type=http-response, pattern=^https:\/\/j1\.pupuapi\.com\/client\/marketing\/advertisement\/v1, script-path=…`　编号 6ef07101fc84
- **其他 · Script**　需审查实际响应和脚本范围，不直接替换配置或播放数据

  `爱奇艺开屏广告,播放广告 = type=http-response, pattern=^https?:\/\/(kjp|t7z)\.cupid\.iqiyi\.com\/mixer\?, script-path=https://…`　编号 9b0c3e4b01b7
- **其他 · Script**　需审查实际响应和脚本范围，不直接替换配置或播放数据

  `粉笔开屏广告 = type=http-response, pattern=^https?:\/\/tiku\.fenbi\.com\/activity\/app\/launcher\?, script-path=https://…`　编号 dd13f1044ae6
- **其他 · Script**　需审查实际响应和脚本范围，不直接替换配置或播放数据

  `贴吧json = type=http-response, pattern=^http(s:\/\/tiebac|:\/\/c\.tieba)\.baidu\.com\/(c\/(s\/sync|f\/(ad\/getSplash…`　编号 46141a9a7a82
- **其他 · URL Rewrite**　当前未解密该接口主机，缺少实机证据，保留观察

  `^https?://magev6.if.qidian.com/argus/api/v4/client/getsplashscreen? - reject`　编号 549220b0cd75
- **其他 · URL Rewrite**　当前未解密该接口主机，缺少实机证据，保留观察

  `^https?:\/\/api\.(pinduoduo|yangkeduo)\.com\/api\/cappuccino\/splash - reject`　编号 1fac17e173ae
- **其他 · URL Rewrite**　当前未解密该接口主机，缺少实机证据，保留观察

  `^https?:\/\/api\.internetofcity\.cn\/api\/resource\/anon\/popups\/(getSplashList|getList) - reject`　编号 071f5fb7955d
- **其他 · URL Rewrite**　当前未解密该接口主机，缺少实机证据，保留观察

  `^https?:\/\/client\.qunar\.com\/pitcher-proxy\?qrt=p_splashAd - reject`　编号 63064e2abe45
- **其他 · URL Rewrite**　当前未解密该接口主机，缺少实机证据，保留观察

  `^https?:\/\/cloud\.189\.cn\/include\/splash\/ - reject`　编号 a08e7cb7f47c
- **当当 · URL Rewrite**　当当阅读启动页候选，缺少广告专用响应证据，不新增解密

  `^https?:\/\/e\.dangdang\.com\/.+?getDeviceStartPage - reject`　编号 7377c7e46cc9
- **当当 · URL Rewrite**　当当阅读启动页候选，缺少广告专用响应证据，不新增解密

  `^https?:\/\/e\.dangdang\.com\/media\/api.+\?action=getDeviceStartPage - reject`　编号 77b9dc30f0e5
- **其他 · URL Rewrite**　当前未解密该接口主机，缺少实机证据，保留观察

  `^https?:\/\/mage\.if\.qidian\.com\/argus\/api\/v\d\/client\/getsplashscreen - reject`　编号 f30ecea004d8
- **其他 · URL Rewrite**　当前未解密该接口主机，缺少实机证据，保留观察

  `^https?:\/\/qt\.qq\.com\/lua\/mengyou\/get_splash_screen_info - reject`　编号 e1dd42b2d3ab
- **其他 · URL Rewrite**　有金融或登录业务风险，保持观察

  `^https?:\/\/sso\.ifanr\.com\/jiong\/IOS\/appso\/splash\/ - reject`　编号 4a0b7147aa79
- **其他 · URL Rewrite**　启动资源并不必然是广告，暂不阻断

  `^https?:\/\/wanciwangdata\.oss-cn-beijing\.aliyuncs\.com\/startup\/resource\/content.+ - reject`　编号 edeb5b2fde43
- **其他 · URL Rewrite**　当前未解密该接口主机，缺少实机证据，保留观察

  `^https?:\/\/y\.gtimg\.cn\/music\/common\/upload\/t_splash_info\/ - reject`　编号 ed793e04e99c
- **其他 · URL Rewrite**　当前未解密该接口主机，缺少实机证据，保留观察

  `^https?:\/\/zone\.guiderank-app\.com\/guiderank-web\/app\/ad\/listLaunchADByCity\.do - reject`　编号 2ba4f9f4c4a5
- **其他 · Script**　需审查实际响应和脚本范围，不直接替换配置或播放数据

  `贴吧json = type=http-response,pattern=^https?:\/\/(tiebac|c\.tieba)\.baidu\.com\/(c\/(s\/sync|f\/(ad\/getSplashAd|fr…`　编号 6e3061129e58

</details>

## 观察项按场景初筛

每条记录按关键词归入一个主类。不同来源可能重复，命中页面名不代表含广告。分类只用于审核，不会自动放行。
完整 JSON 的 placement 字段可按下列名称筛选。开屏统计排除仅脚本地址命中并补充部分启动接口。

- 用途待核实　3372 条
- 广告相关，位置不明　407 条
- 统计或追踪　140 条
- 信息流或推荐　102 条
- 开屏　53 条
- 横幅或轮播　51 条
- 广告 SDK 或联盟　45 条
- 弹窗或插屏　33 条
- 非广告功能或敏感操作　14 条
- 复合规则或配置　10 条
- 评论区　7 条
- 悬浮窗　3 条
- 搜索或话题　2 条

## 观察项按类型统计

- DOMAIN-SUFFIX　2179 项
- Map Local　773 项
- URL Rewrite　503 项
- Script　324 项
- DOMAIN　292 项
- DOMAIN-KEYWORD　101 项
- AND　38 项
- URL-REGEX　16 项
- MITM　4 项
- Script body　4 项
- Other　3 项
- USER-AGENT　1 项
- RULE-SET　1 项

<details>
<summary>直接采用（3 条上游记录）</summary>

- **酷狗 · DOMAIN**　酷狗广告素材，仅精确主机

  `DOMAIN,adsfile.bssdlbig.kugou.com,REJECT`　编号 f809562f3aa8
- **其他 · DOMAIN**　OPPO 广告文件，仅精确主机

  `DOMAIN,adsfs.oppomobile.com,REJECT`　编号 e96b766d7e81
- **酷我 · DOMAIN**　酷我移动广告，仅精确主机

  `DOMAIN,mobilead.kuwo.cn,REJECT`　编号 c6b4fc2bf02b

</details>

<details>
<summary>缩小范围后采用（19 条上游记录）</summary>

- **酷狗 · DOMAIN-KEYWORD**　酷狗开屏素材，仅拦主机，不按关键词拦截

  `DOMAIN-KEYWORD,splashimgbssdl.yun.kugou.com,REJECT`　编号 729a0a3011df
- **微博 · DOMAIN-SUFFIX**　微博启动时的广告候选，仅拦截精确主机，不扩展至子域

  `DOMAIN-SUFFIX,sdkapp.uve.weibo.com,REJECT`　编号 bd08bbb84bff
- **腾讯视频 · DOMAIN-SUFFIX**　腾讯视频开屏素材，仅拦主机，不扩展子域

  `DOMAIN-SUFFIX,splashqqlive.gtimg.com,REJECT`　编号 146adb1bc3c2
- **微博 · DOMAIN-SUFFIX**　微博启动时的广告候选，仅拦截精确主机，不扩展至子域

  `DOMAIN-SUFFIX,wbapp.uve.weibo.com,REJECT`　编号 a793fec36a20
- **淘宝系 · Map Local**　一淘查询只匹配明确的 tao_splash 参数值

  `^https:\/\/acs\.m\.taobao\.com\/gw\/mtop\.etao\.noah\.query\/.+tao_splash data-type=text data="{}" header="Content…`　编号 2e871e9e9b37
- **淘宝系 · Map Local**　电影广告仅处理广告查询和加载横幅

  `^https:\/\/acs\.m\.taobao\.com\/gw\/mtop\.film\.mtopadvertiseapi\.queryadvertise data-type=text data="{}" header="…`　编号 7391d2658454
- **淘宝系 · Map Local**　菜鸟限定三个广告方法，保留包裹和订单查询

  `^https:\/\/guide-acs\.m\.taobao\.com\/gw\/mtop\.cainiao\.adx\.flyad\.getad data-type=text data="{}" header="Conten…`　编号 736a2ebc3707
- **淘宝系 · Map Local**　一淘查询只匹配明确的 tao_splash 参数值

  `^https?:\/\/acs\.m\.taobao\.com\/gw\/mtop\.etao\.noah\.query\/.+tao_splash data-type=text data="{}" header="Conten…`　编号 907e5b66ac59
- **淘宝系 · Map Local**　电影广告仅处理广告查询和加载横幅

  `^https?:\/\/acs\.m\.taobao\.com\/gw\/mtop\.film\.mtopadvertiseapi\.queryadvertise data-type=text data="{}" header=…`　编号 617559b825f6
- **B站 · Script**　B站竖屏仅清理三种明确广告卡，不删除课程、图片和商品字段

  `http-response-jq ^https:\/\/app\.bilibili\.com\/x\/v2\/feed\/index\/story\? 'if .data.items then .data.items |= ma…`　编号 82bfb1df3500
- **微博 · Script**　仅限 api.weibo.cn，按明确广告字段过滤微博评论、搜索及超话列表，保留正常内容

  `微博评论区广告 = type=http-response, pattern=^https?:\/\/m?api\.weibo\.c(n|om)\/2\/comments\/mix_comments\?, script-path=…`　编号 77264a0de640
- **微博 · Script**　仅限 api.weibo.cn，按明确广告字段过滤微博评论、搜索及超话列表，保留正常内容

  `微博评论区广告 = type=http-response, pattern=^https?:\/\/m?api\.weibo\.c(n|om)\/2\/statuses\/(container_detail_comment|co…`　编号 01b042997575
- **微博 · Script**　仅限 api.weibo.cn，按明确广告字段过滤微博评论、搜索及超话列表，保留正常内容

  `微博话题页面广告 = type=http-response, pattern=^https?:\/\/m?api\.weibo\.c(n|om)\/2\/searchall\?, script-path=https://raw.…`　编号 2060e204a150
- **微博 · Script**　仅限 api.weibo.cn，按明确广告字段过滤微博评论、搜索及超话列表，保留正常内容

  `微博超话tab页净化 = type=http-response, pattern=^https?:\/\/m?api\.weibo\.c(n|om)\/2\/statuses\/container_timeline_topic\…`　编号 b8b9d6476086
- **微博 · Script**　仅限 api.weibo.cn，按明确广告字段过滤微博评论、搜索及超话列表，保留正常内容

  `微博超话页面广告 = type=http-response, pattern=^https?:\/\/m?api\.weibo\.c(n|om)\/2\/statuses\/container_timeline_topicpag…`　编号 1794191f9641
- **淘宝系 · Script**　菜鸟限定三个广告方法，保留包裹和订单查询

  `阿里巴巴广告 = type=http-response, pattern=^https:\/\/guide-acs\.m\.taobao\.com\/gw\/mtop\.cainiao\.guoguo\.nbnetflow\.a…`　编号 2ea5e4f7211e
- **淘宝系 · URL Rewrite**　一淘查询只匹配明确的 tao_splash 参数值

  `^https?:\/\/acs\.m\.taobao\.com\/gw\/mtop\.etao\.noah\.query\/.+tao_splash - reject`　编号 b43eae669f22
- **淘宝系 · URL Rewrite**　电影广告仅处理广告查询和加载横幅

  `^https?:\/\/acs\.m\.taobao\.com\/gw\/mtop\.film\.mtopadvertiseapi\.(queryadvertise|queryloadingbanner)\/ - reject`　编号 45279460fef9
- **淘宝系 · URL Rewrite**　菜鸟限定三个广告方法，保留包裹和订单查询

  `^https?:\/\/guide-acs\.m\.taobao\.com\/gw\/mtop\.cainiao\.guoguo\.nbnetflow\.ads - reject`　编号 b7cd1c574b84

</details>

<details>
<summary>已有对应处理（22 条上游记录）</summary>

- **闲鱼 · Map Local**　闲鱼已处理已知 1.0 和 2.0 开屏响应，未知版本不强制替换

  `^https:\/\/acs\.m\.goofish\.com\/gw\/mtop\.taobao\.idlecommerce\.splash\.ads data-type=text data="{}" header="Cont…`　编号 622b91b84df7
- **淘宝系 · Map Local**　现有广告接口规则直接返回空对象

  `^https:\/\/acs\.m\.taobao\.com\/gw\/mtop\.alibaba\.advertisementservice\.getadv data-type=text data="{}" header="C…`　编号 1d3516f4e85f
- **京东相关 · Map Local**　京东两个广告域名均已拦截

  `^https?:\/\/(bdsp-x|dsp-x)\.jd\.com\/adx\/ data-type=text data=" "`　编号 04069ff31294
- **淘宝系 · Map Local**　现有广告接口规则直接返回空对象

  `^https?:\/\/acs\.m\.taobao\.com\/gw\/mtop\.alibaba\.advertisementservice\.getadv data-type=text data="{}" header="…`　编号 13fd15400239
- **豆瓣 · Map Local**　豆瓣 common_ads 已单独处理

  `^https?:\/\/api\.douban\.com\/b.*\/common_ads\?.* data-type=text data="{}" header="Content-Type:application/json"`　编号 7869c3c26d01
- **豆瓣 · Map Local**　豆瓣 app_ads 已单独处理

  `^https?:\/\/api\.douban\.com\/v\d\/app_ads\/ data-type=text data="{}" header="Content-Type:application/json"`　编号 74701097a633
- **京东相关 · Map Local**　京东启动响应已由本地脚本筛选广告，保留正常字段

  `^https?:\/\/api\.m\.jd\.com\/client\.action\?functionId=start data-type=tiny-gif`　编号 029c9e3601a3
- **高德 · Map Local**　高德 m5 启动广告已处理

  `^https?:\/\/m5\.amap\.com\/ws\/shield\/dsp\/app\/startup\/init\? data-type=text data="{}" header="Content-Type:app…`　编号 7873d0fd89fd
- **联通 · Map Local**　联通两个开屏入口已处理，保留账户信息

  `^https?:\/\/m\.client\.10010\.com\/uniAdmsInterface\/(getHomePageAd|getWelcomeAd) data-type=tiny-gif`　编号 9b596fdc74f6
- **微店 · Map Local**　微店开屏已有指定路径拦截

  `^https?:\/\/thor\.weidian\.com\/ares\/home\.splash data-type=text data=" "`　编号 91d842207f63
- **住这儿 · Map Local**　住这儿广告列表已处理

  `^https?:\/\/z\.onewo\.com\/passer\/api\/ads\/v1\/8\/list data-type=text data=" "`　编号 6181bd92e064
- **微信 · Script**　公众号文章广告请求已单独拦截

  `http-response ^https?:\/\/mp\.weixin\.qq\.com\/mp\/getappmsgad advertisement fmz200`　编号 e1631859fdb5
- **B站 · Script**　B站开屏已有四个独立路径的空响应脚本

  `http-response-jq ^https:\/\/app\.bilibili\.com\/x\/v2\/splash\/(list|show|event\/list2)\? '.data |= with_entries(i…`　编号 b16cec82415b
- **其他 · Script**　淘宝活动弹层已使用固定提交的脚本

  `myBlockAds = type=http-response, pattern=^https:\/\/poplayer\.template\.alibaba\.com\/\w+\.json, script-path=https…`　编号 d5189a9f1225
- **闲鱼 · Script**　闲鱼首页及同城按广告标记处理

  `商品信息流广告 = type=http-response, pattern=^https:\/\/(g-)?acs\.m\.goofish\.com\/gw\/mtop\.taobao\.idlehome\.home\.next…`　编号 4062068c7a3b
- **闲鱼 · Script**　闲鱼首页及同城按广告标记处理

  `定位地区页面的信息流广告 = type=http-response, pattern=^https:\/\/(g-)?acs\.m\.goofish\.com\/gw\/mtop\.taobao\.idle\.local\.ho…`　编号 662646577f67
- **闲鱼 · Script**　闲鱼搜索已有明确广告卡片过滤

  `搜索结果信息流广告 = type=http-response, pattern=^https:\/\/g-acs\.m\.goofish\.com\/gw\/mtop\.taobao\.idlemtopsearch\.searc…`　编号 da973f4a3489
- **淘宝系 · Script**　淘宝启动接口已使用固定提交的脚本

  `淘宝 = type=http-response, pattern=^https?:\/\/guide-acs\.m\.taobao\.com\/gw\/mtop\.taobao\.(cloudvideo\.video\.quer…`　编号 78ad9171cb04
- **其他 · Script**　淘宝活动弹层已使用固定提交的脚本

  `淘宝 = type=http-response, pattern=^https?:\/\/poplayer\.template\.alibaba\.com\/\w+\.json, script-path=https://raw.…`　编号 77b94bf63ada
- **其他 · Script**　百度地图已有指定广告请求拦截

  `百度地图广告 = type=http-response, pattern=^https?:\/\/newclient\.map\.baidu\.com\/client\/phpui2\/\?qt=ads, script-path…`　编号 c8a762feb918
- **淘宝系 · Script**　淘宝启动接口已使用固定提交的脚本

  `阿里巴巴广告 = type=http-response, pattern=^https:\/\/guide-acs\.m\.taobao\.com\/gw\/mtop\.taobao\.(cloudvideo\.video\.q…`　编号 76b741f7dbd5
- **美图 · URL Rewrite**　美图开屏已有指定路径拦截

  `^https?:\/\/mea\.meitudata\.com\/kaiping - reject`　编号 946d9d7e8e05

</details>

<details>
<summary>不采用（118 条上游记录）</summary>

- **其他 · DOMAIN**　保留 YouTube Premium 原有行为

  `DOMAIN,ads.youtube.com,REJECT`　编号 265c1ea34816
- **其他 · DOMAIN**　保留 Apple 服务原有网络策略，不扩大 Apple 域名拦截

  `DOMAIN,advertising.apple.com,REJECT`　编号 963920309ea7
- **其他 · DOMAIN**　保留 Apple 服务原有网络策略，不扩大 Apple 域名拦截

  `DOMAIN,api-adservices.apple.com,REJECT`　编号 e0fce0bd9f20
- **B站 · DOMAIN**　整段拦截可能影响正常 API 或初始化

  `DOMAIN,api.biliapi.com,REJECT`　编号 a53b1e71e3d9
- **B站 · DOMAIN**　整段拦截可能影响正常 API 或初始化

  `DOMAIN,api.biliapi.net,REJECT`　编号 ca7fd4935744
- **高德 · DOMAIN**　整段拦截可能影响正常 API 或初始化

  `DOMAIN,apiinit.amap.com,REJECT`　编号 f6f1fa968596
- **B站 · DOMAIN**　整段拦截可能影响正常 API 或初始化

  `DOMAIN,app.biliapi.com,REJECT`　编号 b9021f08e2cd
- **B站 · DOMAIN**　整段拦截可能影响正常 API 或初始化

  `DOMAIN,app.biliapi.net,REJECT`　编号 6680af9c7c26
- **其他 · DOMAIN**　保留 Apple 服务原有网络策略，不扩大 Apple 域名拦截

  `DOMAIN,banners.itunes.apple.com,REJECT`　编号 ec6f7e092252
- **京东相关 · DOMAIN**　不整域拦截正常解析服务

  `DOMAIN,dns.jd.com,REJECT`　编号 fa092fb31d48
- **网易相关 · DOMAIN**　不整域拦截正常解析服务

  `DOMAIN,httpdns-sdk.n.netease.com,REJECT`　编号 12fd3054cd77
- **其他 · DOMAIN**　不整域拦截正常解析服务

  `DOMAIN,httpdns.alicdn.com,REJECT`　编号 d3dda6ea6998
- **其他 · DOMAIN**　不整域拦截正常解析服务

  `DOMAIN,httpdns.baidubce.com,REJECT`　编号 4ebc056b7740
- **其他 · DOMAIN**　不整域拦截正常解析服务

  `DOMAIN,httpdns.calorietech.com,REJECT`　编号 c276937a317a
- **网易相关 · DOMAIN**　不整域拦截正常解析服务

  `DOMAIN,httpdns.music.163.com,REJECT`　编号 37706f8577fe
- **网易相关 · DOMAIN**　不整域拦截正常解析服务

  `DOMAIN,httpdns.n.netease.com,REJECT`　编号 e02af4b9564e
- **其他 · DOMAIN**　不整域拦截正常解析服务

  `DOMAIN,httpdns.yunxindns.com,REJECT`　编号 13b20cc447ff
- **其他 · DOMAIN**　保留 Apple 服务原有网络策略，不扩大 Apple 域名拦截

  `DOMAIN,iad.apple.com,REJECT`　编号 885b71e3ba5a
- **其他 · DOMAIN**　保留 Apple 服务原有网络策略，不扩大 Apple 域名拦截

  `DOMAIN,iadcontent.apple.com,REJECT`　编号 510a1ace7ace
- **其他 · DOMAIN**　保留 Apple 服务原有网络策略，不扩大 Apple 域名拦截

  `DOMAIN,iadmoo.apple.com,REJECT`　编号 b42e27e1a0aa
- **其他 · DOMAIN**　保留 Apple 服务原有网络策略，不扩大 Apple 域名拦截

  `DOMAIN,iadworkbench.apple.com,REJECT`　编号 27d684f79600
- **其他 · DOMAIN**　保留 Apple 服务原有网络策略，不扩大 Apple 域名拦截

  `DOMAIN,launch.apple.com,REJECT`　编号 e132963c89ca
- **其他 · DOMAIN**　保留 Apple 服务原有网络策略，不扩大 Apple 域名拦截

  `DOMAIN,metrics.apple.com,REJECT`　编号 617f95a3cdaa
- **其他 · DOMAIN**　保留安全浏览与微信安全提示

  `DOMAIN,proxy.safebrowsing.apple,REJECT`　编号 6c56b053922c
- **其他 · DOMAIN**　保留 Apple 服务原有网络策略，不扩大 Apple 域名拦截

  `DOMAIN,qwapi.apple.com,REJECT`　编号 ce469826ead1
- **其他 · DOMAIN**　保留安全浏览与微信安全提示

  `DOMAIN,safebrowsing.g.applimg.com,REJECT`　编号 964cd2fcf4ee
- **其他 · DOMAIN**　保留安全浏览与微信安全提示

  `DOMAIN,safebrowsing.googleapis.com,REJECT`　编号 10e5c4023f51
- **其他 · DOMAIN**　保留安全浏览与微信安全提示

  `DOMAIN,safebrowsing.urlsec.qq.com,REJECT`　编号 b51e0700e9a5
- **其他 · DOMAIN**　保留 Apple 服务原有网络策略，不扩大 Apple 域名拦截

  `DOMAIN,securemetrics.apple.com,REJECT`　编号 4d8a952ad20a
- **其他 · DOMAIN**　保留安全浏览与微信安全提示

  `DOMAIN,token.safebrowsing.apple,REJECT`　编号 b2ef2d6f6ded
- **高德 · DOMAIN-KEYWORD**　整段拦截可能影响正常 API 或初始化

  `DOMAIN-KEYWORD,apiinit.amap.com,REJECT`　编号 e230c646f9cc
- **其他 · DOMAIN-KEYWORD**　不干预登录、银行及支付链路

  `DOMAIN-KEYWORD,login.push.51y5.net,REJECT`　编号 02679c3177f4
- **其他 · DOMAIN-SUFFIX**　保留 Apple 服务原有网络策略，不扩大 Apple 域名拦截

  `DOMAIN-SUFFIX,advp.apple.com,REJECT`　编号 f9871e2e248f
- **其他 · DOMAIN-SUFFIX**　保留 Apple 服务原有网络策略，不扩大 Apple 域名拦截

  `DOMAIN-SUFFIX,iadsdk.apple.com,REJECT`　编号 d30a76436655
- **京东相关 · DOMAIN-SUFFIX**　整段拦截可能影响正常 API 或初始化

  `DOMAIN-SUFFIX,mapi.m.jd.com,REJECT`　编号 5fb23d7ef861
- **其他 · DOMAIN-SUFFIX**　不干预登录、银行及支付链路

  `DOMAIN-SUFFIX,pay.mobile.sina.cn,REJECT`　编号 b1c0e50e072e
- **其他 · DOMAIN-SUFFIX**　保留安全浏览与微信安全提示

  `DOMAIN-SUFFIX,safebrowsing.apple,REJECT`　编号 65850dc247c9
- **其他 · DOMAIN-SUFFIX**　不干预浏览器安全、青少年设置与会员界面

  `DOMAIN-SUFFIX,security.browser.miui.com,REJECT`　编号 c73794992331
- **其他 · DOMAIN-SUFFIX**　不干预登录、银行及支付链路

  `DOMAIN-SUFFIX,ynuf.alipay.com,REJECT`　编号 56d2bbcd1b62
- **其他 · IP-CIDR**　缺少专用广告主机证据，不按固定 IP 或网段封锁

  `IP-CIDR,101.124.19.122/32,REJECT,no-resolve`　编号 db6c9b0a49bc
- **其他 · IP-CIDR**　缺少专用广告主机证据，不按固定 IP 或网段封锁

  `IP-CIDR,101.227.200.11/32,REJECT,no-resolve`　编号 13573d3d47dc
- **其他 · IP-CIDR**　缺少专用广告主机证据，不按固定 IP 或网段封锁

  `IP-CIDR,101.227.200.28/32,REJECT,no-resolve`　编号 46f3cfe39e38
- **其他 · IP-CIDR**　缺少专用广告主机证据，不按固定 IP 或网段封锁

  `IP-CIDR,101.227.97.240/32,REJECT,no-resolve`　编号 589937e27d7b
- **其他 · IP-CIDR**　缺少专用广告主机证据，不按固定 IP 或网段封锁

  `IP-CIDR,101.36.166.16/32,REJECT,no-resolve`　编号 728af79d1194
- **其他 · IP-CIDR**　缺少专用广告主机证据，不按固定 IP 或网段封锁

  `IP-CIDR,103.41.167.237/32,REJECT,no-resolve`　编号 fe044df7ae07
- **其他 · IP-CIDR**　缺少专用广告主机证据，不按固定 IP 或网段封锁

  `IP-CIDR,114.119.160.0/21,REJECT,no-resolve`　编号 6c8bd53f2b57
- **其他 · IP-CIDR**　缺少专用广告主机证据，不按固定 IP 或网段封锁

  `IP-CIDR,114.132.165.205/32,REJECT,no-resolve`　编号 39aaaf7ee568
- **其他 · IP-CIDR**　缺少专用广告主机证据，不按固定 IP 或网段封锁

  `IP-CIDR,115.236.121.195/32,REJECT,no-resolve`　编号 a5bece6cc59a
- **其他 · IP-CIDR**　缺少专用广告主机证据，不按固定 IP 或网段封锁

  `IP-CIDR,115.236.121.51/32,REJECT,no-resolve`　编号 c78b26bbdeb5
- **其他 · IP-CIDR**　缺少专用广告主机证据，不按固定 IP 或网段封锁

  `IP-CIDR,117.71.105.23/32,REJECT,no-resolve`　编号 85ac0b2a1d8e
- **其他 · IP-CIDR**　缺少专用广告主机证据，不按固定 IP 或网段封锁

  `IP-CIDR,117.92.229.188/32,REJECT,no-resolve`　编号 7e40209a8b57
- **其他 · IP-CIDR**　缺少专用广告主机证据，不按固定 IP 或网段封锁

  `IP-CIDR,118.89.204.198/32,REJECT,no-resolve`　编号 b44add81d2ca
- **其他 · IP-CIDR**　缺少专用广告主机证据，不按固定 IP 或网段封锁

  `IP-CIDR,120.222.240.171/32,REJECT,no-resolve`　编号 5df01e050b61
- **其他 · IP-CIDR**　缺少专用广告主机证据，不按固定 IP 或网段封锁

  `IP-CIDR,120.240.95.37/32,REJECT,no-resolve`　编号 bc4b3c6b6857
- **其他 · IP-CIDR**　缺少专用广告主机证据，不按固定 IP 或网段封锁

  `IP-CIDR,120.27.235.201/32,REJECT,no-resolve`　编号 0080f3d9556a
- **其他 · IP-CIDR**　缺少专用广告主机证据，不按固定 IP 或网段封锁

  `IP-CIDR,121.196.197.147/32,REJECT,no-resolve`　编号 3dc281c711e7
- **其他 · IP-CIDR**　缺少专用广告主机证据，不按固定 IP 或网段封锁

  `IP-CIDR,122.229.29.89/32,REJECT,no-resolve`　编号 31e55bede535
- **其他 · IP-CIDR**　缺少专用广告主机证据，不按固定 IP 或网段封锁

  `IP-CIDR,122.229.8.47/32,REJECT,no-resolve`　编号 1df7a7e4822f
- **其他 · IP-CIDR**　缺少专用广告主机证据，不按固定 IP 或网段封锁

  `IP-CIDR,124.192.153.42/32,REJECT,no-resolve`　编号 e1e5b0100ff3
- **其他 · IP-CIDR**　缺少专用广告主机证据，不按固定 IP 或网段封锁

  `IP-CIDR,180.76.76.200/32,REJECT,no-resolve`　编号 f54dc04bfacd
- **其他 · IP-CIDR**　缺少专用广告主机证据，不按固定 IP 或网段封锁

  `IP-CIDR,180.96.2.114/32,REJECT,no-resolve`　编号 8953e4992d59
- **其他 · IP-CIDR**　缺少专用广告主机证据，不按固定 IP 或网段封锁

  `IP-CIDR,203.107.1.1/24,REJECT,no-resolve`　编号 46144fce18b2
- **其他 · IP-CIDR**　缺少专用广告主机证据，不按固定 IP 或网段封锁

  `IP-CIDR,203.107.63.154/32,REJECT,no-resolve`　编号 f8918c2fa5ca
- **其他 · IP-CIDR**　缺少专用广告主机证据，不按固定 IP 或网段封锁

  `IP-CIDR,211.161.101.110/32,REJECT,no-resolve`　编号 4c55f4283876
- **其他 · IP-CIDR**　缺少专用广告主机证据，不按固定 IP 或网段封锁

  `IP-CIDR,218.94.207.205/32,REJECT,no-resolve`　编号 78165dfa330f
- **其他 · IP-CIDR**　缺少专用广告主机证据，不按固定 IP 或网段封锁

  `IP-CIDR,47.110.187.87/32,REJECT,no-resolve`　编号 8d8e977251a5
- **其他 · IP-CIDR**　缺少专用广告主机证据，不按固定 IP 或网段封锁

  `IP-CIDR,47.56.131.76/32,REJECT,no-resolve`　编号 2cd620dfc25c
- **其他 · IP-CIDR**　缺少专用广告主机证据，不按固定 IP 或网段封锁

  `IP-CIDR,47.97.215.55/32,REJECT,no-resolve`　编号 baaf7bb4c9bf
- **其他 · IP-CIDR**　缺少专用广告主机证据，不按固定 IP 或网段封锁

  `IP-CIDR,47.99.42.29/32,REJECT,no-resolve`　编号 7e861065b284
- **其他 · IP-CIDR**　缺少专用广告主机证据，不按固定 IP 或网段封锁

  `IP-CIDR,49.71.37.101/32,REJECT,no-resolve`　编号 18045217f559
- **其他 · IP-CIDR**　缺少专用广告主机证据，不按固定 IP 或网段封锁

  `IP-CIDR,59.111.239.61/32,REJECT,no-resolve`　编号 e0cc44aff5f7
- **其他 · IP-CIDR**　缺少专用广告主机证据，不按固定 IP 或网段封锁

  `IP-CIDR,59.111.239.62/32,REJECT,no-resolve`　编号 9b5c565bee2e
- **其他 · IP-CIDR6**　缺少专用广告主机证据，不按固定 IP 或网段封锁

  `IP-CIDR6,2402:4e00:1200:ed00:0:9089:6dac:96b6/128,REJECT,no-resolve`　编号 5cb0e737f692
- **其他 · IP-CIDR6**　缺少专用广告主机证据，不按固定 IP 或网段封锁

  `IP-CIDR6,2402:db40:5100:1011::5/128,REJECT,no-resolve`　编号 887efab12e77
- **B站 · Map Local**　保留青少年模式、认证、支付与会员权益

  `^https:\/\/grpc\.biliapi\.net\/bilibili\.app\.interface\.v1\.Teenagers\/ModeStatus$ data-type=base64 data="AAAAABM…`　编号 1f90826cddbc
- **小宇宙 · Map Local**　不能用广告空响应替代账户、初始化、搜索或分类数据

  `^https?:\/\/api\.xiaoyuzhoufm\.com\/v\d\/ai data-type=text data="{}" header="Content-Type:application/json"`　编号 431948ac3db6
- **小宇宙 · Map Local**　不能用广告空响应替代账户、初始化、搜索或分类数据

  `^https?:\/\/api\.xiaoyuzhoufm\.com\/v\d\/category data-type=text data="{}" header="Content-Type:application/json"`　编号 89adfc274d67
- **小宇宙 · Map Local**　不能用广告空响应替代账户、初始化、搜索或分类数据

  `^https?:\/\/api\.xiaoyuzhoufm\.com\/v\d\/search\/get data-type=text data="{}" header="Content-Type:application/jso…`　编号 2a4b257b0d71
- **其他 · Map Local**　不干预登录、银行及支付链路

  `^https?:\/\/appdmkj\.5idream\.net\/v2\/login\/message\/tip data-type=text data="{}" header="Content-Type:applicati…`　编号 16e9ffa621eb
- **其他 · Map Local**　不干预登录、银行及支付链路

  `^https?:\/\/creditcardapp\.bankcomm\.(com|cn)\/mappweb_interaction\/appInfo\/appNewestVersion data-type=text data=…`　编号 5a7a3ec34bc0
- **其他 · Map Local**　不干预登录、银行及支付链路

  `^https?:\/\/creditcardapp\.bankcomm\.(com|cn)\/mappweb_interface\/common\/(qryPopAds|qryLaunchAds)\.do data-type=t…`　编号 78a413b26cd4
- **联通 · Map Local**　不能用广告空响应替代账户、初始化、搜索或分类数据

  `^https?:\/\/m\.client\.10010\.com\/mobileService\/(activity|customer)\/(accountListData|get_client_adv|get_startad…`　编号 1112dab8a746
- **联通 · Map Local**　不能用广告空响应替代账户、初始化、搜索或分类数据

  `^https?:\/\/m\.client\.10010\.com\/mobileService\/customer\/getclientconfig\.htm data-type=text data="{}" header="…`　编号 81aa17f58e06
- **微信 · Script**　保留安全浏览与微信安全提示

  `UnblockURLinWeChat-解除微信链接限制 = type=http-response, pattern=^https\:\/\/(weixin110\.qq|security.wechat)\.com\/cgi-bi…`　编号 6bef5669f4d7
- **B站 · Script**　保留青少年模式、认证、支付与会员权益

  `http-response ^https:\/\/grpc\.biliapi\.net\/bilibili\.app\.(interface\.v1\.(Teenagers\/ModeStatus|Search\/Default…`　编号 d2b6412b7a91
- **闲鱼 · Script**　保留普通推荐、访问记录、订单、结算与搜索功能

  `http-response-jq ^https:\/\/acs\.m\.goofish\.com\/gw\/mtop\.taobao\.idle\.circle\.visited\/1\.0 '.data.visitedCirc…`　编号 ce2cc29debe0
- **闲鱼 · Script**　保留普通推荐、访问记录、订单、结算与搜索功能

  `http-response-jq ^https:\/\/acs\.m\.goofish\.com\/gw\/mtop\.taobao\.idle\.fun\.follow\.often\.visit '.data.section…`　编号 c404838026a0
- **闲鱼 · Script**　保留普通推荐、访问记录、订单、结算与搜索功能

  `http-response-jq ^https:\/\/acs\.m\.goofish\.com\/gw\/mtop\.taobao\.idle\.item\.recommend\.list\/ '.data.cardList …`　编号 1d2ac86a8387
- **闲鱼 · Script**　保留普通推荐、访问记录、订单、结算与搜索功能

  `http-response-jq ^https:\/\/acs\.m\.goofish\.com\/gw\/mtop\.taobao\.idle\.playboy\.recommend\/2\.0 '.data.recommen…`　编号 b99c15bd8959
- **闲鱼 · Script**　保留普通推荐、访问记录、订单、结算与搜索功能

  `http-response-jq ^https:\/\/acs\.m\.goofish\.com\/gw\/mtop\.taobao\.idle\.user\.strategy\.list\/ 'del(.data)'`　编号 82e8bf8bd125
- **B站 · Script**　保留青少年模式、认证、支付与会员权益

  `http-response-jq ^https:\/\/api\.bilibili\.com\/pgc\/view\/v2\/app\/season\? 'del(.data.payment)'`　编号 a6675a309f7a
- **B站 · Script**　保留青少年模式、认证、支付与会员权益

  `http-response-jq ^https:\/\/app\.bilibili\.com\/x\/v2\/account\/myinfo\? '.data.vip |= if . != null and .status ==…`　编号 3173e6b6d6d1
- **小宇宙 · Script**　保留普通推荐、访问记录、订单、结算与搜索功能

  `http-response-jq ^https?:\/\/api\.xiaoyuzhoufm\.com\/v1\/(related-episode|operation-resource)\/list '.data = []'`　编号 57a32f8a961f
- **其他 · Script**　不干预登录、银行及支付链路

  `mdb = type=http-response, pattern=^https?:\/\/creditcardapp\.bankcomm\.(com|cn)\/rcg\/index\.html\?callbackurl=rcg…`　编号 92207232b1a8
- **其他 · Script**　不干预浏览器安全、青少年设置与会员界面

  `soul_ads = type=http-response, pattern=^https?:\/\/api-account\.soulapp\.cn\/teenager\/config, script-path=https:/…`　编号 b45227f77841
- **其他 · Script**　保留 YouTube Premium 原有行为

  `youtube.request.init = type=http-request, pattern=^https?:\/\/[\w-]+\.googlevideo\.com\/initplayback.+&ack.*, scri…`　编号 748d8b055a8d
- **其他 · Script**　保留 YouTube Premium 原有行为

  `youtube.request.log_event = type=http-request, pattern=^https:\/\/youtubei\.googleapis\.com\/youtubei\/v1\/log_eve…`　编号 6a2711d0bcda
- **其他 · Script**　保留 YouTube Premium 原有行为

  `youtube.response = type=http-response, pattern=^https:\/\/youtubei\.googleapis\.com\/(youtubei\/v1\/(browse|next|p…`　编号 e75ffb2de0be
- **其他 · Script**　不干预浏览器安全、青少年设置与会员界面

  `优酷青少年模式弹窗 = type=http-response, pattern=^https?:\/\/acs\.youku\.com\/gw\/mtop\.youku\.huluwa\.dispatcher\.youthmod…`　编号 86888eca3206
- **其他 · Script**　保留普通推荐、访问记录、订单、结算与搜索功能

  `朴朴超市 = type=http-response, pattern=^https:\/\/j1\.pupuapi\.com\/client\/order\/orders\/list\/v4, script-path=https…`　编号 c7a959b723a4
- **其他 · Script**　保留普通推荐、访问记录、订单、结算与搜索功能

  `朴朴超市 = type=http-response, pattern=^https:\/\/j1\.pupuapi\.com\/client\/order_settlement\/detail, script-path=http…`　编号 6a2b8413bc85
- **其他 · Script**　保留普通推荐、访问记录、订单、结算与搜索功能

  `朴朴超市 = type=http-response, pattern=^https:\/\/j1\.pupuapi\.com\/client\/search\/hot_keywords\/v3, script-path=http…`　编号 9d7d645704a3
- **其他 · Script**　保留普通推荐、访问记录、订单、结算与搜索功能

  `朴朴超市 = type=http-response, pattern=^https:\/\/j1\.pupuapi\.com\/client\/search\/hub\/search_box\/products\/v6, scr…`　编号 b29c98d9b2b9
- **微博 · Script**　不干预浏览器安全、青少年设置与会员界面

  `解锁微博会员APP图标 = type=http-response, pattern=^https?:\/\/new\.vip\.weibo\.c(n|om)\/aj\/appicon\/list, script-path=htt…`　编号 37db705be700
- **微博 · Script**　不干预浏览器安全、青少年设置与会员界面

  `非会员设置tab皮肤 = type=http-response, pattern=^https?:\/\/new\.vip\.weibo\.c(n|om)\/littleskin\/preview, script-path=ht…`　编号 fdf433e5db53
- **其他 · URL Rewrite**　不接受跨主机通配或混合正常配置的整组拒绝

  `^https?:\/\/((25[0-5]|2[0-4]\d|1\d{2}|[1-9]?\d)\.){3}(25[0-5]|2[0-4]\d|1\d{2}|[1-9]?\d)\/music\/common\/upload\/t_…`　编号 fec81733830b
- **其他 · URL Rewrite**　不接受跨主机通配或混合正常配置的整组拒绝

  `^https?:\/\/.+?\/music\/common\/upload\/t_splash_info\/ - reject`　编号 e5a411d97e7a
- **当当 · URL Rewrite**　不能用广告空响应替代账户、初始化、搜索或分类数据

  `^https?:\/\/api\.dangdang\.com\/mapi\d\/mobile\/init - reject`　编号 04fefe7dda62
- **其他 · URL Rewrite**　不干预登录、银行及支付链路

  `^https?:\/\/creditcard\.bankcomm\.(com|cn)\/tfimg\/public00\/M00\/[a-zA-Z0-9]{2}\/[a-zA-Z0-9]{2}\/[a-zA-Z0-9-]{30}…`　编号 7fc4f58c5340
- **高德 · URL Rewrite**　整段拦截可能影响正常 API 或初始化

  `^https?:\/\/m5\.amap\.com\/ws\/valueadded\/ - reject`　编号 3988cf3bea0d
- **当当 · URL Rewrite**　不能用广告空响应替代账户、初始化、搜索或分类数据

  `^https?:\/\/mapi\.dangdang\.com\/index\.php\?action=init - reject`　编号 bd5ad903e748
- **其他 · URL Rewrite**　不接受跨主机通配或混合正常配置的整组拒绝

  `^https?:\/\/mapi\.dianping\.com\/mapi\/operating\/(?>indexopsmodules|loadsplashconfig) - reject`　编号 0f76ac9a6bbf
- **百度网盘 · URL Rewrite**　保留青少年模式、认证、支付与会员权益

  `^https?:\/\/pan\.baidu\.com\/api\/certuser\/get - reject`　编号 fd1802885c16
- **百度网盘 · URL Rewrite**　保留青少年模式、认证、支付与会员权益

  `^https?:\/\/pan\.baidu\.com\/component\/view\/(1510|1130)\?vip - reject`　编号 3a31c7f1f923
- **百度网盘 · URL Rewrite**　保留青少年模式、认证、支付与会员权益

  `^https?:\/\/pan\.baidu\.com\/pmall\/order\/privilege\/info - reject`　编号 587f00375a8f
- **其他 · URL Rewrite**　不接受跨主机通配或混合正常配置的整组拒绝

  `^https?:\/\/r\.inews\.qq\.com\/(getBannerAds|getNewsRemoteConfig|getSplash|searchHotCatList|upLoadLoc) - reject`　编号 7d721c41217f
- **其他 · URL Rewrite**　不接受跨主机通配或混合正常配置的整组拒绝

  `https?:\/\/helper\.2bulu\.com\/(greenPea\/queryTasks|proSpecial\/allData|saveSplashFrequencyStatistics|getPopInfo|…`　编号 eb632cdc857f
- **微博 · Script**　不干预浏览器安全、青少年设置与会员界面

  `^https://new.vip.weibo.cn/littleskin/preview url script-response-body https://raw.githubusercontent.com/ddgksf2013…`　编号 a6b7587a675a

</details>

## 常用应用

按主机或接口关键词估算，关联应用可能合并。

- **豆瓣**　已有对应处理 2

- **B站**　缩小范围后采用 1，已有对应处理 1，不采用 8，保留观察 30

- **京东相关**　已有对应处理 2，不采用 2，保留观察 24

- **闲鱼**　已有对应处理 4，不采用 5，保留观察 13

- **高德**　已有对应处理 1，不采用 3，保留观察 8

- **网易相关**　不采用 3，保留观察 26

- **联通**　已有对应处理 1，不采用 2，保留观察 1

- **住这儿**　已有对应处理 1

- **当当**　不采用 2，保留观察 6

- **航旅纵横**　保留观察 4

- **小宇宙**　不采用 4，保留观察 2

- **微信**　已有对应处理 1，不采用 1，保留观察 1

- **百度网盘**　不采用 3，保留观察 11

- **淘宝系**　缩小范围后采用 9，已有对应处理 4，保留观察 68

- **酷狗**　直接采用 1，缩小范围后采用 1，保留观察 47

- **腾讯视频**　缩小范围后采用 1

- **酷我**　直接采用 1，保留观察 29

- **微店**　已有对应处理 1

- **美图**　已有对应处理 1，保留观察 2

- **微博**　缩小范围后采用 7，不采用 3，保留观察 93

## 核查记录

[完整 JSON 清单](upstream-review.json) 中 pending 为未处理项，review_archive 为已分类记录，covered_endpoints 为域名已拦截的接口，changes 保留上游增删。复制编号前缀即可搜索。

上游内容改变或本地依据失效时重新评估。观察项持续比对，未自动启用脚本或 HTTPS 解密。

## 检查异常

请查看[状态报告](status.md)，失败来源沿用上次记录。
