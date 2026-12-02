#!/usr/bin/env python3
"""59 eklenti için örnek sayfa + oynatma (m3u8/mp4) zinciri testi."""
import base64
import concurrent.futures
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36")
KEY_LIVE = ("canli-mac", "channel", "match", "stream", "yayin", "canli")
KEY_FILM = ("film", "dizi", "video", "watch", "icerik", "serie", "movie")


def fetch(url, timeout=8, limit=None):
    import subprocess
    cmd = ["curl", "-sL", "--max-time", str(timeout), "-A", UA,
           "-w", "\n__CS__%{http_code}__URL__%{url_effective}__CT__%{content_type}", url]
    try:
        r = subprocess.run(cmd, capture_output=True, timeout=timeout + 3)
        raw = r.stdout
        marker = raw.rfind(b"\n__CS__")
        if marker < 0:
            return "NO_MARKER", "", "", b""
        tail = raw[marker + 7:].decode("utf-8", "ignore")
        body = raw[:marker]
        st = re.search(r"(\d+)__URL__", tail)
        ct = re.search(r"__CT__([^\s]+)", tail)
        fm = re.search(r"__URL__(.*?)__CT__", tail)
        return (int(st.group(1)) if st else 0,
                fm.group(1).strip() if fm else url,
                ct.group(1).strip() if ct else "",
                body[:limit] if limit else body)
    except Exception as e:
        return type(e).__name__, "", "", b""


def decode_packed(text):
    out = []
    if "eval(function(p,a,c,k,e,d)" not in text:
        return out
    chunk = text[text.find("eval(function(p,a,c,k,e,d)"):]
    chunk = chunk[:40000]
    for b in re.findall(r"'([A-Za-z0-9+/=]{60,})'", chunk):
        try:
            s = base64.b64decode(b + "=" * ((4 - len(b) % 4) % 4)).decode("utf-8", "ignore")
        except Exception:
            continue
        if ".m3u8" in s or "m3u8" in s.lower():
            out.extend(re.findall(r'https?://[^\s"\'<>\\]+?\.m3u8[^\s"\'<>\\]*', s))
    return out


def extract_streams(text, base):
    found = []
    for u in re.findall(r'https?://[^\s"\'<>\\]+?\.m3u8[^\s"\'<>\\]*', text):
        found.append(u.replace("\\/", "/").replace("&amp;", "&"))
    for u in decode_packed(text):
        found.append(u)
    out = []
    for u in found:
        u = urllib.parse.urljoin(base, u)
        if u not in out:
            out.append(u)
    return out


def internal_links(text, base, host):
    links = []
    for href in re.findall(r'<a[^>]+href=["\']([^"\']+)', text, re.I):
        href = href.strip()
        if not href or href.startswith(("#", "javascript:", "mailto:")):
            continue
        full = urllib.parse.urljoin(base, href)
        if urllib.parse.urlparse(full).netloc.lower().endswith(host.lower()):
            if full not in links:
                links.append(full)
    return links


def test_stream(u):
    st, final, ctype, head = fetch(u, timeout=8, limit=1024)
    ok = (st == 200 and (b"#EXTM3U" in head[:80] or ctype.startswith("video/")))
    return {"url": u, "code": st, "ctype": ctype, "ok": ok,
            "head": head[:60].decode("utf-8", "ignore") if isinstance(head, bytes) else ""}


def test_plugin(args):
    p, site = args
    res = {"name": p["name"], "internalName": p.get("internalName"),
           "tur": "LIVE" if set(p.get("tvTypes", [])) <= {"Live"} else "FILM",
           "domain": None, "page": None, "streams": [], "ok": False, "not": None}
    domains = site.get("ok") or []
    if not domains:
        res["not"] = "açık domain yok"
        return res
    keys = KEY_LIVE if res["tur"] == "LIVE" else KEY_FILM
    for d in domains[:4]:
        res["domain"] = d
        st, home, ctype, body = fetch("https://" + d, timeout=8)
        if st != 200:
            continue
        text = body.decode("utf-8", "ignore")
        ss = extract_streams(text, home)
        if ss:
            tests = [test_stream(u) for u in ss[:3]]
            res["streams"] = tests
            res["ok"] = any(t["ok"] for t in tests)
            res["page"] = home
            return res
        links = internal_links(text, home, d)
        links.sort(key=lambda u: (not any(k in u.lower() for k in keys), len(u)))
        for link in links[:4]:
            st2, page, _, body2 = fetch(link, timeout=8)
            if st2 != 200:
                continue
            t2 = body2.decode("utf-8", "ignore")
            ss = extract_streams(t2, page)
            if not ss:
                for iframe in re.findall(r'<iframe[^>]+src=["\']([^"\']+)', t2, re.I)[:3]:
                    iu = urllib.parse.urljoin(page, iframe)
                    st3, page3, _, body3 = fetch(iu, timeout=8)
                    if st3 == 200:
                        ss += extract_streams(body3.decode("utf-8", "ignore"), page3)
            if ss:
                tests = [test_stream(u) for u in ss[:3]]
                res["streams"] = tests
                res["ok"] = any(t["ok"] for t in tests)
                res["page"] = page
                return res
        res["not"] = "örnek sayfada oynatma linki bulunamadı"
    if not res["not"]:
        res["not"] = "site açılmadı"
    return res


def main():
    plugins = json.load(open("plugins.json", encoding="utf-8"))
    sites = json.load(open("site-test.json", encoding="utf-8"))
    pairs = list(zip(plugins, sites))
    with concurrent.futures.ThreadPoolExecutor(10) as ex:
        rows = list(ex.map(test_plugin, pairs))
    json.dump(rows, open("video-test.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print("YAZILDI video-test.json |", len(rows),
          "| akış açılan", sum(r["ok"] for r in rows),
          "| bulunamayan", sum(bool(r["not"]) for r in rows))


if __name__ == "__main__":
    main()
