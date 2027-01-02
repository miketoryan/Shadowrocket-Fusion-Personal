"""Content-bound local review decisions. Nothing here executes upstream code."""
from collections import Counter
from hashlib import sha256
import json
import re

LABELS = {"adopted": "直接采用", "adapted": "缩小范围后采用", "covered": "已有对应处理",
          "skip": "不采用", "watch": "保留观察"}
SPLASH = re.compile(r"splash|kaiping|getDeviceStartPage|开屏|launchad|adlaunch|startup[./]|startadv|flash-screen|welcomead", re.I)
APPS = {
    "豆瓣": r"douban|frodo|erebor", "B站": r"bilibili|biliapi|bilivideo|hdslb",
    "京东相关": r"jd\.com|360buy|jdcloud", "闲鱼": r"goofish|idlecommerce|idlehome",
    "高德": r"amap|gaode", "网易相关": r"music\.163|music\.126|netease",
    "联通": r"\.10010\.", "住这儿": r"onewo\.com|5th\.zone|4009515151\.com",
    "当当": r"dangdang|ddimg", "航旅纵横": "umetrip", "小宇宙": "xiaoyuzhou",
    "微信": r"weixin\.qq|security\.wechat", "百度网盘": r"pan\.baidu|baidupcs",
    "淘宝系": r"taobao\.com|cainiao", "酷狗": "kugou", "腾讯视频": "splashqqlive",
    "酷我": "kuwo", "微店": "weidian", "美图": "meitudata", "微博": "weibo",
}


def digest(text):
    return sha256(text.encode()).hexdigest()


def identity(item):
    # Same URL with different script bytes must not inherit an earlier decision.
    return digest(json.dumps([item[k] for k in ("source", "category", "line")] +
                             [item.get("sha256", "")], ensure_ascii=False))


def is_splash(item):
    return item['category'] != 'MITM' and bool(SPLASH.search(item['line'].replace("\\", "")))


def read_policy(root, enabled):
    if not enabled:
        return {}
    groups = json.loads((root / "tools/review_policy.json").read_text("utf-8"))
    result = {}
    for group in groups:
        if group["decision"] not in LABELS or not group["note"]:
            raise ValueError("Invalid review disposition")
        if group["decision"] in {"adopted", "adapted", "covered"} and not group.get("requires"):
            raise ValueError("Active local rule required for coverage")
        for token in group["ids"]:
            if not re.fullmatch("[0-9a-f]{64}", token) or token in result:
                raise ValueError("Invalid or duplicate review ID")
            result[token] = group
    return result


def archived(item, decisions, active):
    decision = decisions.get(identity(item))
    if not decision or not set(decision.get("requires", ())).issubset(active):
        return None
    return decision


def history_items(report):
    return report.get("pending", []) + report.get("review_archive", [])


def tag(item):
    if item["category"] == "MITM":
        return "解密清单"
    plain = item["line"].replace("\\", "")
    return next((name for name, pattern in APPS.items() if re.search(pattern, plain, re.I)), "其他")


def watch_note(item):
    if item.get("exact_only"):
        return "已拦截主机本身，子域未获批准"
    if is_splash(item):
        return "含开屏关键词，需核实实际请求和返回结构"
    if item["category"] == "Script body":
        return "上游脚本内容只监测，不自动替换"
    if item["category"] == "DOMAIN-SUFFIX":
        return "未批准扩大至子域，继续交叉核对"
    if item["category"] in {"DOMAIN", "DOMAIN-KEYWORD"}:
        return "未通过精确广告主机筛选，继续观察"
    if item["category"] == "MITM":
        return "上游整行解密列表，禁止批量追加"
    if item["category"] in {"Script", "Map Local", "URL Rewrite"}:
        if re.search(r"advert|[./_-]ads?[./_?]|popup|banner|开屏|广告", item["line"].replace(chr(92), ""), re.I):
            return "广告或弹层候选，需核对是否混入正常业务"
        return "需核实解密范围、数据结构或脚本行为"
    return item["reason"]


