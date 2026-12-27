#!/usr/bin/env python3
"""Regression checks for this repository, not a Shadowrocket runtime emulator.

Remote rule sets, other phone modules, DNS reachability and actual playback are
outside this check. Known compound ad rules are allowlisted for manual review.
"""
from pathlib import Path
import fnmatch
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
PROFILE = 'profiles/Smart-Hybrid-AI-Remote-DNS-Test-Fixed.conf'
TV = (
    'tv.apple.com', 'vod-ap-aoc.tv.apple.com', 'amp-api.videos.apple.com',
    'videos.apple.com', 'itunes.apple.com', 'hls-amt.itunes.apple.com',
    'hls.itunes.apple.com', 'np-edge.itunes.apple.com', 'play-edge.itunes.apple.com',
    'uts-api.itunes.apple.com', 'tv.applemusic.com', 'appletv.com', 'www.appletv.com',
    'is1-ssl.mzstatic.com', 'apps.mzstatic.com', 's.mzstatic.com',
)
PAY = (
    'apple-pay-gateway.apple.com', 'cn-apple-pay-gateway.apple.com',
    'apple-pay-gateway-nc-pod4.apple.com', 'apple-pay-gateway-pr-pod3.apple.com',
    'smp-device.apple.com', 'sh-pod1-smp-device.apple.com', 'pr-pod2-smp-device.apple.com',
)
YOUTUBE = ('youtube.com', 'www.youtube.com', 'ad.youtube.com', 'ads.youtube.com',
           'youtube.googleapis.com', 'i.ytimg.com', 'www.youtube-nocookie.com',
           'r1---sn-test.googlevideo.com', 'youtu.be')
COMPOUND = {
    'AND,((DOMAIN,acs.m.goofish.com),(PROTOCOL,UDP)),REJECT',
    'AND,((DOMAIN,g-acs.m.goofish.com),(PROTOCOL,UDP)),REJECT',
    'AND,((URL-REGEX,"^http:\\/\\/.+\\/amdc\\/mobileDispatch"),(USER-AGENT,"%E9%97%B2%E9%B1%BC*")),REJECT',
}


def sections(text):
    result, name = {}, ''
    for line in text.splitlines():
        line = line.strip()
        if line.startswith('[') and line.endswith(']'):
            name = line[1:-1]
            result.setdefault(name, [])
        elif line and not line.startswith('#'):
            result.setdefault(name, []).append(line)
    return result


def matches(rule, host):
    kind, value, *_ = [x.strip() for x in rule.split(',')]
    if kind == 'DOMAIN':
        return host == value
    if kind == 'DOMAIN-SUFFIX':
        return host == value or host.endswith('.' + value)
    if kind == 'DOMAIN-KEYWORD':
        return value in host
    if kind == 'DOMAIN-WILDCARD':
        return fnmatch.fnmatchcase(host, value)
    return False


