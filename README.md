# Ro-KDE-KWin

Ro-ASD'nin **KWin pencere dekorasyonu eklentisi**. Bugün tek paketi var: `ro-kwin-aurorae`. KDE Aurorae v2 motorundan türetilir; Ro temalarının
(Ro Koyu, Ro Açık) başlık yazısını, düğmeler yalnız sağda olsa bile başlık çubuğunun tam ortasına koyar (Ro-Theme-Docs WD-25). Fedora'nın
`aurorae` ve `kwin` paketlerini değiştirmez; yanına `org.ro.kwin.aurorae` adlı ayrı bir eklenti kurar.

## Köken ve lisans

Eklenti sıfırdan yazılmadı: KDE Aurorae'nin v2 dekorasyon motorundan (GPL-2.0-or-later, © KDE katkıcıları) türetilir. Aurorae'nin telif ve lisans
başlıkları korunur; Ro-ASD değişiklikleri aynı lisansla yayınlanır. Depo Aurorae kaynağını içermez; yalnız Ro yamalarını tutar, paket derlenirken
Aurorae kaynak arşivine uygulanır.

## Ne değiştirir?

| Yama | Ne yapar |
|---|---|
| `0001-aurorae-ro-centre-caption-on-title-bar` | Ortalı başlık, düğme grupları arasına değil tüm başlık çubuğuna göre ortalanır; sığmayan başlık geniş tarafa kayar, düğmelerin altına girmez |
| `0002-aurorae-ro-plugin-and-theme-dir` | Ayrı eklenti `org.ro.kwin.aurorae`; temaları `ro-aurorae/themes/` altında arar (Sistem Ayarları'nda Ro temaları bir kez görünür) |
| `0003-aurorae-ro-tiled-edges` | Ekran kenarına yapıştırılmış (Quick Tile) pencere o kenarda köşesiz çizilir, orada kenarlık ve dolgu kalmaz; öbür kenarlar ve yapıştırılmamış pencereler değişmez |
| `0004-aurorae-ro-follow-colour-scheme` | `[General] FollowColorScheme=true` olan Ro temalarında başlık yazısı ve SVG renkleri KDE renk şemasını izler; şema değişince açık pencerelerin başlık çubuğu ve düğmeleri hemen yeniden çizilir |

Temalar (`/usr/share/ro-aurorae/themes/RoDark`, `RoLight`) ve `kwinrc` içindeki `library=org.ro.kwin.aurorae` ayarı Ro-Theme'den gelir.
Düğme ipuçlarının çevirisi ve tema ayar sayfası Fedora'nın `aurorae` paketindendir.

## Bu depo ne değildir?

- KWin'in ya da Aurorae'nin fork'u değildir; KDE kaynak ağacı vendörlenmez.
- Renk şemaları, dekorasyon temaları, `kwinrc` varsayılanları: `Ro-Theme`.
- Qt widget stili: `Ro-Style`.

## Deneme (kurmadan)

Derlenmiş eklenti bir klasöre `org.kde.kdecoration3/org.ro.kwin.aurorae.so` olarak konur, iç içe bir KWin `QT_PLUGIN_PATH` ile başlatılır:

    QT_PLUGIN_PATH=/yol/plugins:/usr/lib64/qt6/plugins kwin_wayland --virtual ...

Temalar o oturumun `XDG_DATA_HOME/ro-aurorae/themes` altına kopyalanır, `kwinrc`'de `[org.kde.kdecoration2] library=org.ro.kwin.aurorae`.

## Yapı

```text
.roasd/                 Ro-ASD component metadata
docs/                   Mimari ve yama kaynak notu şablonu
patches/aurorae/        Aurorae kaynağına uygulanan yamalar (her yamanın yanında .md kaynak notu)
packaging/fedora/       ro-kwin-aurorae.spec ve sürüm notları
scripts/, tests/        Doğrulama ve yamaların Aurorae arşivine uygulanma testi
```

## Sürüm

`vX.Y.Z` etiketi (= `VERSION` = spec `Version`) RPM'leri, `SHA256SUMS`, `component-artifact-manifest-v1.json` ve attestation'larla
bir GitHub sürümü yayınlar (`.github/workflows/release.yml`). Ro-Infrastructure hattı bu sürümü alıp imzalar ve `packages.ro-asd.org`
dev → beta → stable kanallarına çıkarır (`config/release.json` içindeki `ro-kwin-aurorae` kaydı).