def classify(report, previous, decisions, module):
    """Preserve unresolved changes. Only an exact decision clears a new alert."""
    active = {digest(x.strip()) for x in module.splitlines() if x.strip() and not x.startswith("#")}
    old = {identity(x): x for x in history_items(previous)}
    migration = "review_archive" not in previous
    prior_pending = set() if migration else {identity(x) for x in previous.get("pending", [])}
    errors = {s['id'] for s in report['sources'] if s.get('error')}
    inbox, archive, changed = [], [], []
    for item in report["pending"]:
        token = identity(item)
        before = old.get(token)
        review = archived(item, decisions, active)
        retired = item["reason"].startswith("上游已删除")
        if retired:
            review = None
        kind = review["decision"] if review else "watch"
        note = review["note"] if review else watch_note(item)
        if retired:
            note = item["reason"]
        if token in decisions and not review and not retired:
            note = "本地对应处理已变更，需重新确认"
        was_closed = before and before.get("decision", "watch") != "watch"
        reopened = not review and (was_closed or (before and before.get("review_note") != note and token in decisions))
        fresh = before is None or reopened or (before and before["reason"] != item["reason"])
        if not review and not migration and before and before.get("review_note") != note:
            fresh = True
        if item["source"] in errors and before:
            fresh = False
        attention = not review and (retired or fresh or token in prior_pending)
        item.update(review_id=token, decision=kind, review_note=note, app=tag(item),
                    splash_candidate=is_splash(item), review_status="待审核" if attention else LABELS[kind])
        if fresh and attention:
            changed.append(token)
        (inbox if attention else archive).append(item)
    for row in inbox + archive:
        row["placement"] = placement(row)
    report.update(schema_version=3, pending=inbox, review_archive=archive, new_review_ids=changed)


def safe_preview(text, limit=114):
    text = " ".join(text.split()).replace(chr(96), "'")
    return text[:limit] + ("…" if len(text) > limit else "")


# Report hints only. Never use these labels as an approval signal.
PLACEMENTS = (
    ("非广告功能或敏感操作", r"水印|解锁|去更新|去升级|会员破解|login|passport|payment|checkout|去限制"),
    ("开屏", r"openscreen|openingbanner|app_start_page|launch_v2|开机广告|启动广告"),
    ("弹窗或插屏", r"popup|pop[-_]?window|弹窗|插屏|interstitial|popadvert"),
    ("评论区", r"评论区|comments?[/_.]|mix_comments|detail_comment"),
    ("悬浮窗", r"悬浮|浮窗|float[_-]?(?:layer|ad|window|ball)"),
    ("视频贴片", r"贴片|pre[_-]?roll|mid[_-]?roll|post[_-]?roll|videopre"),
    ("横幅或轮播", r"banner|横幅|轮播|carousel"),
    ("信息流或推荐", r"信息流|feed(?!back|ing)|timeline|推荐|recommend"),
    ("搜索或话题", r"热搜|话题|searchall|searchad|search_ad"),
    ("广告 SDK 或联盟", r"广告联盟|穿山甲|优量汇|adsdk|ad-sdk|pangolin-sdk|admob|doubleclick|gdt[.]qq|applovin|unityads|googlesyndication|adservice[.]google"),
    ("统计或追踪", r"analytics|tracking|telemetry|tracker|统计|埋点|umeng|appsflyer|monitor[.]|click[.]|log[.]|sensorsdata"),
    ("广告相关，位置不明", r"广告|advert|(?:^|[,./_-])ads?(?:[./,_-]|$)|adserver|adservice|adclick|adview|adimg|adapi|adnet|admob|adnxs"),
)


def placement(item):
    if item["category"] in {"MITM", "RULE-SET", "Script body", "USER-AGENT"}:
        return "复合规则或配置"
    line = item["line"].split("script-path=")[0].split(" data-type=")[0].replace("\\", "")
    if item["splash_candidate"] and SPLASH.search(line):
        return "开屏"
    for label, pattern in PLACEMENTS:
        if re.search(pattern, line, re.I):
            return label
    return "用途待核实"