# URL fixtures connect rule matching, HTTPS inspection and script dispatch.
# Empty expected handler means a normal request must not be intercepted.
ROUTES = {
    "app.bilibili.com/x/v2/feed/index/story?build=1": "json-ads-safe",
    "app.bilibili.com/x/v2/feed/index/story/detail": "",
    "acs.m.taobao.com/gw/mtop.etao.noah.query/1.0/?v=1&scene=tao_splash&t=2": "reject-dict",
    "acs.m.taobao.com/gw/mtop.etao.noah.query/1.0/?scene=tao_splash_extra": "",
    "acs.m.taobao.com/gw/mtop.etao.noah.query/1.0/?scene=search": "",
    "acs.m.taobao.com/gw/mtop.film.mtopadvertiseapi.queryloadingbanner/1.0/": "reject-dict",
    "acs.m.taobao.com/gw/mtop.film.mtopadvertiseapi.queryadvertise/2.0/?t=0": "reject-dict",
    "acs.m.taobao.com/gw/mtop.film.order.detail/1.0/": "",
    "guide-acs.m.taobao.com/gw/mtop.cainiao.adx.flyad.getad/1.0/": "reject-dict",
    "guide-acs.m.taobao.com/gw/mtop.cainiao.guoguo.nbnetflow.ads.mshow/1.0/": "reject-dict",
    "guide-acs.m.taobao.com/gw/mtop.cainiao.guoguo.nbnetflow.ads/1.0/": "reject-dict",
    "guide-acs.m.taobao.com/gw/mtop.cainiao.guoguo.nbnetflow.ads.order/1.0/": "",
    "guide-acs.m.taobao.com/gw/mtop.cainiao.guoguo.parcel.detail/1.0/": "",
    "e.dangdang.com/media/api/test?action=getDeviceStartPage": "",
    "api.dangdang.com/mapid/mobile/init": "",
    "mapi.dangdang.com/index.php?action=init": "",
    "api.biliapi.net/x/ordinary": "",
    "safebrowsing.googleapis.com/lookup": "",
    "dns.jd.com/resolve": "",
    "v.qq.com/video": "",
    "y.gtimg.cn/music/common/cover.jpg": "",
    "home.umetrip.com/gateway/api/umetrip/native?x=1": "json-ads-safe",
    "startup.umetrip.com/gateway/api/umetrip/native": "reject",
    "discardrp.umetrip.com/gateway/api/umetrip/native": "reject",
    "mp.weixin.qq.com/s/ABC-12_z?x=1": "wechat-article-ads",
    "mp.weixin.qq.com/s?__biz=1": "wechat-article-ads",
    "mp.weixin.qq.com/safety": "",
    "pan.baidu.com/rest/2.0/pcs/file": "",
    "api.5th.zone/ads/v3/type/8/items/": "zhuzher_ads_empty",
    "api.5th.zone/orders": "",
    "z.onewo.com/passer/api/ads/v1/8/list": "reject-200",
    "api.douban.com/v2/app_ads?x=1": "reject-dict",
    "frodo.douban.com/api/v2/app_ads/splash": "reject-dict",
    "img3.doubanio.com/view/photo/cover.jpg": "",
    "api.xiaoyuzhoufm.com/v1/flash-mob/list": "reject-dict",
    "m.client.10010.com/mobileService/customer/getclientconfig.htm": "",
    "m.client.10010.com/mobileService/activity/accountListData": "",
    "api.m.jd.com/client.action?client=apple&functionId=start": "jd-cache-splash",
    "api.m.jd.com/client.action?functionId=login": "",
    "api.m.jd.com/client.action?functionId=pay": "",
    "m.360buyimg.com/n1/product.jpg": "",
    "acs.m.goofish.com/gw/mtop.taobao.idle.item.buy/1.0/": "",
    "app.bilibili.com/x/v2/feed/index?x=1": "json-ads-safe",
    "app.bilibili.com/x/v2/splash/listen": "",
    "interface3.music.163.com/eapi/ad/loading/current": "reject-dict",
    "interface3.music.163.com/eapi/song/detail": "",
}
for endpoint in ("list", "show", "brand/list", "event/list2"):
    ROUTES[f"app.bilibili.com/x/v2/splash/{endpoint}/?x=1"] = "bili-splash"
for host in ("m5", "m5-x"):
    ROUTES[f"{host}.amap.com/ws/shield/frogserver/aocs/updatable/1"] = "amap-splash-config"
    ROUTES[f"{host}.amap.com/ws/shield/dsp/app/startup/init?x=1"] = "reject-dict"
    ROUTES[f"{host}.amap.com/ws/navigation/route"] = ""
for host in ("acs", "g-acs"):
    for path in ("splash.ads", "splash.async.ads"):
        for version in ("1.0", "2.0"):
            ROUTES[f"{host}.m.goofish.com/gw/mtop.taobao.idlecommerce.{path}/{version}/"] = "xianyu-splash"


def check_routes(m):
    errors = []
    names = [line.split("=", 1)[1].replace("%APPEND%", "").strip()
             for line in m.get("MITM", []) if line.startswith("hostname") and "=" in line]
    if len(names) != 1:
        return ["module: expected one hostname declaration"]
    hosts = [x.strip() for x in names[0].split(",")]
    def decrypt(host):
        return any(fnmatch.fnmatchcase(host, h) for h in hosts if not h.startswith("-")) and not any(
            fnmatch.fnmatchcase(host, h[1:]) for h in hosts if h.startswith("-"))
    rules = [r for r in m.get("Rule", []) if r.startswith("DOMAIN")]
    suffixes = {r.split(",")[1] for r in rules if r.startswith("DOMAIN-SUFFIX,") and ",REJECT," in r}
    for rule in rules:
        if rule.startswith("DOMAIN,") and any(matches("DOMAIN-SUFFIX," + d, rule.split(",")[1]) for d in suffixes):
            errors.append("Exact host overlaps rejected suffix: " + rule)
    for host in ("pan.baidu.com", "weixin110.qq.com", "security.wechat.com", "youtube.com"):
        if "-" + host not in hosts:
            errors.append("Missing protected HTTPS exclusion: " + host)
    patterns = []
    for section in ("URL Rewrite", "Script", "Body Rewrite", "Map Local"):
        lines = m.get(section, [])
        if len(lines) != len(set(lines)):
            errors.append("Duplicate line in " + section)
        for line in lines:
            if section == "Script":
                match = re.search(r"pattern=(.+?),\s*script-path=", line)
                if not match:
                    errors.append("Unrecognized script pattern: " + line)
                    continue
                expr, action = match[1], line.split("=", 1)[0].strip()
            else:
                expr, action = line.split()[0], line.split()[-1]
            try:
                patterns.append((re.compile(expr), action))
            except re.error as e:
                errors.append(f"Invalid {section} pattern: {e}")
            normalized = expr.replace(r"\/", "/").replace(r"\.", ".")
            literal = re.match(r"^\^https\??://([a-zA-Z0-9.-]+)/", normalized)
            if literal and not decrypt(literal[1]):
                errors.append("Missing HTTPS coverage: " + literal[1])
    for path, expected in ROUTES.items():
        host = path.split("/")[0]
        actions = [action for regex, action in patterns if regex.search("https://" + path)]
        if actions != ([expected] if expected else []):
            errors.append(f"{path}: expected {expected or 'pass'}, found {actions}")
        if expected and not decrypt(host):
            errors.append(f"{host}: HTTPS not covered")
        if any(matches(rule, host) and rule.split(",")[2].startswith("REJECT") for rule in rules):
            errors.append(f"{host}: service host rejected")
    return errors


