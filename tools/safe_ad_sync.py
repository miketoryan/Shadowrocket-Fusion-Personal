#!/usr/bin/env python3
"""Observe every configured upstream file; publish only approved ad rules."""
from __future__ import annotations

import argparse
import extended_ads
import time
import urllib.error
import review_queue as queue
import hashlib
import json
import os
import re
import sys
import urllib.parse
import urllib.request
from collections import Counter
from functools import lru_cache
from datetime import datetime, timedelta, timezone
from pathlib import Path

from fusion import normalize_host, safe_ad_domain, verify_source_url
from validate_personal_rules import PROFILE, sections, validate

ROOT = Path(__file__).resolve().parents[1]
BEGIN = "# BEGIN DAILY SAFE AD DOMAINS"
END = "# END DAILY SAFE AD DOMAINS"
REWRITE_BEGIN = "# BEGIN REVIEWED UPSTREAM AD INTERFACES"
REWRITE_END = "# END REVIEWED UPSTREAM AD INTERFACES"
HISTORY_MARKER = "<!-- EFFECTIVE_UPDATES_START -->"
BT = chr(96)
STATUS_LABELS = {
    "no_upstream_changes": "上游无变化",
    "observed_no_publish": "已检测变化，无需发布规则",
    "auto_updated": "已自动更新",
    "review_required": "有变化待审核",
    "sync_failed": "同步失败",
}
SIMPLE = re.compile(r"^(DOMAIN|DOMAIN-SUFFIX)\s*,\s*([^,\s]+)\s*,\s*REJECT(?:\s*,(.*))?$", re.I)
FLAGS = {"extended-matching", "pre-matching"}
LIMIT_BYTES = 1024 * 1024


