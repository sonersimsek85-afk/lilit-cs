#!/usr/bin/env python3
"""Lilit CS repo — tek depo, tek liste.

Kaynak depoların eklenti listelerini birleştirir, isim çakışmalarını ayıklar ve
plugins.json üretir. repo.json bu listeye işaret eder; GitHub Actions günde bir kez
çalıştırır, böylece kaynak depolara eklenen yeni eklentiler otomatik gelir.
"""
import json
import urllib.request

SOURCES = [
    # (etiket, repo.json adresi, dahil edilecek isimler | None = hepsi)
    ("WioSpor", "https://raw.githubusercontent.com/Wiojelt/WioSpor/main/repo.json", None),
    ("WioSinema", "https://raw.githubusercontent.com/Wiojelt/WioSinema/main/repo.json", None),
    ("BTVault", "https://raw.githubusercontent.com/baristomruk-max/BTVault/main/repo.json",
     {"SporTV", "GolgeTV", "vavooSpor", "CanliTV",
      # 02.12: site erişimi + arama testi geçti (animecix.tv, dizigom.news, dizipod.com).
      "AnimeciX", "DiziGom", "Dizipod"}),  # sadece spor/canlı + doğrulanmış TR dizi/anime, +18 hariç
    ("LilitKoleksiyon", "https://raw.githubusercontent.com/sonersimsek85-afk/lilit-koleksiyon/main/repo.json", None),
]

OUT = "plugins.json"

# The upstream listing version drifted from the embedded manifest for these exact
# published artifacts. Keep the repository version aligned until the source is fixed.
VERSION_CORRECTIONS = {
    "WioSpor": ("sha256-afb6e7a03fa1b84809903eb81404051d2168b48c496c9a637e018f5cab641961", 60),
    "ArdaSpor": ("sha256-2944961cee6655da0dacfd17feb7dd52a0739e5fcba1367c03766bae0a1843de", 12),
    "AtomSpor": ("sha256-bd733112e5527ee491ce087b139624711e7e575f504233d91a41f2a6be1a8a26", 2),
    "JestYayin": ("sha256-b42b08a9105f61305057fa928f01f7eff94e95fba04fd4dbaba7a37d990aacfa", 3),
    "MahsunSports": ("sha256-25e1f1d1f863015e5c530db2be18148158281e4663e845bc46eea7be0306ded6", 9),
    "PapazSports": ("sha256-1c6e2b5b8aca897fbe20b8e39636c1cb6d2cb155a02314a8efb5ab4aa82823d3", 1),
    "Taraftarium24": ("sha256-e56f19bb0defe1e321e964a5b30fc72759c5351c169fdfc8d476ffca858c4d69", 14),
    "TRGoals": ("sha256-b6fd54dc05d497e55c6476e00e7a594cdb69df610d2ba5c58e5ab378904c7dbd", 3),
}


def corrected_plugin(item):
    """Use the package's verified embedded version only for the exact known bytes."""
    correction = VERSION_CORRECTIONS.get(item.get("internalName"))
    if correction and item.get("fileHash") == correction[0]:
        result = dict(item)
        result["version"] = correction[1]
        return result, result["version"] != item.get("version")
    return item, False

# LilitKoleksiyon tek .cs3 içinde bu siteleri zaten taşıyor.
# Diğer kaynaklardaki aynı site kopyalarını atla; aksi hâlde TV'de çift görünür.
KOLEKSIYON_ICINDEKILER = {
    "hdfilmcehennemi",
    "fullhdfilmizlesene",
    "diziyou",
    "dizipal",
    "dizipalhub",
    "anizium",
}

# Site erişim taramasında gerçek site domaini hiç açılmayanlar
# (site-test.json, 26.11 ölçümü). iptv-org tabanlı CanliTV/vavooSpor korunur.
OLU_SITELER = {
    "filmmakinesi",
    "fullhdfilm",
    "powersinema",
    "rectv",
    "tranimaci",
    "wfilmizle",
    # Örnek aramada sonuç üretmeyen / eksik görünenler (kullanıcı onayı, 27.11).
    "ddizi",
    "dmax",
    "hdfilmizleink",
    "hdfilmizlevip",
    "sezonlukdizi",
    # 07.12.2026: DiziBox sitesi arama API'sini kaldırdı (/api/v1/search -> 301/Cloudflare 403),
    # eklenti kuruluyor ama aramada hep 0 sonuç veriyor.
    "dizibox",
    "tlctr",
    # 02.12 ölçümü: site login duvarına düşüyor (deokwave.com -> /login/), arama sonuç vermiyor.
    "deokwave",
}


def fetch(url, timeout=30):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    return json.load(urllib.request.urlopen(req, timeout=timeout))


def load_plugins(repo_url):
    repo = fetch(repo_url)
    lists = repo.get("pluginLists")
    if not isinstance(lists, list) or not lists:
        raise ValueError("repo.json pluginLists alanı yok veya boş")
    out = []
    for lst in lists:
        out.extend(fetch(lst))
    if not out:
        raise ValueError("plugin listeleri boş")
    return out


def main():
    merged, seen_names, seen_urls, seen_internal_names = [], set(), set(), set()
    failed_sources = []
    corrected_count = 0
    stats = {}
    for label, url, allow in SOURCES:
        try:
            items = load_plugins(url)
        except Exception as exc:  # tüm kaynakları ölç, eksik listeyi yayımlama
            print(f"UYARI {label}: {exc}")
            stats[label] = 0
            failed_sources.append(label)
            continue
        added = 0
        for it in items:
            name = it.get("name") or it.get("internalName")
            purl = it.get("url")
            if not name or not purl:
                continue
            if allow is not None and name not in allow:
                continue
            key = name.casefold()
            internal = (it.get("internalName") or "").casefold()
            if (key in KOLEKSIYON_ICINDEKILER
                    or internal in KOLEKSIYON_ICINDEKILER
                    or key in OLU_SITELER
                    or internal in OLU_SITELER):
                continue
            if key in seen_names or purl in seen_urls or (internal and internal in seen_internal_names):
                continue
            seen_names.add(key)
            seen_urls.add(purl)
            if internal:
                seen_internal_names.add(internal)
            it, fixed = corrected_plugin(it)
            corrected_count += int(fixed)
            merged.append(it)
            added += 1
        stats[label] = added
        print(f"{label}: {len(items)} kaynak -> {added} alındı")

    if failed_sources:
        raise RuntimeError("eksik kaynak nedeniyle plugins.json korunuyor: " + ", ".join(failed_sources))

    merged.sort(key=lambda x: (x.get("name") or "").casefold())
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(merged, fh, ensure_ascii=False, indent=2)
    print(f"toplam {len(merged)} eklenti -> {OUT}; {corrected_count} sürüm düzeltildi")


if __name__ == "__main__":
    main()
