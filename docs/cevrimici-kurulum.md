# Oyunu herkese açmak

İki ayrı iş var. Birincisi tek başına yeter: oyun herkese açılır, komşular bilgisayar olur. İkincisi gerçek oyuncuları ekler.

## 1. Adres: GitHub Pages

1. Depoda **Settings → Pages** sayfasını aç.
2. **Source: Deploy from a branch** seç.
3. Dal olarak `beta` ya da `main`, klasör olarak `/ (root)` seç, **Save**'e bas.

Birkaç dakika sonra oyun şu adreste açılır: `https://cinnetcrash.github.io/gobektepe-tarihsel-strateji-oyunu/`
Seçtiğin dala gönderilen her değişiklik bu adrese kendiliğinden yansır.

## 2. Gerçek oyuncular: Supabase

1. supabase.com'da ücretsiz hesap aç, yeni proje kur. Avrupa'ya yakın bir bölge seç. Veritabanı parolasını kendine sakla, oyunda kullanılmaz.
2. Projede **SQL Editor**'ü aç, [`sunucu/kur.sql`](../sunucu/kur.sql) dosyasının tamamını yapıştır, çalıştır.
3. **Connect** penceresinden (ya da **Settings → API Keys**) proje adresini ve `sb_publishable_` ile başlayan anahtarı al.
4. İkisini [`sunucu.js`](../sunucu.js) içine yaz.

`sb_publishable_` anahtarı herkese açık olmak için yapılmıştır. **Secret anahtarı ve veritabanı parolasını depoya, oyuna ya da bir sohbete yazma.**

Canlı maç da aynı projeyi kullanır: Realtime'ın genel kanallarından geçer, tablo ya da ek ayar istemez.

## Bilmen gerekenler

- Canlı maç odası tahmin edilemeyen bir kodla açılır; bağlantıyı bilen odaya girebilir. Kuranın oyunu hangi klanın kimde olduğunu denetler, ama bağlantıyı yalnız güvendiğin kişilere yolla.
- Ücretsiz Supabase projesi bir hafta kadar az kullanılırsa duraklatılır. Önce e-posta gelir; panelden yeniden açılır. O sırada oyun tek kişilik sürer.
- Üyelik ve e-posta yok. Tarayıcı gizli bir anahtar üretir, sunucu yalnız özetini saklar. Klan adları hazır sözcüklerden oluşur, oyuncular birbirine yazı yazamaz.
- Saklananlar: klan adı, yerleşim, çağ, güç, nüfus, son görülme zamanı ve giden gelen kervanlar. Bağlantı adresi yalnız o güne ait bir özet olarak, art arda klan kurulmasını sınırlamak için tutulur.
- 60 gün oynamayanın kaydı, yeni klan kurulurken silinir. Oyuncu isterse Dünya haritasından hemen siler.
- Oyun tarayıcıda hesaplandığı için kendi kaynağını hileyle artıran biri çıkabilir. Sunucu bunun başkasına zararını sınırlar: kervan ve akın büyüklüğü, sıklığı, kayıp (en çok %15) ve koruma süreleri sunucuda ya da savunanın oyununda belirlenir.
- Çevrimiçi klan tarayıcıya bağlıdır; kayıt koduyla başka cihaza taşınmaz.
