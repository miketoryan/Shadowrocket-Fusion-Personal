# 广告规则来源与更新频率

2027-01-02 采集。统计窗口为北京时间 2026-12-03 至 2027-01-01，按完整自然日计。此页是一次性调查，正式订阅和每日监控范围未变。

## 原有上游

32 份已提交的检查报告覆盖 29 个自然日。13 份在 12 天内记录了文件变化，累计 15 次文件变化。自动发布 0 条。12 月 29–31 日三次发布校验失败并回退，1 月 1 日恢复正常。手动更新见[实质更新记录](../CHANGELOG.md)。检查报告无法覆盖未留下提交的运行。

| 监控对象 | 报告记录 |
|---|---|
| fmz200 主模块 | 12 月 7、10、13、20、27 日变化，合计新增 77、移除 11 条次。包含替换和重复变化 |
| AWAvenue | 12 月 3、26、27、29、31 日变化 |
| 217heidai DNS Lite | 12 月 27 日建基线，12 月 28 日至 1 月 1 日连续 5 天变化 |
| app2smile 四份文件、zirawell 航旅纵横、ddgksf 微博、fmz200 淘宝脚本 | 7 份文件均未记录变化 |

## 优先复核的 6 个库

下列提交数按 GitHub 每库最近 100 次提交筛选，含说明、构建、合并等。日期按北京时间。文件链接指向抽查时版本。外部脚本只做静态参考。多个聚合库复用同一来源时只算一份证据。

### [ishowshu/qx](https://github.com/ishowshu/qx)

窗口内 23 次提交，抽查时最新提交 2026-12-30。闲鱼首页、搜索、消息、详情，以及京东和高德。闲鱼配置相比窗口前增加 4 行、减少 3 行。跳过整类客户端请求拒绝规则。

