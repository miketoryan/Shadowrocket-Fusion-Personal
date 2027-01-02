"""Optional ad feeds. No fetched code is ever executed or installed."""
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import re

RAW = re.compile(r"https://raw\.githubusercontent\.com/[\w.-]+/[\w.-]+/(?:main|master)/[\w./-]+")
ANTI = "https://raw.githubusercontent.com/privacy-protection-tools/anti-AD/master/anti-ad-easylist.txt"
EXACT = re.compile(r"DOMAIN,((?:ads?|adserver|adlaunch|adcdn|adx|adtrack|adse)\.[a-z0-9.-]+),REJECT(?:,extended-matching,pre-matching)?")
LIMIT = 8 * 1024 * 1024


def digest(s):
    return sha256(s.encode()).hexdigest()


def collect(entries, previous, fetch, stamp):
    def read(entry):
        url, sid = entry["url"], entry["id"]
        focus = entry["tier"] == "focus"
        script = url.endswith(".js")
        old = previous.get(sid, {})
        info = dict(id=sid, url=url, kind="script" if script else "module",
                    tier=entry["tier"], baseline=not old)
        try:
            if not RAW.fullmatch(url) or ".." in url or (old and old["url"] != url):
                raise ValueError("unexpected feed location")
            text = fetch(url)
            if not text.strip() or len(text.encode()) > LIMIT or text.lstrip().startswith("<"):
                raise ValueError("invalid response")
            if len(text.encode()) > int(entry.get("max_bytes", LIMIT)):
                raise ValueError("source grew beyond budget")
            raw = digest(text)
            # Keep JS byte-sensitive. Stripping comments with regex can alter strings.
            lines = [] if script else [l.strip() for l in text.splitlines()
                                       if l.strip() and not l.lstrip().startswith(("#", ";", "//", "!"))]
            if not script and (len(lines) < entry.get("min_lines", 1) or len(lines) < old.get("count", 0) * 0.5):
                raise ValueError("empty or truncated rules")
            if script and (len(text) < entry.get("min_bytes", 100) or "$done" not in text):
                raise ValueError("unexpected script shape")
            effective = raw if script else digest("\n".join(lines))
            changed = bool(old and old["effective"] != effective)
            info.update(sha256=raw, changed=changed, metadata_only=bool(old and not changed and old["raw"] != raw))
            state = dict(url=url, raw=raw, effective=effective, count=len(lines), last_success=stamp)
            if focus and not script:
                # Keep full endpoint lines for review, but never store embedded payloads.
                rules, hosts, section = {}, set(), ""
                for line in lines:
                    if line.startswith("[") and line.endswith("]"):
                        section = line[1:-1]
                        continue
                    match = EXACT.fullmatch(line) if section == "Rule" else None
                    if match:
                        hosts.add(match[1])
                    if line.startswith(("DOMAIN", "IP-", "GEOIP", "AND,", "OR,")):
                        continue
                    if not re.search(r"(?i)https?|script-path|hostname\s*=|^\^|url reject", line):
                        continue
                    kind = ("MITM" if line.startswith("hostname") else "Script" if "script-path" in line or "script-" in line
                            else section or "URL Rewrite")
                    token = digest(kind + "\n" + line)
                    rules[token] = {"category": kind, "line": line if len(line) <= 1600 else line[:300] + "… #" + token}
                if len(rules) > 2500 or len(hosts) > 3000:
                    raise ValueError("excessive candidate count")
                state.update(rules=rules, hosts=sorted(hosts))
                if old:
                    info["added"] = len(rules.keys() - old["rules"].keys()) + len(hosts.difference(old["hosts"]))
                    info["removed"] = len(old["rules"].keys() - rules.keys()) + len(set(old["hosts"]) - hosts)
            return info, state, text if url == ANTI else None
        except Exception as exc:
            info.update(error=str(exc)[:180] or type(exc).__name__, warning=sid + " 读取失败，保留上次记录，本轮不作为发布依据")
            return info, old, None

    with ThreadPoolExecutor(max_workers=4) as pool:
        return list(pool.map(read, entries))


def update(entries, previous, fetch, stamp, report, pending, old_report, approve, covered, evidence_domains):
    results = collect(entries, previous, fetch, stamp)
    anti = set()
    for info, state, body in results:
        if body:
            try:
                anti = evidence_domains(body, 30000, 250000)
            except ValueError as err:
                info.update(error=str(err), warning="anti-AD 数据异常，暂停扩展域名发布")
    saved = {}
    for info, state, _ in results:
        sid = info["id"]
        report["sources"].append(info)
        old = previous.get(sid, {})
        if info.get("error"):
            if old:
                saved[sid] = old
            for row in old_report:
                if row["source"] == sid:
                    pending(sid, {"category": row["category"], "line": row["line"]}, row["reason"],
                            **{k: row[k] for k in ("sha256", "previous_sha256") if k in row})
            continue
        saved[sid] = state
        if info["tier"] != "focus" or not old:
            continue
        if info["kind"] == "script":
            state["baseline_hash"] = old.get("baseline_hash", old["raw"])
            if state["raw"] != state["baseline_hash"]:
                pending(sid, {"category": "Script body", "line": info["url"]},
                        "专项脚本正文变化，仅供复核", sha256=state["raw"], previous_sha256=old["raw"])
            continue
        rules = state["rules"]
        added = rules.keys() - old["rules"].keys()
        removed = old["rules"].keys() - rules.keys()
        state["open"] = sorted((set(old.get("open", [])) | added) & rules.keys())
        for token in state["open"]:
            if not covered(rules[token]):
                pending(sid, rules[token], "专项接口新增或修改，需审核")
        retired = {**old.get("retired", {}), **{k: old["rules"][k] for k in removed}}
        state["retired"] = {k: row for k, row in retired.items() if k not in rules and covered(row)}
        for row in state["retired"].values():
            pending(sid, row, "上游已删除；本地仍在使用，需确认后再移除")
        hosts = set(state["hosts"])
        new = hosts.difference(old["hosts"])
        state["tracked"] = sorted((new | set(old.get("tracked", []))) & hosts)
        state["removed_hosts"] = sorted(h for h in (set(old.get("removed_hosts", [])) | set(old["hosts"])) - hosts
                                        if covered({"line": "DOMAIN," + h + ",REJECT", "category": "DOMAIN"}))
        for host in state["removed_hosts"]:
            pending(sid, {"category": "DOMAIN", "line": "DOMAIN,"+host+",REJECT"},
                    "上游已删除；本地仍在使用，需确认后再移除")
        for host in state["tracked"]:
            item = {"category": "DOMAIN", "line": "DOMAIN,"+host+",REJECT"}
            if not covered(item) and not (host in anti and approve(sid, host, item)):
                pending(sid, item, "专项精确域名缺少交叉证据或未通过保护检查")
        report.setdefault("changes", []).append(dict(source=sid, baseline=False, sha256=state["effective"], previous_sha256=old["effective"],
            added=[rules[k] for k in sorted(added)] + [{"category":"DOMAIN","line":"DOMAIN,"+h+",REJECT"} for h in sorted(new)],
            removed=[old["rules"][k] for k in sorted(removed)] + [{"category":"DOMAIN","line":"DOMAIN,"+h+",REJECT"} for h in sorted(set(old["hosts"])-hosts)]))
    return saved
