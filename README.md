# 广告屏蔽联网版

这是一个用于 **Shadowrocket（小火箭）** 的个人广告屏蔽模块仓库，目标是在尽量保持联网稳定、减少误杀和降低 MITM 范围的前提下，屏蔽常用 App 的开屏广告、信息流广告、推广接口及常见第三方广告 SDK。

- **模块名称：** 广告屏蔽联网版
- **最近更新时间：** 2027-01-02 09:41
- **最近实质更新：** 2027-01-02 09:41（修正微博与 X 脚本版本号，恢复发布校验）
- **逐次更新明细：** [CHANGELOG.md｜实质更新记录](CHANGELOG.md)
- [上游更新频率和 18 个候选库](reports/upstream-catalog.md)（2027-01-02 调查，现已纳入分级监控）
- **每天检查时间：** 北京时间 08:30 计划执行，实际可能延迟；检查报告每次更新，正式模块只在规则变化时发布
- **X 过滤范围**　仅新增 ads-api.x.com 精确拒绝规则，可能影响广告账户管理，尚未确认能减少评论区广告。保留 api.x.com 和 api.twitter.com 正常连接，网页只过滤首页，帖子详情和评论不改写。
- **正式订阅文件：** `Module.sgmodule`
- **维护方式：** 先更新 GitHub 仓库规则，再由手机端通过订阅链接更新

## 如何区分“每天检查”与“真正有更新”

