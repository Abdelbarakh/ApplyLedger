# ApplyLedger

Geliştirme aşamasında · arşiv

Salt okunur Gmail veya MBOX içe aktarımı, yerel SQLite ve Excel raporlarıyla e-postaları düzenleyin.

## Sorun
Başvuru güncellemeleri farklı e-posta dizilerinde ve hesaplarda kaybolabilir.

## Çözüm
Kural tabanlı sınıflandırma ve tekrarları kaldırma ile Excel raporu üretilir. Bulut posta veritabanı yoktur.

## Doğrulama
7 özgün test geçti; sentetik Excel dışa aktarımı başarılı. Gmail ve Windows doğrulanmadı.

## Yerel kullanım
Bağımlılıkları kurup sentetik demoyu çalıştırın. Gerçek e-posta gerekmez.

`python -m pip install -r requirements.txt`

`python tracker.py demo`

## Sınırlar ve yol haritası
Daha yeni yerel sürümü kurtarın; OAuth, Windows ve sınıflandırmayı doğrulayın. Üretime hazır olma iddiası yok.
