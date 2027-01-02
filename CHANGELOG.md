# 广告屏蔽联网版｜实质更新记录

这里**只记录正式订阅文件 `Module.sgmodule` 的规则、脚本引用、MITM 或广告响应逻辑发生实际变化的时间**。每天自动检查但没有变更时不新增记录，也不刷新模块的时间标签。

自动规则同步一次发布全部通过过滤的精确广告域名或显式批准的后缀/接口规则；异常批量变化整批暂停核对。新增不代表经过手机端实测；静态校验通过也不等于能够屏蔽所有 App 广告。

<!-- EFFECTIVE_UPDATES_START -->

## 2027-01-02 09:41（北京时间）｜修正微博与 X 脚本版本号

- 按去除尾部空白后的脚本正文计算版本，并更新 5 条审核记录的本地依据。过滤逻辑、解密范围及分流保持原样。

## 2027-01-02 09:21（北京时间）｜微博评论区、搜索和超话广告过滤

- 仅对 api.weibo.cn 的 6 个 HTTPS 路径过滤带明确广告标记的列表项。保留未标记的热门内容、普通评论和分组，不增加解密域名。参考 fmz200/wool_scripts 的 Scripts/weibo/weibo_ads.js 接口和字段，自行实现过滤。仅经离线样例验证。

## 2027-01-01 15:51（北京时间）｜单独拦截 ads-api.x.com

- 仅新增 ads-api.x.com 精确拒绝规则，可能影响广告账户管理，尚未确认能减少评论区广告。保留 api.x.com 和 api.twitter.com 正常连接，网页只过滤首页，帖子详情和评论不改写。

## 2027-01-01 15:46（北京时间）｜恢复 X 客户端和评论区直通

- 撤回本轮 X 新增域名拦截和客户端 API 解密。仅处理 x.com、twitter.com 网页首页的 HomeTimeline 和 HomeLatestTimeline，帖子详情和评论不改写。

## 2027-01-01 15:42（北京时间）｜X 广告 API 候选域名及本机过滤计数

- 精确拒绝 ads-api.x.com，可能影响广告管理。因连续短连接撤回 api.twitter.com 解密，保留 api.x.com 和网页规则。XFilter4 仅在本机记录匹配域名、固定接口类别、响应状态与计数。未证实评论区广告由此域名下发。
- 兼容带版本号的详情和回复操作、旧式网页时间线路径。保留原订阅及分流，不上传诊断记录。

## 2027-01-01 15:37（北京时间）｜X 原生 API 与递归广告过滤试用版

- 对 api.x.com、api.twitter.com 增加 HTTPS 解密和列表过滤，保留网页、旧时间线和域名规则。客户端可能拒绝连接，导致 X 无法刷新。未验证原生客户端实效。
- 遍历响应数组，补充广告主、推广事件和媒体变现标记。部分可变现的普通视频可能被误删。响应上限 16 MiB。未匹配的接口及无法解析的内容不改写。
- 若 X 断网或错误过滤，请回退到 c68dcb7c645a92dfa662f7357103511d5af9a7ac 的模块和脚本。

## 2027-01-01 15:30（北京时间）｜X 广告域名和推广列表过滤扩展

- 合并 6 条域名后缀，补充推广轮播、嵌套回复、旧版时间线及替换条目。对 x.com、twitter.com、albtls.t.co 启用 HTTPS 解密，未对 api.x.com 和 api.twitter.com 解密。外站嵌入推文或链接预览可能受影响，原生 X 评论区未实测。
- 保留 analytics.twitter.com 和 ads-api.twitter.com 精确拦截，原 ads-twitter.com 和 static.ads-twitter.com 由后缀覆盖。
- 参考 lzr52o/Surge、suyang1113/Surge、fmz200/wool_scripts、master-zen/Net-Link、fkhb90/Surge。未引入画质、分流、单凭可变现标记删除视频或对损坏 JSON 做文本替换的逻辑。

