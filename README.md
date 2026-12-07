# Lilit — tek CloudStream deposu

Türkçe spor, canlı TV, film ve dizi eklentilerini tek depoda toplar.

## Depo adresi (önerilen)
```
https://raw.githubusercontent.com/sonersimsek85-afk/lilit-cs/main/repo.json
```

Bu doğrudan GitHub adresi ana ve en güvenilir seçenektir.

Kısa adres: **https://v.gd/lilit** (v.gd, hedef adresi gösterir; CloudStream için aşağıdaki doğrudan URL'yi kullanın).

Yedek adresler:
```
https://cdn.jsdelivr.net/gh/sonersimsek85-afk/lilit-cs@main/repo.json
```
Kısa adres ve CDN üçüncü taraf hizmetleridir; sorun olursa doğrudan GitHub adresini kullanın.

## Nasıl eklenir
CloudStream → Ayarlar → Eklentiler → Depo ekle → "Depo URL'si veya kısa kod" alanına yukarıdaki tam adreslerden birini yapıştır → Depo ekle → depo kartından **İndir** → uygulamayı yeniden başlat.

Doğrudan GitHub adresi, uygulama sürümünden bağımsız olarak kullanılabilir.

## İçerik
- `build.py` kaynak depoların eklenti listelerini birleştirir (WioSpor + WioSinema + BTVault'tan
  4 spor/canlı sağlayıcı), isim çakışmalarını ayıklar; LilitKoleksiyon içindeki siteleri, erişimi
  olmayan ve örnek aramada boş dönen eklentileri hariç tutar (şu an **61** eklenti).
- `.github/workflows/sync.yml` her gün 03:17 UTC'de listeyi yeniler.
- +18 sağlayıcılar bilinçli olarak dahil edilmez.

## Not
Depo kurulumu yayınları engelleyen ISS filtrelerini aşmaz; bazı sağlayıcılar (Taraftarium24,
SelcukSports vb.) için VPN gerekir.