def sha(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def canonical(line):
    match = SIMPLE.fullmatch(line.strip())
    if match:
        flags = sorted(s.strip() for s in (match[3] or "").split(",") if s.strip())
        return ",".join([match[1].upper(), match[2].lower(), "REJECT", *flags])
    return line.strip()


def inventory(text, kind="module"):
    if kind == "script":
        return []
    found, section = {}, "Other"
    aliases = {"rewrite_local": "URL Rewrite", "mitm": "MITM"}
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith(("#", "//", ";")):
            continue
        if line.startswith("[") and line.endswith("]"):
            section = aliases.get(line[1:-1].lower(), line[1:-1])
            continue
        if line.startswith("hostname"):
            category = "MITM"
        elif "script-path=" in line or " url script-" in line:
            category = "Script"
        elif line.startswith(("http-request", "http-response")):
            category = "Script"
        elif section in {"Body Rewrite", "Map Local"}:
            category = section
        elif line.startswith(("^http", "https?:", "http:")):
            category = "URL Rewrite"
        elif section == "Rule":
            category = line.split(",", 1)[0].upper()
        else:
            category = section
        item = {"category": category, "line": line}
        found[key(item)] = item
    return [found[k] for k in sorted(found)]


def key(item):
    return item["category"] + "\n" + canonical(item["line"])


def source_list(config):
    sources = []
    for item in config["controlled_sources"]:
        if item.get("enabled"):
            verify_source_url(item)
            sources.append({**item, "kind": "module", "auto": True})
    for item in config.get("pinned_scripts", []):
        sources.append({
            **item, "kind": "script", "auto": False,
            "url": f"https://raw.githubusercontent.com/{item['repository']}/{item['branch']}/{item['path']}",
        })
    for item in config.get("watch_only", []):
        sources.append({**item, "id": item.get("id") or item["name"],
                        "kind": item.get("kind", "module"), "auto": False})
    for item in config.get("upstream_scripts", []):
        sources.append({**item, "kind": "script", "auto": False})
    if len({s["id"] for s in sources}) != len(sources):
        raise ValueError("Duplicate upstream source ID")
    for item in sources:
        parsed = urllib.parse.urlsplit(item["url"])
        if parsed.scheme != "https" or parsed.netloc != "raw.githubusercontent.com" or parsed.username:
            raise ValueError(f"Unapproved upstream URL: {item['id']}")
    return sources


def fetch_text(url):
    request = urllib.request.Request(url, headers={"User-Agent": "Shadowrocket-UpstreamSync/2"})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(request, timeout=15) as response:
                if response.status != 200 or urllib.parse.urlsplit(response.url).netloc != "raw.githubusercontent.com":
                    raise ValueError("Unexpected upstream response")
                payload = response.read(extended_ads.LIMIT + 1)
            break
        except OSError as err:
            if attempt == 2 or (isinstance(err, urllib.error.HTTPError) and err.code not in (408, 429, 500, 502, 503, 504)):
                raise
            time.sleep(2 ** attempt)
    if len(payload) > extended_ads.LIMIT:
        raise ValueError("Upstream exceeds size budget")
    return payload.decode("utf-8")


def evidence_domains(text, minimum, maximum):
    # Only simple ABP domain-block entries; exceptions and modifiers are never evidence.
    domains = set()
    for line in text.splitlines():
        match = re.fullmatch(r"\|\|([a-zA-Z0-9.-]+)\^", line.strip())
        if match:
            host = normalize_host(match[1])
            if host: domains.add(host)
    if not minimum <= len(domains) <= maximum:
        raise ValueError(f"交叉来源域名数量异常: {len(domains)}")
    exceptions = set(re.findall(r"(?m)^@@\|\|([\w.-]+)\^", text.lower()))
    return {host for host in domains if not evidence_for(host, exceptions)}


def evidence_for(host, domains):
    # ABP ||domain^ covers subdomains; only publish the exact candidate host.
    labels = host.split(".")
    return any(".".join(labels[i:]) in domains for i in range(len(labels) - 1))


@lru_cache(maxsize=3)
def rule_index(module):
    # Index each local version once, never evaluate regexes supplied by a feed.
    exact, suffix, by_section = set(), set(), {}
    for section, lines in sections(module).items():
        by_section[section] = {canonical(line) for line in lines}
        if section == "Rule":
            for line in lines:
                match = SIMPLE.fullmatch(line)
                if match:
                    (exact if match[1].upper() == "DOMAIN" else suffix).add(match[2].lower())
    return exact, suffix, by_section


def covered(item, module):
    exact, suffix, by_section = rule_index(module)
    match = SIMPLE.fullmatch(item["line"])
    if not match:
        return canonical(item["line"]) in by_section.get(item["category"], ())
    kind, host = match[1].upper(), match[2].lower()
    return (kind == "DOMAIN" and host in exact) or evidence_for(host, suffix)


def blocked_endpoint_host(item, module):
    # A literal, anchored host followed by a slash cannot serve an HTTP body
    # when [Rule] already rejects that host. Do not infer regex equivalence.
    if item["category"] not in {"Map Local", "URL Rewrite"}:
        return None
    line = item["line"].split(" ", 1)[0]
    for scheme in (r"^https?:\/\/", r"^https:\/\/", r"^http:\/\/"):
        if line.startswith(scheme):
            raw, slash, _ = line[len(scheme):].partition(r"\/")
            host = normalize_host(raw.replace(r"\.", "."))
            if slash and host and raw == host.replace(".", r"\.") and covered(
                    {"line": "DOMAIN," + host + ",REJECT"}, module):
                return host
    return None


def sensitive_host(host):
    return any(re.search(r"bank|pay|wallet|login|auth|security|^sso$|^api\d*$", part)
               for part in host.split("."))


def narrowed_host(item, primary, extra):
    # A suffix is never automatically enabled here, only its literal apex.
    match = SIMPLE.fullmatch(item["line"])
    if not match or item["category"] != "DOMAIN-SUFFIX" or match[1] != "DOMAIN-SUFFIX" or match[3]:
        return None
    host = normalize_host(match[2])
    if not host or host != match[2] or host not in primary or host not in extra:
        return None
    labels = host.split(".")
    if len(labels) < 3 or labels[0] not in {"ad", "ads", "adx", "adse", "adserver", "adcdn", "adlaunch", "adtrack", "adx-open-service"}:
        return None
    if not safe_ad_domain(host) or sensitive_host(host):
        return None
    return host


def supplemental_domains(entry, fetch):
    parsed = urllib.parse.urlsplit(entry["url"])
    if parsed.scheme != "https" or parsed.netloc != "raw.githubusercontent.com":
        raise ValueError("Invalid supplemental list URL")
    raw = fetch(entry["url"])
    if len(raw.encode()) > int(entry["max_bytes"]):
        raise ValueError("Supplemental list too large")
    domains = evidence_domains(raw, entry["min_domains"], entry["max_domains"])
    return domains, sha(raw)


def eligible(item, source, policy):
    """An exact approval permits that exact rule, never an expanded URL pattern."""
    match = SIMPLE.fullmatch(item["line"])
    if match:
        kind, host = match[1].upper(), normalize_host(match[2])
        flags = {s.strip() for s in (match[3] or "").split(",") if s.strip()}
        if not host or not flags <= FLAGS:
            return None, "域名或规则参数需要审核"
        if kind == "DOMAIN" and ((safe_ad_domain(host) and not sensitive_host(host)) or host in policy.get("exact_allowlist", [])):
            return f"DOMAIN,{host},REJECT,extended-matching,pre-matching", None
        if kind == "DOMAIN-SUFFIX" and host in policy.get("suffix_allowlist", []):
            return f"DOMAIN-SUFFIX,{host},REJECT,extended-matching,pre-matching", None
        return None, "受保护域名或未经审核的后缀规则"
    if item["category"] == "URL Rewrite":
        for entry in policy.get("reviewed_rewrites", []):
            if entry["source"] == source["id"] and entry["upstream"] == item["line"]:
                if " - " not in entry["publish"] or entry["publish"].split(" - ")[1] not in {"reject", "reject-dict", "reject-200"}:
                    raise ValueError("Approved interface must use a fixed reject action")
                re.compile(entry["publish"].split(" - ")[0])
                return entry["publish"], None
        return None, "广告接口路径或动作需要审核"
    if item["category"] in {"Script", "MITM", "Body Rewrite", "Map Local"}:
        return None, "脚本、响应处理或 HTTPS 解密范围需要审核"
    return None, "不属于可自动导入的规则类型"


def add_block(module, begin, end, lines, section):
    if module.count(begin) != module.count(end) or module.count(begin) > 1:
        raise ValueError("Managed block markers are unbalanced")
    if not lines:
        return module
    if begin in module:
        head, rest = module.split(begin, 1)
        body, tail = rest.split(end, 1)
        existing = [s for s in body.splitlines() if s and not s.startswith("#")]
        return head + begin + "\n" + "\n".join(existing + lines) + "\n" + end + tail
    if module.count(section) != 1:
        raise ValueError(f"Missing or duplicate {section}")
    return module.replace(section, section + "\n\n" + begin + "\n" + "\n".join(lines) + "\n" + end, 1)


def check_batch_growth(candidates, module, policy):
    """Pause a suspicious whole batch; never slice otherwise eligible changes."""
    floor = int(policy.get("unusual_additions_floor", 50))
    growth = float(policy.get("unusual_growth_ratio", 0.25))
    current = sections(module)
    count = len(current.get("Rule", [])) + len(current.get("URL Rewrite", []))
    if len(candidates) > floor and len(candidates) > max(count, 1) * growth:
        raise ValueError(f"异常批量新增 {len(candidates)} 条，现有规则 {count} 条；整批暂停，需核对上游和审批范围")


def validate_candidate(root, module):
    errors = validate((root / PROFILE).read_text("utf-8"), module)
    if errors:
        raise ValueError("; ".join(errors))


def update_metadata(root, module, applied, stamp):
    module = re.sub(r"(?m)^#!desc=仓库更新时间：.*$", f"#!desc=仓库更新时间：{stamp}", module, count=1)
    readme = (root / "README.md").read_text("utf-8")
    readme = re.sub(r"(?m)^- \*\*最近更新时间：\*\* .*$", f"- **最近更新时间：** {stamp}", readme, count=1)
    readme = re.sub(r"(?m)^- \*\*最近实质更新：\*\* .*$",
                    f"- **最近实质更新：** {stamp}（自动同步 {len(applied)} 条已审核广告规则）", readme, count=1)
    history = (root / "CHANGELOG.md").read_text("utf-8")
    if history.count(HISTORY_MARKER) != 1:
        raise ValueError("Substantive-update history marker missing or duplicated")
    details = "\n".join("- " + BT + item["published"] + BT + "（来源：" + "、".join(item.get("evidence", [item["source"]])) + "）" for item in applied)
    entry = (f"\n\n## {stamp}（北京时间）｜自动同步 {len(applied)} 条已审核广告规则\n\n"
             "**类型：** 精确域名及显式批准的后缀/广告接口同步。脚本与解密变更只进入待审核清单。\n\n"
             + details + "\n\n离线检查不代表手机端已验证。\n")
    history = history.replace(HISTORY_MARKER, HISTORY_MARKER + entry, 1)
    return module, readme, history


def read_json(path, default):
    return json.loads(path.read_text("utf-8")) if path.exists() else default


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", "utf-8")
    temporary.replace(path)


def write_reports(root, report, state):
    reports = root / "reports"
    reports.mkdir(parents=True, exist_ok=True)
    label = STATUS_LABELS[report["status"]]
    module = (root / "Module.sgmodule").read_text("utf-8")
    stamp = re.search(r"(?m)^#!desc=仓库更新时间：(.*)$", module)
    counts = Counter(item["category"] for item in report["pending"])
    summary = (
        "# 广告规则自动同步状态\n\n"
        f"- **最近检查：** {report['checked_at']}（北京时间）\n"
        f"- **检查结果：** {label}\n"
        f"- **规则有效更新时间：** {stamp[1] if stamp else '未设置'}\n"
        f"- **上游文件：** {len(report['sources'])} 个；发生变化 {sum(s.get('changed', False) for s in report['sources'])} 个\n"
        f"- **本次发布：** {len(report['applied'])} 条；因异常或校验失败暂缓 {len(report['deferred'])} 条\n"
        f"- **持续待审核：** {len(report['pending'])} 项；失败 {len(report['errors'])} 项\n\n"
        "每天北京时间 08:30 计划检查，GitHub 调度可能延迟。"
        "只有正式模块内容变化才刷新模块有效更新时间；单纯检查或待审核不会刷新。\n\n"
        "[待审核与本次差异](interface-updates.md) · [完整检查明细](upstream-review.json)\n\n"
        "## 各上游状态\n\n| 上游 | 结果 | 规则变动 | 内容 SHA-256 |\n|---|---|---|---|\n"
    )
    for source in report["sources"]:
        outcome = "失败" if source.get("error") else "首次建立基线" if source.get("baseline") else "清单相同，文件有变" if source.get("same_inventory") else "仅注释或格式" if source.get("metadata_only") else "检测到变化" if source.get("changed") else "无变化"
        delta = f"+{source.get('added', 0)} / −{source.get('removed', 0)}" if "added" in source and not source.get("baseline") else "—"
        summary += f"| [{source['id']}]({source['url']}) | {outcome} | {delta} | {BT}{source.get('sha256', '')[:12]}{BT} |\n"
    for source in report["sources"]:
        if source.get("warning"):
            summary += "\n- " + source["warning"] + "\n"
    optional = [s for s in report["sources"] if s.get("tier")]
    if optional:
        summary += (f"\n## 扩展监控\n\n专项与补充共 {len(optional)} 份，首次建档 {sum(bool(x.get('baseline') and not x.get('error')) for x in optional)} 份，"
                    f"仅注释或格式 {sum(bool(x.get('metadata_only')) for x in optional)} 份，"
                    f"读取异常 {sum(bool(x.get('error')) for x in optional)} 份。专项增删数仅计跟踪的接口和精确域名。脚本按正文摘要比对，补充库仅比对文件。\n")
    exact_only = sum(bool(i.get("exact_only")) for i in queue.history_items(report))
    if "review_archive" in report:
        highlights, detail = queue.render(report)
        summary += "\n## 分类与变化\n\n" + highlights
        summary += f"\n{exact_only} 条后缀仅拦截了主机本身，未自动批准其子域。\n"
    else:
        summary += f"\n已由域名拦截覆盖的接口共 {len(report.get('covered_endpoints', []))} 项。\n"
    if report["errors"]:
        summary += "\n## 失败原因\n\n" + "\n".join("- " + e for e in report["errors"]) + "\n"
    if optional:
        # Keep only the most recent result per run. A validator rollback replaces that run.
        runs = state.setdefault("runs", [])
        if report.get("run_key"):
            runs[:] = [r for r in runs if r["key"] != report["run_key"]]
            runs.append(dict(key=report["run_key"], stamp=report["checked_at"],
                             changed=sum(bool(x.get("changed")) for x in report["sources"]),
                             published=len(report["applied"]), new=len(report.get("new_review_ids", [])),
                             failed=bool(report["errors"]), warnings=sum(bool(x.get("warning")) for x in report["sources"])))
            del runs[:-30]
        if runs:
            summary += (f"\n## 最近 {len(runs)} 次自动检查\n\n"
                        f"文件变化 {sum(bool(r['changed']) for r in runs)} 次，新增或重开待审 {sum(r['new'] for r in runs)} 条次，"
                        f"发布 {sum(bool(r['published']) for r in runs)} 次，共 {sum(r['published'] for r in runs)} 条，"
                        f"失败 {sum(r['failed'] for r in runs)} 次，含警告 {sum(bool(r['warnings']) for r in runs)} 次。"
                        "仅统计升级后留档的运行，手动改动不计入。\n")
    write_json(reports / "upstream-state.json", state)
    write_json(reports / "upstream-review.json", report)
    (reports / "status.md").write_text(summary, "utf-8")
    if "review_archive" not in report:
        detail = "# 上游待审清单\n\n详见 [完整检查明细](upstream-review.json)。\n"
        for category, count in sorted(counts.items()):
            detail += f"\n- {category}（{count} 项待审核）"
    (reports / "interface-updates.md").write_text(detail, "utf-8")
    action_summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if action_summary:
        with open(action_summary, "a", encoding="utf-8") as stream:
            stream.write(summary)


def run(root, config, fetch=fetch_text, check=validate_candidate, stamp=None):
    stamp = stamp or datetime.now(timezone(timedelta(hours=8))).strftime("%Y-%m-%d %H:%M")
    report = {"schema_version": 2, "checked_at": stamp, "status": "no_upstream_changes",
              "sources": [], "applied": [], "pending": [], "deferred": [], "errors": []}
    state = read_json(root / "reports/upstream-state.json", {"schema_version": 2, "sources": {}})
    previous = state.get("sources", {})
    next_sources = dict(previous)
    old_module = (root / "Module.sgmodule").read_text("utf-8")
    policy = config.get("sync_policy", {})
    candidates, attempted, pending_keys = [], set(), set()
    previous_report = read_json(root / "reports/upstream-review.json", {})
    prior_by_line = {(i["source"], key(i)): i for i in queue.history_items(previous_report)}
    use_queue = policy.get("content_review", False)
    decisions = queue.read_policy(root, use_queue)
    ledger = state.get("pending_ledger", {})
    old_ledger = dict(ledger)
    cross = policy.get("cross_reference")
    evidence = set()
    if cross:
        try:
            parsed = urllib.parse.urlsplit(cross["url"])
            if parsed.scheme != "https" or parsed.netloc != "raw.githubusercontent.com" or parsed.username:
                raise ValueError("交叉来源地址不受信任")
            blob = fetch(cross["url"])
            if len(blob.encode("utf-8")) > int(cross.get("max_bytes", LIMIT_BYTES)):
                raise ValueError("交叉来源文件过大")
            evidence = evidence_domains(blob, int(cross["min_domains"]), int(cross["max_domains"]))
            report["sources"].append({"id":cross["id"], "url":cross["url"], "kind":"evidence", "sha256":sha(blob), "changed":sha(blob) != state.get("evidence_sha256"), "baseline":not bool(state.get("evidence_sha256"))})
        except Exception as error:
            report["errors"].append(f"交叉来源 {cross.get('id')}：{type(error).__name__}: {error}")
            report["sources"].append({"id":cross.get("id"), "url":cross.get("url"), "kind":"evidence", "error":str(error)})

    extra = policy.get("supplemental_reference")
    extra_domains = set()
    extra_hash = state.get("supplemental_sha256")
    report["covered_endpoints"] = []
    if extra:
        status = {"id": extra["id"], "url": extra["url"], "kind": "supplemental"}
        try:
            extra_domains, digest = supplemental_domains(extra, fetch)
            status.update(changed=digest != extra_hash, baseline=not extra_hash, sha256=digest)
            extra_hash = digest
        except Exception as error:
            # Do not make existing two-source updates depend on an optional list.
            status["error"] = str(error)
            status["warning"] = "补充来源不可用，暂停后缀提取，保留原有同步策略"
        report["sources"].append(status)

    def pending(source, item, reason, **extra):
        identity = (source, key(item), reason)
        if identity not in pending_keys:
            pending_keys.add(identity)
            ledger_key = sha(source + "\n" + key(item) + "\n" + reason)
            before = old_ledger.get(ledger_key, {})
            if not before and use_queue:
                before = prior_by_line.get((source, key(item)), {})
            seen = before.get("first_seen", stamp)
            changed = before.get("last_changed", stamp)
            signature = extra.get("sha256")
            if before and signature and signature != before.get("signature"): changed = stamp
            ledger[ledger_key] = {"first_seen":seen, "last_changed":changed, "signature":signature, "status":"待审核"}
            report["pending"].append({"source": source, **item, "reason": reason, "first_seen":seen, "last_changed":changed, "review_status":"待审核", **extra})

    for source in source_list(config):
        sid = source["id"]
        prior = previous.get(sid, {})
        item_status = {"id": sid, "url": source["url"], "kind": source["kind"]}
        try:
            content = fetch(source["url"])
            size = len(content.encode("utf-8"))
            if not content.strip() or size > int(source.get("max_bytes", LIMIT_BYTES)):
                raise ValueError("Empty or unexpectedly large upstream")
            if len(content.splitlines()) > int(source.get("max_source_lines", 20000)):
                raise ValueError("Upstream exceeds line budget")
            if content.lstrip().lower().startswith(("<!doctype html", "<html")):
                raise ValueError("Upstream returned an HTML page")
            current_items = inventory(content, source["kind"])
            old_items = prior.get("items", [])
            current = {key(x): x for x in current_items}
            old = {key(x): x for x in old_items}
            if source["auto"]:
                count = sum(1 for x in current_items if x["category"] == "DOMAIN" and SIMPLE.fullmatch(x["line"]))
                if not int(source["min_exact_rules"]) <= count <= int(source["max_exact_rules"]):
                    raise ValueError(f"Unexpected source shape: {count} exact rules")
                if old and len(current) < len(old) * float(policy.get("min_inventory_ratio", 0.5)):
                    raise ValueError("Upstream inventory shrank unexpectedly")
            fingerprint = sha(content)
            changed = fingerprint != prior.get("sha256")
            if prior and changed and source["kind"] != "script" and old.keys() == current.keys():
                item_status["same_inventory"] = True
            retired = {key(x): x for x in prior.get("retired", [])}
            retired.update({k: old[k] for k in old.keys() - current.keys()})
            retired = {k: x for k, x in retired.items() if k not in current}
            next_sources[sid] = {
                "sha256": fingerprint, "url": source["url"], "kind": source["kind"],
                "items": current_items, "retired": list(retired.values()),
                "approved_sha256": source.get("reviewed_sha256") or prior.get("approved_sha256"),
                "last_success": stamp,
            }
            item_status.update(sha256=fingerprint, changed=changed, baseline=not bool(prior),
                               added=len(current.keys() - old.keys()), removed=len(old.keys() - current.keys()))
            report.setdefault("changes", []).append({
                "source": sid, "baseline": not bool(prior), "previous_sha256": prior.get("sha256"),
                "sha256": fingerprint, "inventory_count": len(current),
                "added": [current[k] for k in sorted(current.keys() - old.keys())] if prior else [],
                "removed": [old[k] for k in sorted(old.keys() - current.keys())],
            })
            if source["kind"] == "script":
                if fingerprint != next_sources[sid]["approved_sha256"]:
                    pending(sid, {"category": "Script body", "line": source["url"]},
                            "上游脚本内容尚未审核；不自动替换本地脚本",
                            sha256=fingerprint, previous_sha256=prior.get("sha256"))
            for item in current_items:
                # Decisions cannot insert any code. A changed requirement reopens review.
                token = queue.identity(dict(item, source=sid))
                if token in decisions and decisions[token]["decision"] != "watch":
                    pending(sid, item, "按本地审核记录处理")
                    continue
                if covered(item, old_module):
                    continue
                blocked = blocked_endpoint_host(item, old_module)
                if blocked:
                    report["covered_endpoints"].append({"source": sid, **item, "blocked_host": blocked})
                    continue
                if not source["auto"]:
                    pending(sid, item, "参考上游变化；不自动导入脚本或解密配置")
                    continue
                publish, reason = eligible(item, source, policy)
                narrow = None
                if not publish:
                    # The broader suffix remains reviewable even if its exact host is blocked.
                    pending(sid, item, reason)
                    narrow = narrowed_host(item, evidence, extra_domains)
                    if not narrow:
                        continue
                    publish = f"DOMAIN,{narrow},REJECT,extended-matching,pre-matching"
                domain_match = SIMPLE.fullmatch(item["line"])
                if cross and domain_match and domain_match[1].upper() == "DOMAIN" and domain_match[2].lower() not in policy.get("exact_allowlist", []):
                    if not evidence_for(domain_match[2].lower(), evidence):
                        pending(sid, item, "缺少第二来源交叉收录，暂不自动发布", evidence_source=cross["id"])
                        continue
                target = {**item, "line": publish}
                if covered(target, old_module) or publish in attempted:
                    continue
                attempted.add(publish)
                if narrow:
                    candidates.append({"source": sid, **item, "category": "DOMAIN", "published": publish,
                                       "evidence": [sid, cross["id"], extra["id"]]})
                    continue
                candidates.append({"source": sid, **item, "published": publish,
                                   "evidence": [sid] + ([cross["id"]] if cross and domain_match and domain_match[1].upper() == "DOMAIN" and evidence_for(domain_match[2].lower(), evidence) else [])})
            for item in retired.values():
                former = SIMPLE.fullmatch(item["line"])
                if covered(item, old_module) or (former and former[1] == "DOMAIN-SUFFIX" and former[2] in rule_index(old_module)[0]):
                    pending(sid, item, "上游已删除；本地仍在使用，需确认后再移除")
        except Exception as error:
            item_status["error"] = f"{type(error).__name__}: {error}"
            if source["auto"]:
                report["errors"].append(sid + ": " + item_status["error"])
            else:
                item_status["warning"] = sid + " 观察来源异常，保留上次记录"
            report["covered_endpoints"].extend(
                x for x in previous_report.get("covered_endpoints", []) if x["source"] == sid)
            for item in queue.history_items(previous_report):
                if item["source"] == sid:
                    pending(sid, {"category": item["category"], "line": item["line"]}, item["reason"],
                            **{k: item[k] for k in ("sha256", "previous_sha256", "evidence_source") if k in item})
        report["sources"].append(item_status)

    def approve_extension(sid, host, item):
        if (not cross or not extra or host not in evidence or host not in extra_domains
                or normalize_host(host) != host or len(host.split(".")) < 3
                or not safe_ad_domain(host) or sensitive_host(host)
                or any(host == x or host.endswith("." + x) for x in
                       ("spotify.com", "x.com", "twitter.com", "10010.com", "goofish.com", "amap.com"))
                or queue.identity(dict(item, source=sid)) in decisions):
            return False
        publish = f"DOMAIN,{host},REJECT,extended-matching,pre-matching"
        if publish not in attempted:
            attempted.add(publish)
            candidates.append(dict(item, source=sid, published=publish,
                                   evidence=[sid, cross["id"], extra["id"], "anti-AD"]))
        return True

    entries = config.get("extended_sources", [])
    if entries:
        report["run_key"] = os.environ.get("GITHUB_RUN_ID") or stamp
    ids = [x["id"] for x in entries + report["sources"]]
    if len(ids) != len(set(ids)):
        raise ValueError("Duplicate upstream ID")
    extensions = extended_ads.update(entries, state.get("extensions", {}), fetch, stamp,
        report, pending, queue.history_items(previous_report), approve_extension,
        lambda row: covered(row, old_module), evidence_domains)
    for status in report["sources"]:
        if status.get("baseline"):
            status["changed"] = False
    chosen = candidates
    try:
        if report["errors"]:
            raise ValueError("关键上游或交叉来源检查失败，整批暂停发布")
        check_batch_growth(chosen, old_module, policy)
        proposal = add_block(old_module, BEGIN, END,
                             [x["published"] for x in chosen if x["category"] in {"DOMAIN", "DOMAIN-SUFFIX"}],
                             "[Rule]")
        proposal = add_block(proposal, REWRITE_BEGIN, REWRITE_END,
                             [x["published"] for x in chosen if x["category"] == "URL Rewrite"],
                             "[URL Rewrite]")
        if proposal != old_module:
            check(root, proposal)
            module, readme, history = update_metadata(root, proposal, chosen, stamp)
            (root / "Module.sgmodule").write_text(module, "utf-8")
            (root / "README.md").write_text(readme, "utf-8")
            (root / "CHANGELOG.md").write_text(history, "utf-8")
            report["applied"] = chosen
    except Exception as error:
        report["errors"].append("Publication blocked: " + str(error))
        report["deferred"] = chosen + report["deferred"]
    active = (root / "Module.sgmodule").read_text("utf-8")
    for candidate in report["pending"]:
        match = SIMPLE.fullmatch(candidate["line"])
        if match and match[1] == "DOMAIN-SUFFIX" and match[2] in rule_index(active)[0]:
            candidate["exact_only"] = True
    if use_queue:
        queue.classify(report, previous_report, decisions, active)
        for item in queue.history_items(report):
            ledger_key = sha(item["source"] + "\n" + key(item) + "\n" + item["reason"])
            ledger[ledger_key]["status"] = item["review_status"]
    if report["errors"]:
        report["status"] = "sync_failed"
    elif report["applied"]:
        report["status"] = "auto_updated"
    elif report["deferred"] or (report["pending"] and (not use_queue or report["new_review_ids"])):
        report["status"] = "review_required"
    elif any(s.get("changed") for s in report["sources"]):
        report["status"] = "observed_no_publish"
    write_reports(root, report, {"schema_version": 2, "runs": state.get("runs", []), "sources": next_sources, "pending_ledger": ledger, "extensions": extensions,
                                 "supplemental_sha256": extra_hash, "evidence_sha256": sha(blob) if cross and evidence else state.get("evidence_sha256")})
    return report


def record_failure(root, reason):
    report = read_json(root / "reports/upstream-review.json",
                       {"schema_version": 2, "sources": [], "pending": [], "deferred": [], "applied": [], "errors": []})
    run_id = os.environ.get("GITHUB_RUN_ID")
    if run_id and report.get("run_key") != run_id:
        report.update(run_key=run_id, applied=[], new_review_ids=[])
    report.update(status="sync_failed", checked_at=datetime.now(timezone(timedelta(hours=8))).strftime("%Y-%m-%d %H:%M"))
    report["errors"].append(reason)
    # A stale local script version blocks publication even with no upstream additions.
    module = (root / "Module.sgmodule").read_text("utf-8")
    prefix = "https://raw.githubusercontent.com/miketoryan/Shadowrocket-Fusion-Personal/main/scripts/"
    for name, version in re.findall(re.escape(prefix) + r"([\w.-]+\.js)(?:\?v=([^,\s]+))?", module):
        path = root / "scripts" / name
        if not path.is_file():
            report["errors"].append(f"本地脚本缺失：{name}")
        else:
            expected = sha(path.read_text("utf-8").rstrip())[:16]
            if version != expected:
                report["errors"].append(f"本地脚本版本不符：{name}，应为 {expected}")
    report["deferred"] = report.get("applied", []) + report.get("deferred", [])
    report["applied"] = []
    write_reports(root, report, read_json(root / "reports/upstream-state.json", {"schema_version": 2, "sources": {}}))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input-cache", type=Path, help="Replay previously fetched upstream files; no network")
    parser.add_argument("--record-failure", help="Record a validation failure after generated module changes are restored")
    args = parser.parse_args()
    if args.record_failure:
        record_failure(ROOT, args.record_failure)
        return 1
    try:
        config = read_json(ROOT / "sources.json", {})
        fetch = fetch_text
        if args.input_cache:
            cache = read_json(args.input_cache, {})
            def fetch(url):
                item = cache[url]
                if "error" in item:
                    raise ValueError(item["error"])
                return item["content"]
        report = run(ROOT, config, fetch)
        print(STATUS_LABELS[report["status"]] + f": applied={len(report['applied'])}, pending={len(report['pending'])}, failed={len(report['errors'])}")
        return int(bool(report["errors"]))
    except Exception as error:
        record_failure(ROOT, f"{type(error).__name__}: {error}")
        return 1


if __name__ == "__main__":
    sys.exit(main())