## 2027-01-01 15:26（北京时间）｜X 网页版时间线及评论区推广过滤

- 仅处理 x.com、twitter.com 网页接口中带明确推广标记的列表项，保留普通回复和分页。API 子域名不加入 MITM，未验证原生 X 客户端。
- 沿用现有订阅，脚本异常或无匹配时保留原响应。

## 2026-12-31 17:24（北京时间）｜微博开屏补充两条精确域名规则

- 新增 wbapp.uve.weibo.com 和 sdkapp.uve.weibo.com 的精确拦截，覆盖这两个主机的所有请求。开屏效果待实机确认。
- 不扩大到子域，不新增 HTTPS 解密域名，保留通用图片和视频服务。

## 2026-12-31 16:46（北京时间）｜修正联通开屏脚本版本号

- 将 3 处 unicom_launch.js 引用的版本号与脚本内容对齐，恢复脚本版本校验。拦截逻辑保持不变。

## 2026-12-30 21:32（北京时间）｜Spotify

- 移除对 ads.spotify.com 的拦截规则。

## 2026-12-29 15:42（北京时间）｜联通开屏

- 在初始化、首页和账号列表中过滤开屏字段，撤下诊断规则。

## 2026-12-27 23:09（北京时间）｜开屏候选复核、B站竖屏与增量审核

- 复核 4,403 条历史记录，3 条直接采用、12 条缩小范围后采用、22 条已有对应处理、118 条不采用、4,248 条保留观察。分类含自动筛选，不代表逐条完成手机端验证。
- 精确主机增加 adsfile.bssdlbig.kugou.com、adsfs.oppomobile.com、mobilead.kuwo.cn、splashimgbssdl.yun.kugou.com、splashqqlive.gtimg.com。前 3 个由 fmz200、AWAvenue、217heidai DNS Lite 交叉收录。后 2 个参考 fmz200、217heidai 的具体主机，不应用上游整段关键词或后缀。
- 一淘仅处理参数值为 tao_splash 的特定查询。电影广告和菜鸟限定广告方法及数字版本路径。三条规则使用已在解密名单内的主机。
- B站竖屏仅过滤 vertical_ad_av、vertical_ad_live、vertical_ad_picture。保留课程、图片、游戏、购物等字段，异常状态原样返回。
- 不增加解密主机。两条当当阅读启动页候选继续观察，禁止拦截通用初始化。主分流配置未修改。
- 增量报告按内容识别已处理项。新内容重新比对，本地覆盖依据失效会重新提示。全部已分类记录可在 JSON 搜索。

## 2026-12-27 22:44（北京时间）｜开屏、公众号、航旅冲突修正和自动审核

