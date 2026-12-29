# 广告规则自动同步状态

- **最近检查：** 2026-12-29 15:28（北京时间）
- **检查结果：** 同步失败
- **规则有效更新时间：** 2026-12-29 10:27
- **上游文件：** 10 个；发生变化 2 个
- **本次发布：** 0 条；因异常或校验失败暂缓 0 条
- **持续待审核：** 0 项；失败 1 项

每天北京时间 08:30 计划检查，GitHub 调度可能延迟。只有正式模块内容变化才刷新模块有效更新时间；单纯检查或待审核不会刷新。

[待审核与本次差异](interface-updates.md) · [完整检查明细](upstream-review.json)

## 各上游状态

| 上游 | 结果 | 规则变动 | 内容 SHA-256 |
|---|---|---|---|
| [AWAvenue](https://raw.githubusercontent.com/TG-Twilight/AWAvenue-Ads-Rule/main/AWAvenue-Ads-Rule.txt) | 检测到变化 | +0 / −0 | `1dcdc6138bf7` |
| [217heidai-DNS-Lite](https://raw.githubusercontent.com/217heidai/adblockfilters/dist/adblockdnslite.txt) | 检测到变化 | +0 / −0 | `c417cc85ded0` |
| [fmz200-exact-ad-domains](https://raw.githubusercontent.com/fmz200/wool_scripts/main/Shadowrocket/module/blockAds.srmodule) | 无变化 | +0 / −0 | `e26b5767922c` |
| [app2smile-bilibili-json](https://raw.githubusercontent.com/app2smile/rules/master/js/bilibili-json.js) | 无变化 | +0 / −0 | `748ad16a9253` |
| [app2smile-bilibili-proto](https://raw.githubusercontent.com/app2smile/rules/master/js/bilibili-proto.js) | 无变化 | +0 / −0 | `70fa7cf0e339` |
| [zirawell-umetrip-ads](https://raw.githubusercontent.com/zirawell/R-Store/main/Res/Scripts/AntiAd/umetrip.js) | 无变化 | +0 / −0 | `64db067778ac` |
| [app2smile QQ News](https://raw.githubusercontent.com/app2smile/rules/master/module/qqnews.sgmodule) | 无变化 | +0 / −0 | `dbc36baa324c` |
| [app2smile Tieba](https://raw.githubusercontent.com/app2smile/rules/master/module/tieba.sgmodule) | 无变化 | +0 / −0 | `b20d792a1f44` |
| [ddgksf Weibo Ads](https://raw.githubusercontent.com/ddgksf2013/Rewrite/master/AdBlock/WeiboAds.conf) | 无变化 | +0 / −0 | `9cc47e68231a` |
| [fmz200-taobao-script](https://raw.githubusercontent.com/fmz200/wool_scripts/main/Scripts/myBlockAds.js) | 无变化 | +0 / −0 | `4cf621004248` |

## 分类与变化

本次新增或变化待审 **0** 项，未处理 **0** 项。另有 26 条接口已由域名拦截，单独归档。

分类共 4403 条上游记录。直接采用 3，缩小范围后采用 12，已有对应处理 22，不采用 118，保留观察 4248。多条候选可能对应同一条本地规则。保留观察包含尚待判断的变化。

61 条后缀仅拦截了主机本身，未自动批准其子域。

## 失败原因

- Publication validation failed; generated module and timestamps were restored.
