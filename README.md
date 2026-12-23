# Lilit — CloudStream deposu

Spor/canlı TV, film/dizi/anime ve platform kaynakları; 22.12.2026 gece denetiminden geçen **51 eklenti** (Platformlar eklentisi içinde 11 ayrı kaynak: Netflix, Exxen, Disney+, Prime Video, HBO Max, Apple TV+, TOD, Gain, Tabii, BluTV, Hulu; ayrıca PuhuTV resmi kaynağı).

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

- **Film/dizi/animeler (25 eklenti):** AniArşiv, AnimeciX, Animexe, Animizu, Anizm, TürkçeAnime;
  AsyaWatch, BelgeselX, Dizibox, DiziFilmİzle, Dizilla, Dizipod, Diziyo, Filmmodu,
  FullHDFilmizlesene, HDFilmCehennemi2, IzleAI, JetFilmizle, KultFilmler, SelcukFlix,
  SetFilmIzle, SezonlukDizi, TvDiziler, PuhuTV (puhutv.com resmi API).
- **Platformlar (1 eklenti, 11 kaynak):** Netflix, Exxen, Disney+, Prime Video, HBO Max,
  Apple TV+, TOD, Gain, Tabii, BluTV, Hulu. Kaynak adları yalnızca platform adıdır.
- **Spor/canlı (26 eklenti):** WioSpor ("0 WioSpor"), 1 v10 Spor ("BirdirbirIPTV"), ArdaSpor,
  AslanTV, AtomSpor, BetmatikTV, CanliTV, Catcast TV, çiftd2m ("CiftD2M"), DaddyLive, DomatesTV, JestYayin,
  Kool TV, KralSporHD, MahsunSports, NetVGold, NewTVLive, Ntvs, PapazSports, PatronHD,
  SelcukSports, SporTV, Taraftarium24, TRGoals, vavooSpor, ZbahisTV.
- **22.12.2026 gece:** DiziMag kaldırıldı, Catcast TV geri eklendi; PuhuTV resmi API kaynağı ve Hulu platformu eklendi; Pichive gate düzeltmeleri (Dizilla,
  AsyaWatch, IzleAI), Animexe/TürkçeAnime/AnimeciX/AniArşiv/Animizu/Anizm düzeltmeleri,
  film/dizi kart puanları ve arama API'leri düzeltildi. Ayrıntı:
  `/home/soner/OpenBot/Shared/sirket/cs-standartlari.md`.
- Test: günlük `saglayici-testi.py` + `yeni10-test.py`; raporlar
  `/home/soner/OpenBot/Shared/sirket/saglayici-test-raporu.md`.
- Eski LilitKoleksiyon paketi ve +18 sağlayıcılar hariçtir.
- `build.py` listeyi birleştirir; GitHub Actions günde bir yeniler.

## Not
Depo kurulumu yayınları engelleyen ISS filtrelerini aşmaz; bazı sağlayıcılar için VPN gerekir.