- 公众号支持带文章 ID 的短链接。航旅纵横 home 接口保留正常响应，只清理已识别的广告字段。移除百度网盘两条无效正文规则，保留不解密排除。
- 闲鱼普通及异步开屏兼容 1.0 和 2.0，核对接口、状态与版本，未知数据原样返回。B站、高德、住这儿支持已知路径的尾斜杠变体。豆瓣兼容不带尾斜杠的 app_ads，避免与普通 JSON 脚本冲突。
- 补充精确主机 optimus-ads-ykx.amap.com、ads-union.jd.com、a.dangdang.com。参考 217heidai DNS Lite、[高德规则](https://github.com/tiancheng91/collection/issues/75)、[京东广告列表](https://github.com/MetaCubeX/meta-rules-dat/blob/meta/geo/geosite/jd%40ads.list)、[当当规则](https://github.com/ACL4SSR/ACL4SSR/blob/master/Clash/BanProgramAD.list)。
- fmz200 后缀与 AWAvenue、217heidai DNS Lite 交叉筛选后只添加以下主机本身。ad.51wnl.com、ad.bwton.com、ad.cctv.com、ad.duoduo.link、ad.gameley.com、ad.richmob.cn、ad.ximalaya.com、adse.ximalaya.com、adx-open-service.youku.com。
- 清理 6 条已由后缀覆盖的精确规则和 3 条重复的网易云接口。不扩大解密范围。新增冲突检测与自动归档。验证范围为仓库数据和离线样本，未进行设备实测。

## 2026-12-24 09:35（北京时间）｜高德与B站开屏修订

- 高德：为日志中的 m5-x.amap.com 增加定向解密，已知开屏路径支持 m数字-x 主机；仅清理原先已审核的三个启动图层字段，日志记录主机和处理数量。
- 高德日志中的取消发生在连接关闭后，尚不能证明代码异常；增加显式脚本超时并调整正常处理的完成回调位置，实际取消原因仍需手机复测。
- B站：四类开屏响应清除未知顶层广告载荷，返回空广告配置；规范 JSON 响应头并禁止缓存，日志仅记录路径、状态、结构类型和字段数量。
- 新增精确拦截 cm.g.doubleclick.net。脚本引用按内容摘要更新。
- 离线验证无法确认手机显示效果，历史本地素材仍需 App 自带清缓存或再次联网刷新验证。m5-x 中广告路径尚待解密日志确认。


## 2026-11-26 09:50（北京时间）｜B站首页与公众号文章净化

- B站：仅处理首页 `data.items` 中明确广告标记和横幅 `type=ad`，保留正常卡片与嵌套数据。
- 微信公众号：删除宽泛 HTML 正则，新增仅处理 `js_bottom_ad_area` 的嵌套结构脚本；保留相关文章等非广告接口。
- 更新本地脚本版本；后台返回时的新请求受相同规则处理。离线测试不证明手机端效果。


## 2026-11-26｜精准自动同步机制升级

普通精确广告域名新增 AWAvenue 交叉校验；保留已批准例外，关键来源异常时暂停整批。待审项目记录首次追踪及最近变化时间；邮件增加更新记录及前一版本链接。本项为同步机制变更，未单独改变手机模块。


## 2026-11-26 07:19（北京时间）｜结构化过滤与脚本版本管理

- 豆瓣、小宇宙、B站信息流、航旅纵横的 JSON 正则改写替换为安全解析，仅清理已知广告字段及明确标记的广告卡片；缺少真实响应时保持原数据。
- 所有仓库内引用脚本地址加入内容摘要版本，减少更新后继续使用旧脚本的可能；实际缓存行为需手机端验证。
- 京东参数顺序修复保留并补充响应测试；高德与闲鱼开屏补充测试。
- 待审核报告增加常用 App 及本次上游变化入口。百度网盘规则未改动。


## 2026-11-26 07:12（北京时间）｜网易云素材域名和京东广告接口补漏

- 增加网易云广告素材精确域名 `iadmusicmat.music.126.net`；来源于已配置上游，尚需手机实测。
- 京东启动脚本与 `queryMaterialAdverts` 规则支持 functionId 位于任意查询参数位置，保持对正常接口的排除。
- 对参数顺序、误匹配及现有功能执行离线校验。


## 2026-11-25｜GitHub 原生实质更新邮件

校验通过且有效规则或当前引用的仓库内脚本有变化时，自动发布正式 Release，由 GitHub 向已开启邮件的 Release 订阅者通知。元数据、报告与纯程序变更不通知；初始化静默，重复校验去重。未改变手机模块有效时间。


## 2026-11-25｜取消单次 10 条及累计数量配额

所有符合条件的已审核规则一次同步；异常激增整批暂停并说明原因，不再按数量分批。这是同步程序变更，不会单独刷新手机模块的有效更新时间。


## 2026-11-25 22:25（北京时间）｜自动同步 2 条已审核广告规则

**类型：** 精确域名及显式批准的后缀/广告接口同步。脚本与解密变更只进入待审核清单。

- `DOMAIN-SUFFIX,ad.doubanio.com,REJECT,extended-matching,pre-matching`
- `DOMAIN-SUFFIX,erebor.douban.com,REJECT,extended-matching,pre-matching`

离线检查不代表手机端已验证。


## 2026-11-25｜自动同步机制修正

完整监测 8 个已配置上游文件，新增显式审核的后缀/接口同步；脚本、解密及未批准变化持续报告。检查失败保存诊断，发布校验失败回退模块。报告检查时间与模块有效更新时间分开记录。此机制条目本身不刷新模块时间标签。


## 2026-11-25 22:12（北京时间）｜豆瓣 / B站开屏修复及日志补漏

**类型：** 人工审核 2026-11-25 PacketTunnel 日志后的专项更新。

- 新增 4 个精确广告域名：`erebor.douban.com`、`ad.doubanio.com`、`bootrealtime.uve.weibo.com`、`iadmatapk.nosdn.127.net`。
- 豆瓣：`app_ads` 改为成功的空 JSON 响应；新增 frodo 明确广告接口及图片服务器 `dale_ad` 广告素材专用路径，补齐 MITM。域名及素材路径参考 fmz200 上游，未拦整个图片域名。
- B站：四个开屏接口统一走响应脚本，返回成功的空广告配置；处理缺失 data、数组和未知嵌套结构，取消旧的一年刷新间隔，并通过版本化 URL 更新脚本。
- 网易云：新增 `eapi/xeapi` 广告目录定向拦截，覆盖日志中实际漏过的 loading/get、bidget、get、materialconfig 等请求；补齐 interface 系列及 IPv4 / IPv6 主机。
- 微博：补上实时开屏广告服务器。
- 保留 Apple TV / Pay、YouTube 和正常业务的现有保护。离线检查不代表手机端已验证，也无法删除 App 沙盒的历史广告文件。

上游核对：[fmz200](https://github.com/fmz200/wool_scripts/blob/main/Shadowrocket/module/blockAds.srmodule)。日志原文与用户标识不上传仓库。


## 2026-10-19 12:57（北京时间）｜自动新增 8 条广告域名

**类型：** 可信上游精确广告域名安全同步（fmz200）。**新增：8 条；删除：0 条。**

新增域名：
- `iqiyim.adtrack.enlightent.cn`
- `mobad.ijinshan.com`
- `optimus-ads.amap.com`
- `optimus-ads.amap.com.w.alikunlun.com`
- `sdkconfig.ad.xiaomi.com`
- `soul-ad.soulapp.cn`
- `t-ads.xiaohongshu.com`
- `yk-ssp.ad.youku.com`

本次只更新精确域名规则；未导入第三方脚本、MITM 或宽泛拦截。静态检查不代表 App 端已验证。


## 2026-10-18 12:48（北京时间）｜自动新增 10 条广告域名

**类型：** 可信上游精确广告域名安全同步（fmz200）。**新增：10 条；删除：0 条。**

新增域名：
- `advertise.baicizhan.com`
- `advertise.baicizhan.org`
- `adx-os.bridgeturbo.com`
- `adx.adtaipo.com`
- `adx.yiche.com`
- `adxapi.readgps.com`
- `adxlog.vivo.com.cn`
- `app-ad.variflight.com`
- `cdn-new-ad.wtzw.com`
- `img.auction-ads.wpscdn.cn`

本次只更新精确域名规则；未导入第三方脚本、MITM 或宽泛拦截。静态检查不代表 App 端已验证。


## 2026-10-17 12:42（北京时间）｜自动新增 10 条广告域名

**类型：** 可信上游精确广告域名安全同步（fmz200）。**新增：10 条；删除：0 条。**

新增域名：
- `ads.mojicdn.com`
- `ads.service.kugou.com`
- `ads.yahoo.de`
- `adsapi.snapchat.com`
- `adsdk.vivo.com.cn`
- `adse.wsa.ximalaya.com`
- `adsehera.ximalaya.com`
- `adserviceretry.kugou.com`
- `adsstatic.vivo.com.cn`
- `adv-ads.variflight.com`

本次只更新精确域名规则；未导入第三方脚本、MITM 或宽泛拦截。静态检查不代表 App 端已验证。


## 2026-10-16 12:45（北京时间）｜自动新增 10 条广告域名

**类型：** 可信上游精确广告域名安全同步（fmz200）。**新增：10 条；删除：0 条。**

新增域名：
- `ads-marketing-vivofs.vivo.com.cn`
- `ads-shopping.shouqianba.com`
- `ads-video-al.xhscdn.com`
- `ads-video-qc.xhscdn.com`
- `ads.95516.com`
- `ads.aplus.pptv.com`
- `ads.aplusapi.pptv.com`
- `ads.auctions.yahoo.com`
- `ads.cup.com.cn`
- `ads.finance.yahoo.com`

本次只更新精确域名规则；未导入第三方脚本、MITM 或宽泛拦截。静态检查不代表 App 端已验证。


## 2026-10-15 12:54（北京时间）｜自动新增 10 条广告域名

**类型：** 可信上游精确广告域名安全同步（fmz200）。**新增：10 条；删除：0 条。**

新增域名：
- `admarket.21cn.com`
- `admarketing.yahoo.net`
- `admonitor.thepaper.cn`
- `adnew.wifi8.com`
- `adpai.thepaper.cn`
- `adproxy.autohome.com.cn`
- `adreport.adtianmai.com`
- `adreq.vivo.com.cn`
- `ads-img-al.xhscdn.com`
- `ads-img-qc.xhscdn.com`

本次只更新精确域名规则；未导入第三方脚本、MITM 或宽泛拦截。静态检查不代表 App 端已验证。


## 2026-10-14 13:05（北京时间）｜自动新增 10 条广告域名

**类型：** 可信上游精确广告域名安全同步（fmz200）。**新增：10 条；删除：0 条。**

新增域名：
- `ad.mobile.youku.com`
- `ad.qingting.fm`
- `ad.seeyouyima.com`
- `ad.yixin.im`
- `ad.zijieapi.com`
- `adcdn.hpplay.cn`
- `adfile.wifi8.com`
- `adlaunch.moji.com`
- `adlaunch.qingting.fm`
- `adlog.vivo.com.cn`

本次只更新精确域名规则；未导入第三方脚本、MITM 或宽泛拦截。静态检查不代表 App 端已验证。


## 2026-10-13 23:14（北京时间）｜自动新增 10 条广告域名

**类型：** 安全受控上游同步（fmz200）。**新增：10 条；删除：0 条。**

新增域名：
- `ad-cdn.qingting.fm`
- `ad-r.soulapp.cn`
- `ad-reward.soulapp.cn`
- `ad-stat.ksosoft.com`
- `ad.21cn.com`
- `ad.360in.com`
- `ad.chelaile.net.cn`
- `ad.hpplay.cn`
- `ad.k.21cn.com`
- `ad.mcloud.139.com`

[查看当次正式模块提交](https://github.com/miketoryan/Shadowrocket-Fusion-Personal/commit/89dde523fe0d)

## 2026-10-13 23:10—23:11（北京时间）｜京东、联通、闲鱼、B站专项增强

**类型：** 人工审核后修改正式模块。包含京东 12 个精确域名、5 条定向 URL Rewrite、2 个新的广告字段清理脚本、B站开屏脚本替换及所需 MITM 主机补充。保留支付、登录和正常业务保护。

**缓存广告：** 京东和 B站在广告响应下发时清理已知广告字段，闲鱼只过滤明确标记为广告的信息流；不能远程删除 App 沙盒中已缓存的旧广告文件。

[查看主要规则提交](https://github.com/miketoryan/Shadowrocket-Fusion-Personal/commit/e52f396ef7fe287160ca36069dfddd21a25fb9d3) · [B站脚本兼容修正](https://github.com/miketoryan/Shadowrocket-Fusion-Personal/commit/f53885dee87908ade456b78ca7216284600a830f)

<!-- EFFECTIVE_UPDATES_END -->
