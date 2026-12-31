#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""按 2026-12-31 版 getreka.com「.rkmod 模块格式」规范校验 *.rkmod。

校验项参考 llms-rkmod.txt 与 zh/config__modules.md、zh/config__scripts.md、zh/config__rewrites.md。
用法：python3 validate.py [目录]
"""
import glob
import os
import re
import sys

import yaml


class _Loader(yaml.SafeLoader):
    """让 on / yes / no 之类的键按字符串读取（YAML 1.1 会把 on 解析成 bool）。"""


_Loader.yaml_implicit_resolvers = {
    k: [(t, r) for (t, r) in v if t != "tag:yaml.org,2002:bool"]
    for k, v in yaml.SafeLoader.yaml_implicit_resolvers.items()
}
_Loader.add_implicit_resolver(
    "tag:yaml.org,2002:bool",
    re.compile(r"^(?:true|True|TRUE|false|False|FALSE)$"),
    list("tTfF"),
)


def load(path):
    with open(path, encoding="utf-8") as f:
        return yaml.load(f, Loader=_Loader)

MODULE_TOP = {
    "schema-version", "kind", "meta", "permissions", "arguments", "dns", "mitm",
    "rule-sets", "sub-rules", "rules", "http-rewrites", "header-rewrites",
    "body-rewrites", "map-local", "script-sources", "scripts", "panels",
}
META_KEYS = {
    "id", "name", "description", "version", "author", "homepage", "icon",
    "category", "tags", "platforms", "min-reka-version",
}
MITM_KEYS = {
    "enabled", "hostnames", "exclude-hostnames", "auto-quic-block", "h2",
    "skip-server-cert-verify", "tcp-connection",
}
SCRIPT_KEYS = {
    "id", "name", "enabled", "on", "api", "source", "url", "pattern", "match",
    "requires-body", "binary-body-mode", "body", "max-body-size", "timeout",
    "cron", "event", "argument-type", "argument", "args", "entry",
}
SCRIPT_ON = {"http-request", "http-response", "cron", "generic", "event", "dns"}
HTTP_RW_KEYS = {"id", "match", "action", "target", "response", "enabled"}
HTTP_RW_ACTIONS = {"header", "302", "307", "reject"}
HTTP_RW_RESPONSES = {"error", "200", "gif", "video", "dict", "array", "close", "drop"}
HEADER_RW_KEYS = {"id", "match", "phase", "op", "name", "pattern", "value", "enabled"}
BODY_RW_KEYS = {"id", "match", "phase", "jq", "jq-url", "replace", "enabled"}
MAPLOCAL_KEYS = {"id", "match", "data-type", "data", "status-code", "headers", "enabled"}
RULE_TYPES = {
    "DOMAIN", "DOMAIN-SUFFIX", "DOMAIN-KEYWORD", "DOMAIN-WILDCARD", "IP-CIDR",
    "IP-CIDR6", "IP-ASN", "GEOIP", "GEOSITE", "DEST-PORT", "SRC-IP", "SRC-PORT",
    "PROTOCOL", "PROCESS-NAME", "URL-REGEX", "USER-AGENT", "AND", "OR", "NOT",
    "FINAL", "MATCH", "RULE-SET", "SUBNET", "DST-IP", "IN-PORT", "NETWORK",
}
HOSTNAME_RX = re.compile(r"^-?[A-Za-z0-9_.*?\[\]:\-]+$")


def check(path):
    errs, warns = [], []
    name = os.path.basename(path)
    try:
        d = load(path)
    except Exception as exc:  # noqa: BLE001
        return [f"YAML 解析失败: {exc}"], []
    if d.get("schema-version") != 1:
        errs.append("schema-version 必须为 1")
    if d.get("kind") != "module":
        errs.append("kind 必须为 module")
    extra = set(d) - MODULE_TOP
    if extra:
        errs.append(f"未知顶层键: {sorted(extra)}")
    meta = d.get("meta") or {}
    if set(meta) - META_KEYS:
        errs.append(f"meta 未知键: {sorted(set(meta) - META_KEYS)}")
    for k in ("id", "name"):
        if not meta.get(k):
            errs.append(f"meta 缺 {k}")
    if not meta.get("description"):
        errs.append("meta 缺 description")
    if set(meta.get("platforms") or []) - {"ios", "macos"}:
        errs.append(f"meta.platforms 非法: {meta.get('platforms')}")
    if not re.match(r"^[a-z0-9][a-z0-9-]*$", str(meta.get("category", ""))):
        errs.append(f"meta.category 建议小写 slug: {meta.get('category')}")
    tags = meta.get("tags") or []
    if any(not isinstance(t, str) for t in tags):
        errs.append("meta.tags 必须是字符串列表")

    mi = d.get("mitm")
    if mi:
        if set(mi) - MITM_KEYS:
            errs.append(f"mitm 未知键: {sorted(set(mi) - MITM_KEYS)}")
        hosts = mi.get("hostnames") or []
        if not hosts:
            errs.append("mitm.hostnames 为空")
        low = [h.lower() for h in hosts]
        if len(low) != len(set(low)):
            errs.append("mitm.hostnames 有重复")
        for h in hosts:
            if not HOSTNAME_RX.match(h):
                warns.append(f"hostname 含不常见字符: {h!r}")

    if (d.get("http-rewrites") or d.get("header-rewrites") or d.get("body-rewrites")) and not (
        mi and mi.get("hostnames")
    ):
        errs.append("含 HTTPS 重写但未声明 mitm.hostnames")

    for i, r in enumerate(d.get("rules") or []):
        if not isinstance(r, str):
            errs.append(f"rules[{i}] 不是字符串（本次重写保持字符串写法）")
            continue
        typ = r.split(",")[0].strip()
        if typ not in RULE_TYPES:
            errs.append(f"rules[{i}] 未知规则类型 {typ}: {r[:60]}")
        if not re.search(r",(reject(-\w+)?|[A-Za-z0-9_.\- ]+)$", r):
            warns.append(f"rules[{i}] 目标可疑: {r[:60]}")
    rule_policy_ok = lambda s: True  # noqa: E731

    for sec, keyset in (
        ("http-rewrites", HTTP_RW_KEYS),
        ("header-rewrites", HEADER_RW_KEYS),
        ("body-rewrites", BODY_RW_KEYS),
        ("map-local", MAPLOCAL_KEYS),
    ):
        for i, it in enumerate(d.get(sec) or []):
            if not isinstance(it, dict):
                errs.append(f"{sec}[{i}] 不是映射")
                continue
            if set(it) - keyset:
                errs.append(f"{sec}[{i}] 未知键 {sorted(set(it) - keyset)}")
            if not it.get("match"):
                errs.append(f"{sec}[{i}] 缺 match")
            else:
                try:
                    re.compile(it["match"])
                except re.error as exc:  # noqa: PERF203
                    errs.append(f"{sec}[{i}] match 非法正则: {exc}")
            if sec == "http-rewrites":
                act = None if it.get("action") is None else str(it.get("action"))
                if act not in HTTP_RW_ACTIONS:
                    errs.append(f"http-rewrites[{i}] action 非法: {act}")
                elif act == "reject":
                    if it.get("target"):
                        errs.append(f"http-rewrites[{i}] reject 不应带 target")
                    if it.get("response") is not None and str(it["response"]) not in HTTP_RW_RESPONSES:
                        errs.append(f"http-rewrites[{i}] response 非法: {it['response']}")
                else:
                    if not it.get("target"):
                        errs.append(f"http-rewrites[{i}] action={act} 缺 target")
            if sec == "header-rewrites":
                if it.get("phase") not in ("request", "response", None):
                    errs.append(f"header-rewrites[{i}] phase 非法: {it.get('phase')}")
                if it.get("op") not in ("add", "del", "replace", "replace-regex", None):
                    errs.append(f"header-rewrites[{i}] op 非法: {it.get('op')}")

    sources = d.get("script-sources") or {}
    if not isinstance(sources, dict) and sources:
        errs.append("script-sources 必须是映射")
    for k, v in (sources or {}).items():
        if not isinstance(v, dict):
            errs.append(f"script-sources.{k} 不是映射")
            continue
        if set(v) - {"url", "sha256", "interval", "code", "entry"}:
            errs.append(f"script-sources.{k} 未知键 {sorted(set(v))}")
        if not v.get("code") and not str(v.get("url", "")).startswith(("http://", "https://")):
            errs.append(f"script-sources.{k}.url 非法: {v.get('url')}")

    ids = set()
    for s in d.get("scripts") or []:
        sid = s.get("id")
        if not sid:
            errs.append("scripts 有缺 id 的项")
        elif sid in ids:
            errs.append(f"scripts id 重复: {sid}")
        ids.add(sid)
        if set(s) - SCRIPT_KEYS:
            errs.append(f"scripts[{sid}] 未知键 {sorted(set(s) - SCRIPT_KEYS)}")
        for k in ("name", "on", "api"):
            if not s.get(k):
                errs.append(f"scripts[{sid}] 缺 {k}")
        if s.get("on") not in SCRIPT_ON:
            errs.append(f"scripts[{sid}] on 非法: {s.get('on')}")
        if s.get("api") not in ("legacy", "reka/1"):
            errs.append(f"scripts[{sid}] api 非法: {s.get('api')}")
        if s.get("api") == "legacy":
            if s.get("on") in ("http-request", "http-response") and not s.get("pattern"):
                errs.append(f"scripts[{sid}] legacy HTTP 脚本缺 pattern")
            if s.get("source") and s["source"] not in (sources or {}):
                errs.append(f"scripts[{sid}] source={s['source']} 未在 script-sources 中定义")
            if not (s.get("source") or s.get("code") or s.get("url") or s.get("entry")):
                errs.append(f"scripts[{sid}] 缺 source/code/url/entry")
        else:
            if s.get("on") in ("http-request", "http-response") and not (s.get("match") or s.get("pattern")):
                errs.append(f"scripts[{sid}] reka/1 HTTP 脚本缺 match")
            if not (s.get("code") or s.get("source") or s.get("entry") or s.get("url")):
                errs.append(f"scripts[{sid}] 缺 code/source/entry")
        if s.get("on") == "cron" and not s.get("cron"):
            errs.append(f"scripts[{sid}] cron 脚本缺 cron 表达式")
        if s.get("pattern"):
            try:
                re.compile(s["pattern"])
            except re.error as exc:
                errs.append(f"scripts[{sid}] pattern 非法正则: {exc}")
        t = s.get("timeout")
        if t is not None and not (isinstance(t, int) and 1 <= t <= 3600):
            errs.append(f"scripts[{sid}] timeout 越界: {t}")
        for old_key in ("cronexp", "max-size"):
            if old_key in s:
                errs.append(f"scripts[{sid}] 仍有旧字段 {old_key}")
    return errs, warns


def main():
    root = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
    files = sorted(glob.glob(os.path.join(root, "*.rkmod")))
    bad = 0
    for f in files:
        errs, warns = check(f)
        if errs:
            bad += 1
            print(f"✗ {os.path.basename(f)}")
            for e in errs:
                print("   ", e)
        for w in warns:
            print(f"! {os.path.basename(f)}: {w}")
    print(f"\n{len(files)} 个模块，{len(files) - bad} 个通过，{bad} 个有问题")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
