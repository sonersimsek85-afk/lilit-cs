# Lilit — CloudStream deposu

Spor/canlı TV, film/dizi/anime ve platform kaynakları; 22.12.2026 gece denetiminden geçen **50 eklenti** (Platformlar eklentisi içinde 10 ayrı kaynak: Netflix, Exxen, Disney+, Prime Video, HBO Max, Apple TV+, TOD, Gain, Tabii, BluTV).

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

## İçerik

- **Film/dizi/animeler (24 eklenti):** AniArşiv, AnimeciX, Animexe, Animizu, Anizm, TürkçeAnime;
  AsyaWatch, BelgeselX, Dizibox, DiziFilmİzle, Dizilla, Dizipod, Diziyo, Filmmodu,
  FullHDFilmizlesene, HDFilmCehennemi2, IzleAI, JetFilmizle, KultFilmler, SelcukFlix,
  SetFilmIzle, SezonlukDizi, TvDiziler.
- **Platformlar (1 eklenti, 10 kaynak):** Netflix, Exxen, Disney+, Prime Video, HBO Max,
  Apple TV+, TOD, Gain, Tabii, BluTV. Kaynak adları yalnızca platform adıdır.
- **Spor/canlı (26 eklenti):** WioSpor ("0 WioSpor"), 1 v10 Spor ("BirdirbirIPTV"), ArdaSpor,
  AslanTV, AtomSpor, BetmatikTV, CanliTV, Catcast TV, çiftd2m ("CiftD2M"), DaddyLive, DomatesTV, JestYayin,
  Kool TV, KralSporHD, MahsunSports, NetVGold, NewTVLive, Ntvs, PapazSports, PatronHD,
  SelcukSports, SporTV, Taraftarium24, TRGoals, vavooSpor, ZbahisTV.
- **22.12.2026 gece:** DiziMag ve Catcast TV kaldırıldı; Pichive gate düzeltmeleri (Dizilla,
  AsyaWatch, IzleAI), Animexe/TürkçeAnime/AnimeciX/AniArşiv/Animizu/Anizm düzeltmeleri,
  film/dizi kart puanları ve arama API'leri düzeltildi. Ayrıntı:
  `/home/soner/OpenBot/Shared/sirket/cs-standartlari.md`.
- Test: günlük `saglayici-testi.py` + `yeni10-test.py`; raporlar
  `/home/soner/OpenBot/Shared/sirket/saglayici-test-raporu.md`.
- Eski LilitKoleksiyon paketi ve +18 sağlayıcılar hariçtir.
- `build.py` listeyi birleştirir; GitHub Actions günde bir yeniler.

## Not
Depo kurulumu yayınları engelleyen ISS filtrelerini aşmaz; bazı sağlayıcılar için VPN gerekir.
