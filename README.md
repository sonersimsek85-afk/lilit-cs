# Lilit — CloudStream deposu

Spor/canlı TV ve film/dizi eklentileri; 20.12.2026 testinden geçen 55 kaynak.

## Depo adresi
```
https://raw.githubusercontent.com/sonersimsek85-afk/lilit-cs/main/repo.json
```

Kısa kod: **`!lilit`**

> CloudStream **4.9.0 ve üzeri** gerekir: `!` ile başlayan shortcode'lar py.md üzerinden çözülür.

Yedek adresler:
```
https://py.md/lilit
https://cdn.jsdelivr.net/gh/sonersimsek85-afk/lilit-cs@main/repo.json
```

## İçerik (55 eklenti)
- **27 film/dizi/anime kaynağı:** AnimeciX, AsyaWatch, BelgeselX, DiziMag, Dizipod, FullHDFilmizlesene,
  HDFilmCehennemi2, HDFilmDelisi, IzleAI, JetFilmizle, KultFilmler, RareFilmm, SelcukFlix,
  SezonlukDizi, SetFilmIzle, SinemaTV, TvDiziler; **yeni 10:** AniArşiv, Animexe, Animizu, Anizm,
  Dizibox, DiziFilmİzle, Dizilla, Diziyo, Filmmodu, TürkçeAnime.
- **28 spor/canlı kaynağı:** 0 WioSpor, 1 v10 Spor, ArdaSpor, AslanTV, AtomSpor, BasketballReplays,
  BasketballVideo, BetmatikTV, CanliTV, Catcast TV, çiftd2m, DaddyLive, DomatesTV, JestYayin,
  Kool TV, KralSporHD, MahsunSports, NetVGold, NewTVLive, Ntvs, PapazSports, PatronHD,
  SelcukSports, SporTV, Taraftarium24, TRGoals, vavooSpor, ZbahisTV.
- **20.12.2026 tamir turu:** 19.12'de 0/10 kalan 18 kaynaktan 10'u güncel adres/katalogla geri kazanıldı
  (1 v10 Spor, AtomSpor 523.top, çiftd2m katalog, Kool TV kool.ws, KralSporHD 9.xyz, MahsunSports 66.xyz,
  PapazSports 1039.pro, PatronHD 10.cfd, SelcukSports xyz, TRGoals 184.top). Erişilemeyen 8 kaynağın
  (BeyazElma, KoalaTV, LeoTV, Mien TV, RecTV, StbTV, Streamed, TimStreams)
  yerine aynı upstream repolardan doğrulanmış 10 yeni kaynak eklendi
  (BelgeselX, DaddyLive, FullHDFilmizlesene, HDFilmDelisi, Ntvs, SelcukFlix, SetFilmIzle, SinemaTV, TvDiziler, ZbahisTV).
- Not: InatTV testi geçmesine rağmen upstream eklenti dosyası bozuk olduğu için kurulamadı; yerine FullHDFilmizlesene eklendi.
  RecTV servisi a.prectv70.lol üzerinde canlı görünse de eklenti eski a.prectv71.lol adresine sabit olduğu için geri alınmadı.
- Test sonucu: **45/45 geçti**; 36 kaynak 10/10, 9 kaynak kısmi (≥1/10). Rapor:
  `/home/soner/OpenBot/Shared/sirket/saglayici-test-raporu.md`.
- Eski LilitKoleksiyon paketi ve +18 sağlayıcılar hariçtir.
- `build.py` listeyi birleştirir; GitHub Actions günde bir yeniler.

## Not
Depo kurulumu yayınları engelleyen ISS filtrelerini aşmaz; bazı sağlayıcılar için VPN gerekir.
