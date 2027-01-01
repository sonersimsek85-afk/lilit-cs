#!/usr/bin/env python3
"""Lilit CS repo — spor/canlı TV + film/dizi/anime + abonelik platformları (41 eklenti).

Spor ve canlı TV eklentileri WioSpor/TurkSpor/BTVault'tan korunur; film/dizi tarafı
LilitKoleksiyon'daki 20 kaynak ve WioSinema'dan doğrulanmış ek kaynaklardan gelir.
20.12.2026 tamir turunda 10 kaynak güncel domain/katalogla geri kazanıldı; erişilemeyen 8 kaynak
(SINIFTA_KALANLAR) dışlanır. Eski LilitKoleksiyon paketi ve +18 sağlayıcılar hariçtir.
"""
import hashlib
import json
import os
import time
import urllib.request

SOURCES = [
    # (etiket, repo.json adresi, dahil edilecek isimler | None = hepsi)
    ("WioSpor", "https://raw.githubusercontent.com/Wiojelt/WioSpor/main/repo.json", None),
    ("TurkSpor", "https://raw.githubusercontent.com/Wiojelt/TurkSpor/main/plugins.json",
     {"ZbahisTV", "DaddyLive", "Ntvs"}),  # 20.12.2026: ölü kaynakların yerine doğrulanmış ekler
    ("BTVault", "https://raw.githubusercontent.com/baristomruk-max/BTVault/main/repo.json",
     {"SporTV", "GolgeTV", "vavooSpor", "CanliTV"}),  # sadece spor/canlı
    ("WioSinema", "https://raw.githubusercontent.com/Wiojelt/WioSinema/main/repo.json",
     {"Catcast TV", "BelgeselX", "FullHDFilmizlesene", "SelcukFlix", "SetFilmIzle", "TvDiziler"}),
    ("LilitKoleksiyon", "https://raw.githubusercontent.com/sonersimsek85-afk/lilit-koleksiyon/builds/plugins.json", None),
]

# 23.12.2026: WioSpor listesinden otomatik denetimde cikan ama bizim testte gecen (Kool TV 8/10,
# KralSporHD 10/10, TRGoals 10/10) spor eklentileri; upstream listesine geri gelirse mükerrer eklenmez.
WIO_PINNED = [
    {"internalName": "KoolTV", "name": "Kool TV", "version": 1,
     "url": "https://wiojelt-auth.hdf-worker.workers.dev/dl/spor/KoolTV.cs3?v=bf354d6dcbf4",
     "repositoryUrl": "https://github.com/Wiojelt/WioSpor", "status": 1, "apiVersion": 1,
     "language": "tr", "tvTypes": ["Live"], "authors": ["Wiojelt"]},
    {"internalName": "KralSporHD", "name": "KralSporHD", "version": 5,
     "url": "https://wiojelt-auth.hdf-worker.workers.dev/dl/spor/KralSporHD.cs3?v=62c6cd0bd055",
     "repositoryUrl": "https://github.com/Wiojelt/WioSpor", "status": 3, "apiVersion": 1,
     "language": "tr", "tvTypes": ["Live"], "authors": ["Wiojelt"]},
    {"internalName": "TRGoals", "name": "TRGoals", "version": 3,
     "url": "https://wiojelt-auth.hdf-worker.workers.dev/dl/spor/TRGoals.cs3?v=b6fd54dc05d4",
     "repositoryUrl": "https://github.com/Wiojelt/WioSpor", "status": 3, "apiVersion": 1,
     "language": "tr", "tvTypes": ["Live"], "authors": ["Wiojelt"]},
]

# 20.12.2026: Soner istegiyle Turkce disi film kaynagi RareFilmm cikarildi (gece birlestirmesinde geri gelmesin).
REMOVED = {"RareFilmm", "SinemaTV", "BasketballReplays", "BasketballVideo", "Anizium", "HDFilmDelisi", "DiziMag"}

# 19.12.2026 testinde 0/10 kalan sağlayıcılar (günlük birleştirmede geri eklenmesin).
SINIFTA_KALANLAR = {
    # 20.12.2026 yeniden test: erişilemeyen 8 kaynak; 10 kaynak güncel domain/katalogla geri kazanıldı.
    "BeyazElma", "KoalaTV", "LeoTV", "Mien TV", "RecTV", "StbTV", "Streamed", "TimStreams",
    # 22.12.2026: WioSpor upstream'e beta WioCanliTV ekledi; HTTP testi yok, test edilene kadar dahil edilmez.
    "WioCanliTV",
    # 27.12.2026 haftalık denetim: 0/10, alan adları bu ağdan TLS sıfırlama ile erişilemez (BTK/SNI engeli); yeni adaylar da 000.
    "AtomSpor", "JestYayin", "MahsunSports", "PapazSports", "SelcukSports",
    # 27.12.2026 akşam: açık kalanlar kapatıldı — DomatesTV Firebase App Check istiyor (401 Missing appcheck token);
    # NewTVLive/DaddyLive dembed Turnstile+PoW 403; TRGoals CDN Cloudflare 403; Ntvs cdnlive 453 / dlhd 403.
    "DomatesTV", "NewTVLive", "DaddyLive", "TRGoals", "Ntvs",
}

OUT = "plugins.json"