[goofish.snippet](https://github.com/ishowshu/qx/blob/63c6ff0ac3672a45736059c58e310fc1eab616a5/rewrite/goofish.snippet) · [jd.snippet](https://github.com/ishowshu/qx/blob/63c6ff0ac3672a45736059c58e310fc1eab616a5/rewrite/jd.snippet) · [amap-new.snippet](https://github.com/ishowshu/qx/blob/63c6ff0ac3672a45736059c58e310fc1eab616a5/rewrite/amap-new.snippet)

### [fxboomflash/shadowrocket-adblock](https://github.com/fxboomflash/shadowrocket-adblock)

窗口内 2 次提交，抽查时最新提交 2026-12-29。R5 明确更新了闲鱼、淘宝、京东、B 站、出行场景的开屏和缓存处理。优先比对热启动、预加载及其回归样例。

[shadowrocket-adblock.srmodule](https://github.com/fxboomflash/shadowrocket-adblock/blob/a7f9e2190776cb06a96f72dbd4d1ab5cbd2d1242/shadowrocket-adblock.srmodule)

### [Hey-sayiwanna/Surge-Modules](https://github.com/Hey-sayiwanna/Surge-Modules)

窗口内至少 100 次提交，抽查时最新提交 2026-12-31。京东、微博和腾讯视频。京东有连续修订，但也包含隐藏正常入口的界面调整，需单独排除。

[JDPure.sgmodule](https://github.com/Hey-sayiwanna/Surge-Modules/blob/489efdace0fffb3a35f576d5ab91b9e4c08d1f59/JDPure.sgmodule)

### [osuphi/shadowrocket-startup-ads](https://github.com/osuphi/shadowrocket-startup-ads)

窗口内 56 次提交，抽查时最新提交 2027-01-01。开屏模块与窗口前相比增加 110 行、减少 79 行。模块标注来源包括 fmz200，精确拒绝主机 19 个中有 14 个与本仓库相同。

[StartupAds.module](https://github.com/osuphi/shadowrocket-startup-ads/blob/ae32e0935630c05a958d6485d52eb200986e4c59/StartupAds.module)

### [misakayyds/shadowrocket-modules](https://github.com/misakayyds/shadowrocket-modules)

窗口内 4 次提交，抽查时最新提交 2026-12-24。B 站后台返回及暂停广告、百度网盘首页。部分处理依赖本仓库排除解密的 grpc.biliapi.net 或 pan.baidu.com，不能整包复用。

[BaiduNetdisk-AdBlock.sgmodule](https://github.com/misakayyds/shadowrocket-modules/blob/74aa90f17701ae922dade413bcbbeaca13368c63/modules/BaiduNetdisk-AdBlock.sgmodule) · [Bilibili-Sparkle-Shadowrocket-Fix.sgmodule](https://github.com/misakayyds/shadowrocket-modules/blob/74aa90f17701ae922dade413bcbbeaca13368c63/modules/Bilibili-Sparkle-Shadowrocket-Fix.sgmodule)

### [Tag36/Surge](https://github.com/Tag36/Surge)

窗口内 47 次提交，抽查时最新提交 2026-12-28。中国联通原始模块。混有签到、账号捕获和隐藏业务入口，限参考广告相关路径。

[unicom.sgmodule](https://github.com/Tag36/Surge/blob/3f388a8ba9ecadb51369b31468f3f50cc654199a/unicom.sgmodule)

正文比较按窗口前最后可查提交与采集快照的非空行集合计算，排除以 #、; 或 // 开头的注释，未统计脚本依赖的变化。数字表示不同文本行，并非独立广告位数量。

## 补充参考与重复来源

### [qq2292228620-svg/loon-unicom](https://github.com/qq2292228620-svg/loon-unicom)

窗口内 2 次提交，抽查时最新提交 2026-12-27。由 Tag36 联通模块转换，不重复计算。

[unicom.lpx](https://github.com/qq2292228620-svg/loon-unicom/blob/5f456238fbc2ff3c421fa5c36ccd1fd4693df304/unicom.lpx)

### [z744dx79jq-ux/x-adblock-loon-plugin](https://github.com/z744dx79jq-ux/x-adblock-loon-plugin)

窗口内 5 次提交，抽查时最新提交 2026-12-26。X GraphQL 推广项。匹配范围宽，无法据此确认原生客户端有效，保留现有评论直通。

[X-AdBlock.plugin](https://github.com/z744dx79jq-ux/x-adblock-loon-plugin/blob/5936c0069a4014f6d501d951e7ddb35383c4dcbe/X-AdBlock.plugin)

### [m4a1dada/Loon-Plugin-Collection](https://github.com/m4a1dada/Loon-Plugin-Collection)

窗口内 0 次提交，抽查时最新提交 2026-11-07。京东及微信朋友圈。近期未见提交，仅留作历史接口参考。

[JD_remove_ads.plugin](https://github.com/m4a1dada/Loon-Plugin-Collection/blob/a071074b0c06292f46e1954ff005114fe7aadc5a/JD_remove_ads.plugin) · [WeChat_remove_ads.plugin](https://github.com/m4a1dada/Loon-Plugin-Collection/blob/a071074b0c06292f46e1954ff005114fe7aadc5a/WeChat_remove_ads.plugin)

### [hwind2021/QuantumultX-AdBlock-CN](https://github.com/hwind2021/QuantumultX-AdBlock-CN)

窗口内 30 次提交，抽查时最新提交 2027-01-02。每日自动构建。开屏 112 行及信息流 108 行与窗口前的非注释内容集合相同，多条正则不限主机。

[AdBlock-Feed.conf](https://github.com/hwind2021/QuantumultX-AdBlock-CN/blob/47987b4c2ce9ca217b6405506cf5512d7be89563/quantumultx/rewrite/AdBlock-Feed.conf) · [AdBlock-Splash.conf](https://github.com/hwind2021/QuantumultX-AdBlock-CN/blob/47987b4c2ce9ca217b6405506cf5512d7be89563/quantumultx/rewrite/AdBlock-Splash.conf)

### [SherryBX/XiaoQi-sgmodule](https://github.com/SherryBX/XiaoQi-sgmodule)

窗口内 5 次提交，抽查时最新提交 2026-12-28。综合模块，按应用定位线索，避免引入分流和协议改动。

[xiaoqi.sgmodule](https://github.com/SherryBX/XiaoQi-sgmodule/blob/b41144be769588f43af250832c9d9aa5803166be/xiaoqi.sgmodule)

### [GrandpaNiuu/GrandpaNiu](https://github.com/GrandpaNiuu/GrandpaNiu)

窗口内 93 次提交，抽查时最新提交 2027-01-02。融合模块，可参考来源和去重。仓库调度提交较多。

[Ronghemokuai.sgmodule](https://github.com/GrandpaNiuu/GrandpaNiu/blob/3efdccf3bd02ee7161fd7021eb33ca27dd22f507/Ronghemokuai.sgmodule)

### [Shu-Ji/shadowrocket-anti-ad](https://github.com/Shu-Ji/shadowrocket-anti-ad)

窗口内 37 次提交，抽查时最新提交 2027-01-02。分流与广告混合，限查域名。

### [memoryttt/shadowrocket-adblock](https://github.com/memoryttt/shadowrocket-adblock)

窗口内 29 次提交，抽查时最新提交 2027-01-02。多源自动合并，和现有 AWAvenue 等重叠。

### [Kuroba-Sayuki/FuLing-AdRules](https://github.com/Kuroba-Sayuki/FuLing-AdRules)

窗口内 3 次提交，抽查时最新提交 2026-12-25。补充广告 SDK、弹窗和开屏域名。

### [privacy-protection-tools/anti-AD](https://github.com/privacy-protection-tools/anti-AD)

窗口内 11 次提交，抽查时最新提交 2027-01-02。中文 DNS 域名列表，仅用于交叉核对。

### [Cats-Team/AdRules](https://github.com/Cats-Team/AdRules)

窗口内 3 次提交，抽查时最新提交 2026-12-17。综合过滤清单，构建分支和默认分支频率可能不同。

### [AdguardTeam/AdguardFilters](https://github.com/AdguardTeam/AdguardFilters)

窗口内至少 100 次提交，抽查时最新提交 2027-01-01。按地区和服务核对网页广告，浏览器元素隐藏规则不能直接用于 App。

## 报告存档

每行链接对应当时的检查报告，按北京时间倒序排列。

- [2027-01-01 15:20](https://github.com/miketoryan/Shadowrocket-Fusion-Personal/blob/d00ab06421209731f27ea6fd2b3586ccb66c07c4/reports/status.md)　已检测变化，无需发布规则　217heidai-DNS-Lite
- [2026-12-31 14:57](https://github.com/miketoryan/Shadowrocket-Fusion-Personal/blob/f197dca094bb8f3712e615c9aef6855829c1d481/reports/status.md)　同步失败　AWAvenue、217heidai-DNS-Lite
- [2026-12-30 14:54](https://github.com/miketoryan/Shadowrocket-Fusion-Personal/blob/467ee88ce1b7742b110362c26598d4215adf130c/reports/status.md)　同步失败　217heidai-DNS-Lite
- [2026-12-29 15:28](https://github.com/miketoryan/Shadowrocket-Fusion-Personal/blob/13c82c6c75b7f3e9da714b96c19c3ae22e75c2da/reports/status.md)　同步失败　AWAvenue、217heidai-DNS-Lite
- [2026-12-28 15:03](https://github.com/miketoryan/Shadowrocket-Fusion-Personal/blob/69fc38396093bd8321dceb7755b15b74e5bac7ed/reports/status.md)　已检测变化，无需发布规则　217heidai-DNS-Lite
- [2026-12-27 23:12](https://github.com/miketoryan/Shadowrocket-Fusion-Personal/blob/7c6e393d7780d93692ccee211a25d54dd54c06f4/reports/status.md)　上游无变化　未记录文件变化
- [2026-12-27 22:49](https://github.com/miketoryan/Shadowrocket-Fusion-Personal/blob/8d07095bc9f893b5be68a8e874a3f944f220b484/reports/status.md)　有变化待审核　fmz200-exact-ad-domains
- [2026-12-27 14:07](https://github.com/miketoryan/Shadowrocket-Fusion-Personal/blob/03538d2cfd10e77179b13ffef0d41947721c5952/reports/status.md)　有变化待审核　AWAvenue
- [2026-12-26 14:19](https://github.com/miketoryan/Shadowrocket-Fusion-Personal/blob/78e12b8d45b633795773cd741dc61a4facfde846/reports/status.md)　有变化待审核　AWAvenue
- [2026-12-25 14:35](https://github.com/miketoryan/Shadowrocket-Fusion-Personal/blob/0a2e9ad95b78f367a733c9bc7221bd69b49d5b38/reports/status.md)　有变化待审核　未记录文件变化
- [2026-12-24 14:28](https://github.com/miketoryan/Shadowrocket-Fusion-Personal/blob/eaef539f92dd55f4088be3801af53a3dbb7ac3b8/reports/status.md)　有变化待审核　未记录文件变化
- [2026-12-23 14:19](https://github.com/miketoryan/Shadowrocket-Fusion-Personal/blob/56818852042e7298346b0d15ea9b5ebfd911c0fa/reports/status.md)　有变化待审核　未记录文件变化
- [2026-12-22 14:52](https://github.com/miketoryan/Shadowrocket-Fusion-Personal/blob/e26d6cf518141d4c226f820dcad1b4181b9a07d9/reports/status.md)　有变化待审核　未记录文件变化
- [2026-12-21 13:57](https://github.com/miketoryan/Shadowrocket-Fusion-Personal/blob/961bc63fd2331c9aec8d084b737f753c88bac736/reports/status.md)　有变化待审核　未记录文件变化
- [2026-12-20 13:23](https://github.com/miketoryan/Shadowrocket-Fusion-Personal/blob/d5fdc1dd1218db6fc8d3f3cd9fde80f8ad952f90/reports/status.md)　有变化待审核　fmz200-exact-ad-domains
- [2026-12-19 13:30](https://github.com/miketoryan/Shadowrocket-Fusion-Personal/blob/9b77d414beba84238a14614cb7c62e77a0bc3d13/reports/status.md)　有变化待审核　未记录文件变化
- [2026-12-18 13:40](https://github.com/miketoryan/Shadowrocket-Fusion-Personal/blob/e348dc70e81e64dcd8c66ae8eff0c6eabb4460a7/reports/status.md)　有变化待审核　未记录文件变化
- [2026-12-17 14:14](https://github.com/miketoryan/Shadowrocket-Fusion-Personal/blob/2780d9ad69ddb2de3b53a78b958fe44412ba68ac/reports/status.md)　有变化待审核　未记录文件变化
- [2026-12-16 19:49](https://github.com/miketoryan/Shadowrocket-Fusion-Personal/blob/f8448d30e8583908d1eb53495f96c6e55cb66816/reports/status.md)　有变化待审核　未记录文件变化
- [2026-12-16 03:41](https://github.com/miketoryan/Shadowrocket-Fusion-Personal/blob/5d8a27b7e68aea8ca6c773db48e41743069bcd1e/reports/status.md)　有变化待审核　未记录文件变化
- [2026-12-14 22:36](https://github.com/miketoryan/Shadowrocket-Fusion-Personal/blob/cbe8894084e60162e7713f9d19193d6532453d0a/reports/status.md)　有变化待审核　未记录文件变化
- [2026-12-13 21:39](https://github.com/miketoryan/Shadowrocket-Fusion-Personal/blob/db3a05c0aa1d527d86690cac0fad5f30b75999c5/reports/status.md)　有变化待审核　fmz200-exact-ad-domains
- [2026-12-12 22:56](https://github.com/miketoryan/Shadowrocket-Fusion-Personal/blob/f567a2ab3abbc89ac6dc1ef0ea183e0341ed7320/reports/status.md)　有变化待审核　未记录文件变化
- [2026-12-11 23:28](https://github.com/miketoryan/Shadowrocket-Fusion-Personal/blob/80b3b02a53ccba18cd5b5aede782650a3b79e673/reports/status.md)　有变化待审核　未记录文件变化
- [2026-12-10 22:38](https://github.com/miketoryan/Shadowrocket-Fusion-Personal/blob/c4efd37ea08d04ce4b9989a34505dd83dd88fc54/reports/status.md)　有变化待审核　fmz200-exact-ad-domains
- [2026-12-09 19:44](https://github.com/miketoryan/Shadowrocket-Fusion-Personal/blob/1cd680c6d7bc22287305de72996c759085da51c4/reports/status.md)　有变化待审核　未记录文件变化
- [2026-12-08 19:03](https://github.com/miketoryan/Shadowrocket-Fusion-Personal/blob/52545249085bdba8ad30b7f4c4eea3ad469a434e/reports/status.md)　有变化待审核　未记录文件变化
- [2026-12-07 16:40](https://github.com/miketoryan/Shadowrocket-Fusion-Personal/blob/e23e9ebdf0b2060b10bfb028bb3c5dd7ec164a43/reports/status.md)　有变化待审核　fmz200-exact-ad-domains
- [2026-12-06 15:53](https://github.com/miketoryan/Shadowrocket-Fusion-Personal/blob/ecaf1761177a20afb278c7edbff5418daaf73883/reports/status.md)　有变化待审核　未记录文件变化
- [2026-12-05 16:07](https://github.com/miketoryan/Shadowrocket-Fusion-Personal/blob/211c9d7d943546b4f8f788a6cbbb2698bec97eaf/reports/status.md)　有变化待审核　未记录文件变化
- [2026-12-04 09:15](https://github.com/miketoryan/Shadowrocket-Fusion-Personal/blob/e21ae28d1a006837556eb778ae2c4519b6886ce7/reports/status.md)　有变化待审核　未记录文件变化
- [2026-12-03 05:46](https://github.com/miketoryan/Shadowrocket-Fusion-Personal/blob/9c6c36e926f91066315bf6964009fc110b61c734/reports/status.md)　有变化待审核　AWAvenue