def validate(profile, module):
    errors = []
    def require(ok, message):
        if not ok:
            errors.append(message)
    p, m = sections(profile), sections(module)
    for name, text in [('profile', profile), ('module', module)]:
        require(not re.search(r'^\s*ca-(?:p12|passphrase)\s*=\s*\S', text, re.M),
                f'{name}: private certificate material must not be public')
        require('油管视频' not in text, f'{name}: obsolete YouTube policy')
        groups = sections(text).get('Proxy Group', [])
        require(not any(re.search(r'=\s*(url-test|fallback|load-balance)\b', x) for x in groups),
                f'{name}: automatic node group contradicts manual selection')
    rules = p.get('Rule', [])
    boundary = next((i for i, x in enumerate(rules) if x.startswith('RULE-SET,')), len(rules))
    for host in TV + PAY:
        local = next((r for r in rules[:boundary] if matches(r, host)), '')
        require(bool(local) and local.split(',')[2] == 'DIRECT', f'{host}: explicit DIRECT missing/overridden')
        for name, config in [('profile', p), ('module', m)]:
            hostname = next((x.split('=', 1)[1] for x in config.get('MITM', []) if x.startswith('hostname')), '')
            exclusions = [h.strip().removeprefix('%APPEND%').strip()[1:] for h in hostname.split(',')
                          if h.strip().removeprefix('%APPEND%').strip().startswith('-')]
            require(any(fnmatch.fnmatchcase(host, h) for h in exclusions), f'{name}: MITM exclusion missing for {host}')
    module_rules = m.get('Rule', [])
    require(len(module_rules) == len(set(module_rules)), 'module: duplicate rule')
    for rule in module_rules:
        if rule in COMPOUND:
            continue
        parts = rule.split(',')
        require(parts[0] in {'DOMAIN', 'DOMAIN-SUFFIX', 'DOMAIN-KEYWORD', 'DOMAIN-WILDCARD'},
                'module: new rule type/compound rule needs manual review')
        require(len(parts) >= 3 and parts[2] in {'DIRECT', 'PROXY', 'REJECT', 'REJECT-DROP', 'REJECT-200'},
                'module: undefined or unreviewed policy')
        for host in TV + PAY:
            require(not matches(rule, host) or parts[2] == 'DIRECT', f'module conflicts with {host}')
        for host in YOUTUBE:
            require(not matches(rule, host), f'module: unexpected YouTube routing/blocking for {host}')
    names = [x.split('=', 1)[0].strip() for x in m.get('Script', [])]
    require(len(names) == len(set(names)), 'module: duplicate script name')
    for section in ['Script', 'URL Rewrite', 'Body Rewrite', 'Map Local']:
        require(not any('youtube' in x.lower() or 'googlevideo' in x.lower() for x in m.get(section, [])),
                f'{section}: YouTube modification reintroduced')
    for rule in m.get('Map Local', []):
        for host in ('i0.hdslb.com', 'i1.hdslb.com'):
            require(not re.search(rule.split()[0], f'https://{host}/bfs/archive/ordinary-cover.jpg'),
                    'Map Local: general Bilibili cover path intercepted')
    errors.extend(check_routes(m))
    return errors


if __name__ == '__main__':
    errors = validate((ROOT / PROFILE).read_text(), (ROOT / 'Module.sgmodule').read_text())
    if errors:
        print('\n'.join(errors), file=sys.stderr)
        sys.exit(1)
    print(f'Personal routing checks passed: {len(TV)} TV/resource and {len(PAY)} Pay host samples; module policies, MITM exclusions and YouTube checked.')
