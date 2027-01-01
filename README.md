# Lilit — CloudStream deposu

Spor/canlı TV, film/dizi/anime ve platform kaynakları; 27.12.2026 akşam güncellemesiyle **41 eklenti** (Platformlar eklentisi içinde 11 ayrı kaynak: Netflix, Exxen, Disney+, Prime Video, HBO Max, Apple TV+, TOD, Gain, Tabii, BluTV, Hulu; ayrıca PuhuTV resmi kaynağı).

## Depo adresi
```
https://raw.githubusercontent.com/sonersimsek85-afk/lilit-cs/main/repo.json
```

Kısa adres: **`https://v.gd/lilit`** (repo.json'a yönlendirir)

Yedek adresler:
```
https://cdn.jsdelivr.net/gh/sonersimsek85-afk/lilit-cs@main/repo.json
cloudstreamrepo://raw.githubusercontent.com/sonersimsek85-afk/lilit-cs/main/repo.json
```

> Not (23.12.2026): `!lilit` kısa kodu ve `https://py.md/lilit` çalışmıyor; py.md alan adı DNS'te artık yok (NXDOMAIN). CloudStream'de `!` ile başlayan kısa kodlar py.md'ye, düz kelimeler cutt.ly'ye gider; ikisi de bu depo için kullanılmaz. Tam adresi veya `https://v.gd/lilit` adresini yapıştırın.

## İçerik

- **Film/dizi/animeler (24 eklenti):** AniArşiv, AnimeciX, Animexe, Animizu, Anizm, TürkçeAnime;
  AsyaWatch, BelgeselX, Dizibox, DiziFilmİzle, Dizilla, Dizipod, Diziyo, Filmmodu,
  FullHDFilmizlesene, HDFilmCehennemi2, IzleAI, JetFilmizle, KultFilmler, SelcukFlix,
  SetFilmIzle, SezonlukDizi, TvDiziler, PuhuTV (puhutv.com resmi API).
- **Platformlar (1 eklenti, 11 kaynak):** Netflix, Exxen, Disney+, Prime Video, HBO Max,
  Apple TV+, TOD, Gain, Tabii, BluTV, Hulu. Kaynak adları yalnızca platform adıdır.
- **Spor/canlı (16 eklenti):** WioSpor ("0 WioSpor"), 1 v10 Spor ("BirdirbirIPTV"), ArdaSpor,
  AslanTV, BetmatikTV, CanliTV, Catcast TV, çiftd2m ("CiftD2M"),
  Kool TV, KralSporHD, NetVGold, PatronHD,
  SporTV, Taraftarium24, vavooSpor, ZbahisTV.
- **22.12.2026 gece:** DiziMag kaldırıldı, Catcast TV geri eklendi; PuhuTV resmi API kaynağı ve Hulu platformu eklendi; Pichive gate düzeltmeleri (Dizilla,
  AsyaWatch, IzleAI), Animexe/TürkçeAnime/AnimeciX/AniArşiv/Animizu/Anizm düzeltmeleri,
  film/dizi kart puanları ve arama API'leri düzeltildi. Ayrıntı:
  `/home/soner/OpenBot/Shared/sirket/cs-standartlari.md`.
- **27.12.2026 akşam:** Açık kalan 5 spor/canlı kaynağı çıkarıldı (DomatesTV Firebase App Check 401; NewTVLive ve DaddyLive dembed Turnstile/PoW 403; TRGoals CDN Cloudflare 403; Ntvs cdnlive 453/dlhd 403). Depo 46 → **41 eklenti**.
- **01.01.2027:** DiziLife alan adı `dizi93.life` olarak güncellendi (Platformlar 4; 11 platformun tamamı açık, kartlar geliyor). ArdaSpor eklentisi `ardaspor50.top` adresine yamandı (test 10/10).
- **27.12.2026 haftalık:** Pichive NP_GATE yeni biçimi (sha256(gateN+secret+nonce+secret)[word] >>> shift) AsyaWatch 15, Dizilla 15, IzleAI 17'ye eklendi; 0/10 kalan 5 spor kaynağı (AtomSpor, JestYayin, MahsunSports, PapazSports, SelcukSports) erişilemediği için kaldırıldı.
- Test: günlük `saglayici-testi.py` + `yeni10-test.py`; raporlar
  `/home/soner/OpenBot/Shared/sirket/saglayici-test-raporu.md`.
- Eski LilitKoleksiyon paketi ve +18 sağlayıcılar hariçtir.
- `build.py` listeyi birleştirir; GitHub Actions günde bir yeniler.

## Not
Depo kurulumu yayınları engelleyen ISS filtrelerini aşmaz; bazı sağlayıcılar için VPN gerekir.