- **最省事：** 查看小火箭模块中的 `仓库更新时间`。上游无新增或未通过审核时，该时间不变。请先在小火箭更新订阅以获取最新元数据。
- **看新增了什么：** 打开 [实质更新记录](CHANGELOG.md)，按北京时间倒序列出每次实际新增规则的日期、数量与完整域名；人工专项变更也单独说明。
- **看哪天运行过检查：** 访问 [GitHub Actions｜Safe daily ad-domain sync](https://github.com/miketoryan/Shadowrocket-Fusion-Personal/actions/workflows/safe-sync.yml)。工作流显示“成功”只表示本次检查/验证完成，**不一定产生了新规则**；只有产生差异才提交正式模块。
- **自动更新范围：** 完整检测已配置上游文件；一次同步全部通过检查的精确广告域名、显式批准的后缀或广告接口。已知的未采用内容保留分类记录，新增、变化及上游删除后仍在本地使用的规则进入待审。
- **最近检查与失败原因：** [自动同步状态](reports/status.md)；[待审核清单](reports/interface-updates.md)；[完整 JSON 明细](reports/upstream-review.json)。检查失败也会保存诊断报告，不再把被过滤的变化称作“没有更新”。

## GitHub 直接发送实质更新邮件

正式模块中的有效规则、脚本引用或正在使用的仓库内脚本内容变化，并通过发布检查后，工作流会自动发布一条正式 GitHub Release。GitHub 将 Release 通知发送到账号已验证并选作通知收件地址的邮箱，无需 SMTP 授权码，也无需 ChatGPT 定时检查。

你需要确认一次账号设置：

1. 仓库右上角 **Watch → Custom → Releases → Apply**，可只订阅 Releases。
2. [GitHub 通知设置](https://github.com/settings/notifications)中，为 Watching 通知勾选 **Email**，确认通知邮箱正确。

只有有实质更新的版本才发布 Release；单纯检查报告、待审核列表、时间标签、README 或同步程序修改不发这类通知。初始基线静默，不为开启通知而发送旧版本邮件。同一内容重复检查不会重复发布；真实回滚也会通知。

邮件提供更新提示、版本差异、更新记录和原订阅地址。收到后手动刷新手机上的原远程模块即可。[查看 Release](https://github.com/miketoryan/Shadowrocket-Fusion-Personal/releases)。GitHub 账号的邮件开关及实际投递由 GitHub 管理，仓库工作流不能代替账号设置。

## 2027-01-02 自动同步升级

- 保留每天北京时间 08:30 的计划。原有 10 份文件，加上 6 个专项库的 15 份文件、12 个补充库的 15 份文件，共 40 份。[同步报告](reports/status.md) 统计最近 30 次运行的变化、待审、自动发布和故障。
- 专项库包括 ishowshu、Hey-sayiwanna、misakayyds、osuphi、fxboomflash 和 Tag36。首次建立基线。之后按明确配置的路径跟踪脚本摘要、接口和指定广告标签的精确域名。上游换用新版本脚本路径时，先复核模块差异，再调整独立脚本地址。
- 专项库新增的精确广告主机只有同时被 AWAvenue、217heidai DNS Lite 和 anti-AD 精确列出，通过保护和发布校验后才会加入。缺少证据时保留复核，后续补齐会重新判断。列表可能共用上游。新增后缀、脚本或解密范围不会由专项库自动发布。
- 补充库跟踪文件变化，规则文件忽略独立注释和空行。JS 按原文检查。补充库不整库导入。可选来源失败保留上次记录，告警并停用对应证据。主规则库或关键交叉来源异常则暂停发布。网络超时等临时故障最多重试两次。
- [监控地址与大小限制](sources.json) 的 extended_sources 列出新增来源。历史调查中的频率仅代表当时统计窗口。

## 每天如何看审核结果

[观察项按场景初筛](reports/interface-updates.md#观察项按场景初筛) 按接口和规则名称归类，完整清单可搜索 placement。分类不参与自动批准。

先看[本次变化](reports/interface-updates.md)。上一次的 4,403 条存量按用途和风险分类，其中 68 条含开屏关键词，已单独复核。分类会随上游变化。保留观察的条目没有被视为安全或已批准，仍会在每日同步时比对。脚本、解密名单、敏感接口不会因归档自动启用。

- 新增或变化的未决项进入 `pending`。未处理项持续保留，首页单独突出本次变化。上游删除、本地仍用的规则需要复核。
- 已分类的条目保存在 `review_archive`。原有的 `covered_endpoints` 单独统计。审核编号绑定来源、类型、原始规则和适用的脚本正文摘要。上游脚本正文监控只覆盖已配置的独立脚本来源。
- [审核记录](tools/review_policy.json) 按完整编号保存决定和原因。可在[完整明细](reports/upstream-review.json)搜索编号查看原文。已经采用或已有对应处理的记录还要核对本地规则摘要，依据失效会重新提醒。审核记录本身不能发布代码。
- 报告中的直接采用、缩小范围后采用按上游记录计数。不同订阅格式中的多条记录可以共用一个本地接口。已有对应处理指目标广告已有定向方案，不代表整条上游规则都已导入。

## 2026-12-27 自动审核与冲突检测

- 上游的固定主机已被域名拒绝时，对应的 URL 和本地响应规则归档到 `covered_endpoints`。后续取消域名拦截时，下次成功同步将重新评估。正则主机和脚本不做此推断。
- 原有精确域名继续交叉核对。新增 [217heidai DNS Lite](https://github.com/217heidai/adblockfilters) 作补充参考。它包含 AWAvenue，多个列表并非独立证据。未批准的后缀只在 fmz200、AWAvenue 和补充列表都列出相同主机、广告标签明确、保护检查通过时，才提取为精确主机。子域仍需审核，标记为 `exact_only`。补充来源异常时停用此路径，原有关键来源失败时暂停整批发布。
- 脚本、解密域名、支付、登录和业务接口的敏感变更仍由人工审核。检查 URL 样本中的拦截与脚本冲突、主机解密、重复规则和正常业务。样本通过不代表手机实测。
- 以仓库最新模块及更新记录为准。下方按日期保留的早期实现说明可能已由新版替代。

## 精准自动更新与审核记录

- 原有主规则库自动同步的普通精确广告域名需同时出现在 fmz200 和 AWAvenue，且通过域名特征、保护范围及冲突校验。两个列表可能引用共同来源，交叉收录是辅助证据，不保证两次独立验证。已明确批准的特定域名、后缀和接口按原批准范围处理。
- 关键来源或交叉来源获取失败时整批暂停；保持已发布模块，报告错误。上游数据明显异常、保护检查未通过或批量增长异常时同样不发布。
- 待审核项目记录首次纳入追踪、最近变化和状态；历史条目的首次追踪时间不代表上游首次发布日期。常用 App 根据关键词推测归类，共用域名无法可靠判断具体 App。不会自动上传手机日志。
- 每次自动发布的更新记录包含规则与来源；GitHub Release 邮件包含对应更新记录、差异和上一版本链接。回退涉及旧模块引用的脚本时，应同时核对旧脚本版本，不能仅假定恢复模块文件已完整回退。
- 自动检查不等于真实手机测试；接口、脚本、解密范围及未获明确批准的宽泛规则仍待审核。

## 2026-11-26 09:50：B站首页与公众号文章定向净化

- B站首页仅从 `data.items` 中移除明确广告标记的卡片，并仅从横幅列表删除 `type=ad` 的横幅；保留普通推荐及嵌套业务数据。
- 公众号文章仅处理明确的 `js_bottom_ad_area` 容器，处理嵌套 div；结构不完整时原样返回。广告接口继续拦截，并移除对相关文章等非广告接口的宽泛阻断。
- 后台回到前台时：重新发起的请求若命中上述规则会处理；事先缓存或其他未知接口仍需要对应 App 的日志，不保证全部弹窗消失。
- 网易云上游脚本包含会员数据修改且响应可能为二进制加密，此次没有导入；京东与闲鱼现有首页过滤保留。离线模拟测试不代表已在手机实测。

## 自动更新如何工作（2026-11-25 修正）

1. **检测：** 比较 fmz200 完整模块、B站 JSON/proto、航旅纵横、当前淘宝脚本及 QQ 新闻、贴吧、微博参考模块共 8 个已配置上游文件及 AWAvenue、217heidai DNS Lite 两个交叉来源的内容哈希。模块内的域名、后缀、接口、脚本声明、响应改写和解密列表均进入快照；不执行上游脚本。
2. **自动发布：** 精确广告域名沿用筛选保护；显式批准的广告后缀和接口按 `sources.json` 的 `sync_policy` 同步，不再按 10 条分批。接口路径或动作一旦改变，原批准不自动扩大到新规则。取消自动管理区的累计条数配额；新增同时超过 50 条且超过现有域名/接口规则数量的 25% 时，作为异常整批暂停并报告，审核后可调整阈值，不拆成每日小批。
3. **持续待审核：** 未批准的接口、后缀、脚本内容、解密范围及仍被本地使用的上游删除规则，保存在报告中。下一天没有新变化也不会清空清单。首次基线含历史未采用内容，不代表一天新增了数千条。
4. **状态与回退：** 显示上游无变化、已检测但无需发布、已自动更新、有变化待审核、同步失败。上游抓取失败保留上一次成功快照；发布检查失败则保留原模块、时间标签及变更历史，并保存错误报告。
5. **两个时间：** 报告中的“最近检查”按实际检查刷新；小火箭中的“仓库更新时间”只在有效规则改变时刷新。定时任务与同步程序变更提交都会执行检查，原订阅地址不变。

待审核内容确认后，可在 `sources.json` 精确批准域名、后缀或单条接口映射。脚本内容哈希可用 `reviewed_sha256` 标记审核结果；这只消除相应审核提示，不会自动换掉本地适配脚本或扩展解密范围。用户日志不进入上游状态文件。

## 2026-11-25 22:12：豆瓣 / B站开屏广告专项修复

- **豆瓣：** 补拦日志中直连的广告服务器 `erebor.douban.com`，补充 `ad.doubanio.com`；开屏接口改为空 JSON 响应，新增 frodo 明确广告路径和 `dale_ad` 素材路径，并补齐相应 MITM 主机。正常图片路径不匹配。
- **B站：** 四个 splash 入口统一返回成功的空广告配置，清除整个广告 payload；移除旧脚本中可能让客户端长期保留旧配置的一年刷新间隔。脚本 URL 带版本号，手机更新模块后重新获取脚本。
- **网易云：** 补上日志中的 `/xeapi/ad/` 接口及广告素材域名；兼容 interface 系列与 IPv4 / IPv6 接口主机。
- **微博：** 补拦日志中直连的 `bootrealtime.uve.weibo.com`。
- **验证范围：** 静态规则与离线响应检查；是否清除手机端已缓存素材仍需更新后实测，无法远程删除 App 沙盒文件。

## 2026-10-13：京东 / 联通 / 闲鱼 / 本地缓存开屏专项增强

- **京东：** 补充 12 个多库出现的广告/监控专用主机（使用精确 DOMAIN，而非通用京东域名后缀），增加 `api.m.jd.com/client.action?functionId=start` 等指定响应的本地过滤脚本。对开屏已下发的 `images`、`showTimesDaily` 等字段做清理；不拦截京东 DNS、支付、登录及商品图片的整个 CDN。
- **中国联通：** 补充 `m.client.10010.com` 的 `get_client_adv`、`get_startadv`、`getHomePageAd`、`getWelcomeAd` 专用广告接口，不拦 `accountListData`、`getclientconfig.htm`、登录与缴费接口。
- **闲鱼：** 补充广告弹层和广告素材接口，通过 `scripts/xianyu_feed_ads.js` 仅过滤 `bizType=AD` 的信息流项目；保留商品、搜索、订单与交易流程。
- **B站开屏缓存：** 保留原开屏广告清理目的，换为本地审核脚本 `scripts/bilibili_splash_cache.js`，删除开屏广告下发字段，并抑制响应中已有的重复预加载参数。**这可以阻止部分新广告继续缓存，但无法直接清除已写入 App 沙盒的旧广告文件**。
- **工作流：** `fusion.yml` 现只执行验证而不自动重写整份模块；`safe-sync.yml` 每天北京时间约 08:30 检查已批准的 fmz200 上游，现一次同步全部通过限制过滤的精确广告域名或显式批准的后缀/接口；脚本、MITM 及其他变化进入持续待审核清单。GitHub Actions 的计划任务实际触发可能延迟；上游异常或校验失败不会发布更改。
- **回归测试：** `tools/test_adblock_scripts.js` 检验三项脚本只修改广告数据，且不误处理京东购物入口、闲鱼商品数据、B站其他请求。GitHub CI 的 PASS 是静态校验，不代替设备实际验证。

### 缓存广告注意事项

更新小火箭模块后，应完全退出并重新打开对应 App。若 App 已将广告素材持久存储在自己的本地目录中，Shadowrocket 无法隔空删除这些文件；此时可优先尝试 App 自带的“清除缓存”，**不要盲目清除应用数据、卸载导致账户或本地内容丢失**。若开屏仍然出现，需要针对该 App 的新缓存下发接口修正响应，而不是屏蔽整个图片 CDN。

## 规则涉及的软件

当前模块重点包含以下 App / 场景的定向广告规则：

- 12306
- B站
- 百度地图
- 美图秀秀
- 微店
- 微博 / 微博国际版
- QQ音乐
- 下厨房
- 高德地图
- 爱思全能版
- 微信公众号文章广告
- 腾讯手机助手
- 腾讯手机管家
- 网易云音乐
- 闲鱼
- 住这儿
- 途强智能
- 豆瓣
- 小宇宙
- 航旅纵横
- 百度网盘
- 京东
- 淘宝

此外还包含中国联通、美团 / 大众点评、部分银行广告或跟踪域名，以及穿山甲 / Pangle、腾讯广点通、百度广告、友盟、1RTB、Sigmob、Menta 等常见第三方广告 SDK 的域名级拦截规则。

> 规则覆盖以当前 `Module.sgmodule` 为准。部分 App 只做域名级广告拦截，部分 App 会使用 URL Rewrite / Body Rewrite / Script / MITM 做定向处理。

## 当前规则复核（2026-10-09 19:00，北京时间）

- **Apple TV：** 六条本地规则覆盖 `tv.apple.com`、`videos.apple.com`、`itunes.apple.com`、`tv.applemusic.com`、`appletv.com`、`mzstatic.com`，先于在线通用表执行。新增明确的 `mzstatic.com` 直连用于保留日志里已直连的资源请求；它与 `itunes.apple.com` 是 Apple 共用域名，其他使用这些域名的服务也会直连。
- **Apple Pay：** 在两个原有支付网关规则之外，补充网关变体、`smp-device.apple.com` 和 `*-smp-device.apple.com`。Apple 官方绑卡日志示例使用 `pr-pod2-smp-device.apple.com`；GitHub 也有 `sh-pod1-smp-device.apple.com` 漏匹配的用户反馈。网关变体的官方文档主要描述商户服务，不代表每个接口都由手机直接调用。
- **不解密保护：** 主配置和广告模块均声明上述 TV、静态资源及支付接口的不解密排除项。公开主配置只含排除项，不启用 MITM、不附带证书。手机端其他模块仍需核对。
- **降低误伤：** 删除将 `i0/i1.hdslb.com/bfs/archive/` 整个目录返回空内容的两条 Map Local 规则，保留 B 站精确开屏规则和脚本。该路径也承载普通封面；旧规则是否实际影响 HTTPS 取决于手机最终解密名单。另删除 7 条完全重复的域名规则。
- **更新检查：** 既有 GitHub Actions 在精炼后检查 16 个 TV/资源主机样本、7 个支付主机样本、模块规则冲突（含预匹配拦截）、脚本重名、旧 YouTube 策略、私有证书泄露及不解密排除项。新增复合规则需人工复核。这是离线检查，不是节点测速，也没有新增定时任务。
- **继续保留：** 手动选择节点、YouTube Premium 不去广告、当前 DNS 方案、既有 Apple/高德定位处理。Apple News 使用全局代理后，手动切回“配置”模式。

本检查不是完整 Shadowrocket 解释器，不包含其他手机模块、所有 URL/正文改写、实时在线规则或真实支付/播放验证。不要为追求“全覆盖”追加整个 `apple.com`、Apple 全 IP 段或共享 CDN 的泛化直连。服务新增请求需用实际日志确认。

依据：

- [Apple 官方 In-App Provisioning：§8.2 设备请求示例](https://applepaydemo.apple.com/in-app-provisioning)
- [Apple 官方商户支付网关变体](https://developer.apple.com/documentation/ApplePayMerchantTokenManagementAPI/receiving-and-handling-merchant-token-notifications)
- [Apple 网络要求、共享内容域名与 HTTPS 检查说明](https://support.apple.com/en-us/101555)
- [Loyalsoldier 支付设备域名缺漏反馈 #393](https://github.com/Loyalsoldier/clash-rules/issues/393)（个案反馈，不据此认定本机支付已故障）
- [blackmatrix7 AppleTV 专项规则](https://github.com/blackmatrix7/ios_rule_script/blob/master/rule/Shadowrocket/AppleTV/AppleTV.list)、[v2fly apple-tvplus](https://github.com/v2fly/domain-list-community/blob/master/data/apple-tvplus)
- [Bilibili API 研究中的普通视频封面响应示例](https://github.com/liyic/bilibili-institute/blob/master/api.md)
- [LOWERTOP Shadowrocket 手册：模块优先级、通配符与预匹配](https://github.com/LOWERTOP/Shadowrocket)

## 前期广告补强记录

- **12306：** 拦截专用广告域名 `ad.12306.cn`。
- **B站：** `list/show` 开屏响应采用 app2smile 脚本的固定 commit，避免直接追随可变的 `master`；`brand/list`、`event/list2` 保留精确接口拦截。
- **百度地图：** 增加 `newclient.map.baidu.com/...qt=ads` 精确广告接口，并补充 `afd.baidu.com`、`afdconf.baidu.com` 与日志实证的 1RTB 兜底。
- **美图秀秀：** 增加 `mea.meitudata.com/kaiping` 开屏接口以及 `adui.tg.meitu.com` 等美图广告域名。
- **微店：** 增加 `thor.weidian.com/ares/home.splash` 精确开屏接口，并保留第三方广告 SDK 兜底。
- **微博：** 将旧的 `/v1/ad/preload` 单一路径规则升级为 `bootpreload.uve.weibo.com` 精确广告主机拦截，覆盖当前日志中的 `/v2/ad/preload`，无需额外 MITM。
- **QQ音乐：** 仅加入 `ad*.tencentmusic.com` 与 `tmead*.y.qq.com` 等专用广告主机，不加入音乐业务域名，也不新增 QQ音乐 MITM。
- **下厨房：** 增加 `api.xiachufang.com/v*/ad/` 精确广告接口，并补充日志实证且被多库交叉确认的快手、1RTB、UYUN 广告备用通道。

## 这个库的作用

1. **统一维护广告屏蔽规则**：手机端不再手工复制整份规则，所有正式修改先进入 GitHub。
2. **保持联网稳定优先**：尽量减少不必要的 HTTPS 解密和过宽域名匹配，降低断网、SSL 握手失败、支付或银行 App 异常的风险。
3. **按实际日志修规则**：新广告优先根据 Shadowrocket 日志定位真实广告接口，再与成熟规则库交叉验证后做定向补充。
4. **避免功能篡改**：不为了去广告修改会员状态、解锁付费功能或大规模重排 App UI。
5. **集中订阅更新**：GitHub 中的 `Module.sgmodule` 是唯一正式联网版本，手机只需刷新订阅即可获取最新规则。

## Shadowrocket 更新链接

```text
https://raw.githubusercontent.com/miketoryan/Shadowrocket-Fusion-Personal/main/Module.sgmodule
```

在 Shadowrocket 的模块页面使用上面的链接添加订阅。以后规则更新后，只需要对该模块执行“更新”即可。

## 模块显示信息

手机通过订阅链接更新后，模块应显示：

```text
广告屏蔽联网版
仓库更新时间：以模块顶部显示的日期和时间为准
```

其中第二行来自 `Module.sgmodule` 的 `#!desc`，每次正式修改仓库规则时同步更新日期。

## 当前维护原则

- 使用 YouTube Premium，不启用 YouTube 去广告规则、脚本或专用路由；YouTube 流量交由主配置分流并使用手动选择的代理节点。模块中仅保留 YouTube 的不解密排除项。

- 能用精确域名级 `REJECT` 解决的，不增加 MITM。
- 能用单一广告接口解决的，不扩大为整个业务域名或整站后缀。
- 对微信、银行、支付、京东等敏感链路采用更保守的处理方式。
- 外部脚本优先固定到已审核 commit；不直接把第三方整库自动合并进正式模块。
- GitHub Actions 负责去重、应用已批准的高置信度规则、更新时间并执行验证；验证失败时不会提交新的正式模块。
- 出现联网异常时优先回滚最新新增的 MITM / Script / Rewrite，而不是继续叠加规则。


## AI 配置基线调整（2026-10-11 18:48，北京时间）

- 本节为当前方案，替代下方 17:26 的第一轮测试设置；GitHub 原文件路径及下载链接不变。
- `[General]` 完整采用用户实测可联网的“最优”版，移除额外的 `proxy-dns-server`、`dns-direct-fallback-proxy` 设置；不新增 DNS 服务或 QUIC 拦截。
- 原有 9 条 AI / Google 规则改为普通 `PROXY`，不再附带 `force-remote-dns`。
- 通用规则来源、内容及顺序继续与最优版一致；保留 Apple TV / Apple Pay 专项直连及公开版 MITM 排除项。
- 设备导入版保留用户私有 MITM 设置；公开仓库不附带证书、私钥或口令。广告模块与手动选节点方式不变。
- 已核对基础设置和规则差异；此轮以恢复可用性为目的，待手机实际验证，未断言任何单一参数为故障根因。

## 历史：AI 配置联网调整（2026-10-11 17:26，北京时间）

- 更新原路径 `profiles/Smart-Hybrid-AI-Remote-DNS-Test-Fixed.conf`，下载地址不变。
- 取消主用、备用 DoH 强制经过同一代理节点，恢复系统 DNS 回退；保留节点系统 DNS 和直连解析失败不切代理设置。
- 仅保留原有 9 条 AI / Google 定向 `force-remote-dns` 规则；通用代理列表取消该参数，并恢复通用直连列表在代理列表之前。
- 参照“最优”版取消 `block-quic = all-proxy`；保留 Apple TV / Apple Pay 专项直连、公开版 MITM 排除项及手动选节点。
- 此次不修改广告模块；公开配置仍不附带证书、私钥或口令。
- 已核对配置差异，手机实际联网仍待验证。日志证实代理连接与经代理的 DNS 同时超时，但未唯一确定初始超时原因。

## 手动导入的混合分流配置

- **文件：** `profiles/Smart-Hybrid-AI-Remote-DNS-Test-Fixed.conf`
- **用途：** AI / Google 域名明确使用普通代理，不附加远端解析参数；中国 IP 和 Apple TV 业务域名族（`tv.apple.com`、`videos.apple.com`、`itunes.apple.com`、`tv.applemusic.com`、`appletv.com`）直连；未命中规则的流量由代理兜底。
- **下载：** https://raw.githubusercontent.com/miketoryan/Shadowrocket-Fusion-Personal/main/profiles/Smart-Hybrid-AI-Remote-DNS-Test-Fixed.conf
- **安全说明：** 公开版本不包含 MITM CA 证书、私钥或口令。需要 MITM 时，请在设备上使用自己的私有证书；不要将证书密钥提交到仓库。
- 这是独立的手动导入配置；正式广告订阅文件仍为 `Module.sgmodule`。

## 本次精简与固定核对项

- 淘宝两条脚本分别命名为 `taobao-guide`、`taobao-poplayer`；脚本地址、匹配范围与处理逻辑不变。
- 主配置补充 `DOMAIN,tv.applemusic.com,DIRECT`，不扩大整个 Apple 域名的处理范围。
- 2026-10-11 18:48：基础设置完整采用“最优”配置，保留 `dns-fallback-system = true` 和 `dns-direct-system = true`，不额外指定节点 DNS；允许部分查询使用系统 DNS。
- 本轮移除 `dns-direct-fallback-proxy` 显式设置，与最优版一致；不将移除等同于已证明此项为故障根因。
- 不添加自动测速或自动切换节点。使用 Apple News 后，手动切回“配置”模式再检查直连。

每次更新需核对主配置、启用模块及当时在线规则集的组合：

1. Apple TV 专项域名（`tv.apple.com`、`tv.applemusic.com`、`hls-amt.itunes.apple.com`、`hls.itunes.apple.com`、`np-edge.itunes.apple.com`、`play-edge.itunes.apple.com`、`uts-api.itunes.apple.com`）没有被模块改成代理或拦截。
2. `apple-pay-gateway.apple.com`、`cn-apple-pay-gateway.apple.com` 仍为直连；设备私有配置保留支付网关的不解密排除项。公开配置不附带私有证书。
3. 脚本名称唯一，YouTube 去广告及旧“油管视频”策略引用没有重新引入。
4. 本次仓库静态核对只涵盖这份主配置、广告模块与读取时的在线列表。手机上其他启用模块、缓存和真实播放/支付请求需以设备记录为准；静态核对不能保证播放速度。

## Apple TV 日志补齐（2026-10-09 18:39，北京时间）

- 本机 18:33 日志中，`amp-api.videos.apple.com` 曾命中通用 `apple.com` 代理规则。本次增加 `DOMAIN-SUFFIX,videos.apple.com,DIRECT`，覆盖该视频接口域名族。
- 增加 `DOMAIN-SUFFIX,appletv.com,DIRECT`；将原由在线列表提供的 `itunes.apple.com` 直连明确写入主配置，保留 `tv.apple.com` 和 `tv.applemusic.com` 直连。五条规则均在在线通用规则之前。
- 参考 blackmatrix7 的 AppleTV 专项列表、v2fly 的 apple-tvplus 列表、LM-Firefly 的 AppleMedia 列表，并用本机日志补齐；这些上游专项表本身不保证列出 App 的所有依赖。
- DNS、Apple Pay、手动节点选择和广告模块保持原设置。已核对本仓库广告模块不匹配上述域名；其他设备端模块需以手机实际匹配结果为准。
- 导入并选中新版主配置，在“配置”路由模式下重新打开 Apple TV，测试播放、切换影片和拖动进度，再核对日志。覆盖已知请求不等于保证直连速度，未知或新增域名仍可能需要补充。