# Kaynaklarin CloudStream tur etiketleri (tvTypes) tek elden burada belirlenir.
# Boylece upstream depolardaki yanlis/karisik etiketler ve gece birlestirmesi
# duzeni bozamaz: anime siteleri Anime, film siteleri Movie, dizi siteleri
# TvSeries, spor/canli yayin kaynaklari Live altinda gorunur.
TV_TYPES = {
    # Anime
    "AniArsiv": ["Anime"], "AnimeciX": ["Anime"], "Animexe": ["Anime"],
    "Animizu": ["Anime"], "Anizm": ["Anime"], "TurkceAnime": ["Anime"],
    # Film
    "DiziFilmIzle": ["Movie", "TvSeries"], "Filmmodu": ["Movie"],
    "FullHDFilmizlesene": ["Movie"],
    # Dizi
    "AsyaWatch": ["TvSeries"], "Dizibox": ["TvSeries"],
    "Dizilla": ["TvSeries"], "SezonlukDizi": ["TvSeries"],
    # Film + dizi
    "Dizipod": ["Movie", "TvSeries"],
    "Diziyo": ["Movie", "TvSeries"], "HDFilmCehennemi2": ["Movie", "TvSeries"],
"IzleAI": ["Movie", "TvSeries"],
    "JetFilmizle": ["Movie", "TvSeries"], "KultFilmler": ["Movie", "TvSeries"],
    "SelcukFlix": ["Movie", "TvSeries"], "SetFilmIzle": ["Movie", "TvSeries"],
    "TvDiziler": ["Movie", "TvSeries"],
    # Abonelik platformlari (tek eklenti, 11 ayri kaynak adi) + PuhuTV resmi kaynak
    "Platformlar": ["Movie", "TvSeries"],
    "PuhuTV": ["Movie", "TvSeries"],
    # Belgesel
    "BelgeselX": ["Documentary"],
    # Spor / canli yayin
    "WioSpor": ["Live"], "BirdirbirIPTV": ["Live"], "ArdaSpor": ["Live"],
    "AslanTV": ["Live"],     "BetmatikTV": ["Live"], "CanliTV": ["Live"],
    "Catcast": ["Live"], "DaddyLive": ["Live"], "DomatesTV": ["Live"], "KoolTV": ["Live"], "KralSporHD": ["Live"], "NetVGold": ["Live"], "NewTVLive": ["Live"],
    "Ntvs": ["Live"], "PatronHD": ["Live"], "SporTV": ["Live"], "Taraftarium24": ["Live"],
    "TRGoals": ["Live"], "vavooSpor": ["Live"], "ZbahisTV": ["Live"],
    "CiftD2M": ["Live"],
}


def fetch(url, timeout=30):
    # raw.githubusercontent.com bazi dosyalari 5 dakika onbellekte tutabiliyor;
    # benzersiz sorgu parametresi taze surumu almamizi saglar.
    sep = "&" if "?" in url else "?"
    fresh_url = f"{url}{sep}_={int(time.time())}"
    req = urllib.request.Request(
        fresh_url,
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
            if label == "WioSpor":
                have = {(p.get("name") or "").casefold() for p in items}
                for pin in WIO_PINNED:
                    if pin["name"].casefold() not in have:
                        items.append(pin)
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
            if name in REMOVED or it.get("internalName") in REMOVED:
                continue
            if name in SINIFTA_KALANLAR or it.get("internalName") in SINIFTA_KALANLAR:
                continue
            key = name.casefold()
            if key in seen_names or purl in seen_urls:
                continue
            seen_names.add(key)
            seen_urls.add(purl)
            internal = it.get("internalName") or name
            tv_types = TV_TYPES.get(internal) or TV_TYPES.get(name)
            if tv_types is not None:
                it["tvTypes"] = tv_types
            else:
                print(f"UYARI {label}: {name} icin tur eslemesi yok, upstream tvTypes korundu: {it.get('tvTypes')}")
            merged.append(it)
            added += 1
        stats[label] = added
        print(f"{label}: {len(items)} kaynak -> {added} alındı")

    # 24.12.2026: ArdaSpor upstream paketi eski domaini (ardaspor33.top -> ölü 39) gömüyordu;
    # güncel site ardaspor50.top ile aynı uzunlukta dex yaması repoda duruyor, upstream ezmesin.
    arda_path = "ArdaSpor.cs3"
    if os.path.exists(arda_path):
        with open(arda_path, "rb") as fh:
            arda_bytes = fh.read()
        arda_hash = hashlib.sha256(arda_bytes).hexdigest()
        for it in merged:
            if (it.get("internalName") or it.get("name")) == "ArdaSpor":
                it["version"] = max(int(it.get("version") or 0) + 1, 13) if int(it.get("version") or 0) <= 12 else int(it.get("version") or 0)
                it["url"] = f"https://raw.githubusercontent.com/sonersimsek85-afk/lilit-cs/main/{arda_path}?v={arda_hash[:12]}"
                it["fileSize"] = len(arda_bytes)
                it["fileHash"] = "sha256-" + arda_hash
                it["hash"] = arda_hash

    merged.sort(key=lambda x: (x.get("name") or "").casefold())
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(merged, fh, ensure_ascii=False, indent=2)
    print(f"toplam {len(merged)} eklenti -> {OUT}")


if __name__ == "__main__":
    main()
