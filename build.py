#!/usr/bin/env python3
"""Lilit CS repo — spor/canlı TV + yeni 10 film/dizi kaynağı.

Spor ve canlı TV eklentileri WioSpor/BTVault'tan korunur; film/dizi tarafı
yalnızca LilitKoleksiyon deposundaki 10 yeni kaynaktan gelir. Eski film/dizi
kaynakları ve eski LilitKoleksiyon paketi hariçtir.
"""
import json
import urllib.request

SOURCES = [
    # (etiket, repo.json adresi, dahil edilecek isimler | None = hepsi)
    ("WioSpor", "https://raw.githubusercontent.com/Wiojelt/WioSpor/main/repo.json", None),
    ("BTVault", "https://raw.githubusercontent.com/baristomruk-max/BTVault/main/repo.json",
     {"SporTV", "GolgeTV", "vavooSpor", "CanliTV"}),  # sadece spor/canlı
    ("WioSinema", "https://raw.githubusercontent.com/Wiojelt/WioSinema/main/repo.json", {"Catcast TV"}),
    ("LilitKoleksiyon", "https://raw.githubusercontent.com/sonersimsek85-afk/lilit-koleksiyon/refs/heads/builds/plugins.json", None),
]

# 19.12.2026 testinde 0/10 kalan sağlayıcılar (günlük birleştirmede geri eklenmesin).
SINIFTA_KALANLAR = {
    "1 v10 Spor", "AtomSpor", "BeyazElma", "KoalaTV", "Kool TV", "KralSporHD",
    "LeoTV", "MahsunSports", "Mien TV", "PapazSports", "PatronHD", "RecTV",
    "SelcukSports", "StbTV", "Streamed", "TimStreams", "TRGoals", "çiftd2m",
}

OUT = "plugins.json"


def fetch(url, timeout=30):
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "Mozilla/5.0", "Cache-Control": "no-cache"},
    )
    return json.load(urllib.request.urlopen(req, timeout=timeout))


def load_plugins(repo_url):
    data = fetch(repo_url)
    if isinstance(data, list):
        return data
    out = []
    for lst in data.get("pluginLists", []):
        out.extend(fetch(lst))
    return out


def main():
    merged, seen_names, seen_urls = [], set(), set()
    stats = {}
    for label, url, allow in SOURCES:
        try:
            items = load_plugins(url)
        except Exception as exc:  # kaynak ölüyse diğerleri yine çalışsın
            print(f"UYARI {label}: {exc}")
            stats[label] = 0
            continue
        added = 0
        for it in items:
            name = it.get("name") or it.get("internalName")
            purl = it.get("url")
            if not name or not purl:
                continue
            if allow is not None and name not in allow:
                continue
            if name in SINIFTA_KALANLAR or it.get("internalName") in SINIFTA_KALANLAR:
                continue
            key = name.casefold()
            if key in seen_names or purl in seen_urls:
                continue
            seen_names.add(key)
            seen_urls.add(purl)
            merged.append(it)
            added += 1
        stats[label] = added
        print(f"{label}: {len(items)} kaynak -> {added} alındı")

    merged.sort(key=lambda x: (x.get("name") or "").casefold())
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(merged, fh, ensure_ascii=False, indent=2)
    print(f"toplam {len(merged)} eklenti -> {OUT}")


if __name__ == "__main__":
    main()