def render(report):
    all_items = history_items(report)
    fresh = set(report["new_review_ids"])
    counts = Counter(x["decision"] for x in all_items)
    splash = [x for x in all_items if x["splash_candidate"]]
    head = (f"本次新增或变化待审 **{len(fresh)}** 项，未处理 **{len(report['pending'])}** 项。"
            f"另有 {len(report.get('covered_endpoints', []))} 条接口已由域名拦截，单独归档。\n\n"
            f"分类共 {len(all_items)} 条上游记录。"
            + "，".join(f"{name} {counts[key]}" for key, name in LABELS.items()) + "。"
            "多条候选可能对应同一条本地规则。保留观察包含尚待判断的变化。\n")
    rows = ["# 广告规则审核", "", f"北京时间 {report['checked_at']}", "", head,
            "## 新增或变化", ""]
    if not fresh:
        rows.append("本次没有新增待审项。")
    def describe(x):
        return (f"- **{x['app']} · {x['category']}**　{x['review_note']}\n\n"
                f"  {chr(96)}{safe_preview(x['line'])}{chr(96)}　编号 {x['review_id'][:12]}")
    rows.extend(describe(x) for x in report["pending"] if x['review_id'] in fresh)
    if report["pending"]:
        rows += ["", "## 仍待处理", "", "按上次变化时间排序，显示以前未处理的前 30 项。"]
        older = sorted((x for x in report["pending"] if x['review_id'] not in fresh),
                       key=lambda x:x['last_changed'], reverse=True)
        rows.extend(describe(x) for x in older[:30])
    rows += ["", "## 上游差异", ""]
    for c in report.get("changes", []):
        if c["added"] or c["removed"] or c["sha256"] != c.get("previous_sha256"):
            rows.append(f"- {c['source']}　新增 {len(c['added'])} 条，删除 {len(c['removed'])} 条。")
    if rows[-1] == "":
        rows.append("未检测到上游规则变化。")
    rows += ["", f"## 开屏关键词命中 {len(splash)} 项", "",
             "脚本名称也可能命中关键词，包括正常业务。归类按实际用途复核，不能按命中数推算广告数。"]
    for kind, name in LABELS.items():
        group = [x for x in splash if x["decision"] == kind]
        if group:
            rows += ["", "<details>", f"<summary>{name}（{len(group)} 项）</summary>", ""]
            rows.extend(describe(x) for x in group)
            rows += ["", "</details>"]
    watched = [x for x in all_items if x["decision"] == "watch"]
    rows += ["", "## 观察项按场景初筛", "",
             "每条记录按关键词归入一个主类。不同来源可能重复，命中页面名不代表含广告。分类只用于审核，不会自动放行。",
             "完整 JSON 的 placement 字段可按下列名称筛选。开屏统计排除仅脚本地址命中并补充部分启动接口。", ""]
    counts_by_scene = Counter(placement(x) for x in watched)
    for label, count in counts_by_scene.most_common():
        rows.append(f"- {label}　{count} 条")
    rows += ["", "## 观察项按类型统计", ""]
    counts_by_kind = Counter(x["category"] for x in all_items if x["decision"] == "watch")
    rows.extend(f"- {cat}　{n} 项" for cat, n in counts_by_kind.most_common())
    for kind in ("adopted", "adapted", "covered", "skip"):
        group = [x for x in all_items if x["decision"] == kind]
        if group:
            rows += ["", "<details>", f"<summary>{LABELS[kind]}（{len(group)} 条上游记录）</summary>", ""]
            rows.extend(describe(x) for x in group)
            rows += ["", "</details>"]
    rows += ["", "## 常用应用", "", "按主机或接口关键词估算，关联应用可能合并。"]
    for name in APPS:
        group = [x for x in all_items if x["app"] == name]
        if group:
            c = Counter(x["decision"] for x in group)
            rows += ["", f"- **{name}**　" + "，".join(f"{v} {c[k]}" for k, v in LABELS.items() if c[k])]
    rows += ["", "## 核查记录", "",
             "[完整 JSON 清单](upstream-review.json) 中 pending 为未处理项，review_archive 为已分类记录，"
             "covered_endpoints 为域名已拦截的接口，changes 保留上游增删。复制编号前缀即可搜索。",
             "", "上游内容改变或本地依据失效时重新评估。观察项持续比对，未自动启用脚本或 HTTPS 解密。"]
    if report["errors"]:
        rows += ["", "## 检查异常", "", "请查看[状态报告](status.md)，失败来源沿用上次记录。"]
    return head, "\n".join(rows) + "\n"
