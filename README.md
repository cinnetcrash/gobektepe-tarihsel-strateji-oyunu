# Taş Tepeler

Göbeklitepe'de geçen, tarayıcıda oynanan izometrik bir gerçek zamanlı strateji oyunu. Age of Empires tarzında, ama çok daha erken başlıyor: karanlıkta dört insan ve sönük bir ocakla.

Aynı vadide başka klanlarla başlarsın: rakiplerin bağlantı yolladığın arkadaşların, bilgisayar klanları ya da ikisi birden olabilir. Kampını büyütür, dikilitaşları diker, on beş çağ ilerleyip 2000'lere varırsın. Rakip ocakları söndüren ya da on iki taşlık çemberini beş dakika koruyan vadiyi alır.

Oyun Türkçe. Bilgisayarda ve telefonda çalışır.

## Beta

Oyun beta aşamasında. Takıldığın yeri ya da hatayı oyun içinden bildirebilirsin: Menü → Geri bildirim. Form GitHub hesabı ister ve herkese açıktır; sürüm, gün ve zorluk bilgisi kendiliğinden eklenir.

## Çalıştırma

Kurulum ya da derleme gerekmez. Depoyu indirip `index.html` dosyasını tarayıcıda aç. Yerel bir sunucuyla çalıştırmak istersen:

```bash
python3 -m http.server 8000
```

Ardından tarayıcıda `http://localhost:8000` adresine git.

## Nasıl oynanır

Giriş ekranında "Arkadaşlarınla oyna" ya da "Bilgisayar klanlarına karşı"yı seç. Rakip sayısını (1-7), zorluğu, takımı, başlangıç çağını ve vadiyi belirle. İlk savaşında rehber her adımı bir okla gösterir.

1. **Topla.** Bir toplayıcı seç; ağaca, yemiş çalısına, taşa ya da çakmaktaşına gönder.
2. **Köyü büyüt.** Ocaktan toplayıcı yetiştir. Ev nüfus sınırını artırır, çevresini açar ve geceleri aydınlatır; ambar taşıma yolunu kısaltır. Evler üç adımda yükselir: temel, duvar, çatı.
3. **Çağ atla.** Kaynak ve dikilitaş biriktirip ocaktan sonraki çağa geç. Her çağda yapıların biçimi değişir; yeni birlikler, yapılar ve buluşlar açılır.
4. **Savun.** Av kampı (sonra kışla) kurup savaşçı yetiştir. Geceleri ışığın dışında kurtlar dolaşır. İşçi ve savaşçılar evlere ve kulelere sığınabilir (yapı başına 5 kişi): içeride zarar görmez ve iyileşirler, savaşçılar içeriden atış yapar. Boştaki savaşçılar merkeze saldıranın üstüne kendiliğinden gider, sonra yerine döner. İşçiler silahlı düşmandan kaçıp yakındaki eve sığınır. İkisini menüden kapatabilirsin. Vurulan yerin üstünde kırmızı işaret yanar; ekran dışındaysa kenarda ok çıkar, dokununca (ya da N ile) oraya gidersin. En az iki savaşçı seçince Küme, Saf, Kol ve Çember dizilişlerinden birini verebilirsin.
5. **Dikilitaşları dik.** Dikilitaş çağında tapınak çemberini kur. Diktiğin her taş için üç hayvandan birini seçersin; hayvanın gücü klanında kalır.

"Otomatik" düğmesini açarsan boş kalan toplayıcılar kendiliğinden işe gider.

### Kontroller

| İşlem | Fare ve klavye | Dokunmatik |
|---|---|---|
| Seç | Sol tık | Dokun |
| Grup seç | Sürükle | "Alan seç" açıkken sürükle |
| Aynı türü seç | Çift tık | Çift dokun |
| Emir ver | Sağ tık | Hedefe basılı tut ya da “Gönder”e basıp hedefe dokun (tek dokunuş yalnız seçer) |
| Eve gir | Kulübeye sağ tık veya "Eve gir" | Kulübeye basılı tut veya "Eve gir" |
| Evden çıkar | Kulübeyi seç, "Dışarı çıkar" | Aynı |
| Haritayı kaydır | Ok tuşları veya orta tuşla sürükle | Parmakla sürükle |
| Yakınlaştır | Tekerlek | İki parmak |
| Yapı yerleştir | Sol tık | Yere dokun, onaylamak için aynı yere tekrar dokun |

Klavye kısayolları:

- `Boşluk`: duraklat
- `H`: ocağa dön
- `.`: sıradaki boşta toplayıcı
- `,`: bütün savaşçılar
- `Ctrl` + `1`–`9`: grup kur, `1`–`9`: grubu çağır
- `Esc`: seçimi ya da yerleştirmeyi iptal et
- Paneldeki harfler: o düğmenin işlemi

## Canlı maç

Klan savaşını kurarken "Arkadaşlarla"yı seçersen bir oda açılır ve bir bağlantı çıkar. Bağlantıyı açan herkes boş bir klana oturur; en çok sekiz kişi oynar, boş kalan klanları bilgisayar yönetir.

- Oyunu kuranın bilgisayarı yürütür. Kuran çıkarsa savaş durur; "Savaşa dön" deyince aynı bağlantıyla kaldığı yerden sürer.
- Bağlantısı kopan oyuncunun klanını bilgisayar sürdürür. Aynı tarayıcıyla, aynı bağlantıdan dönünce klanını geri alır.
- "Birlikte bilgisayara karşı"yı seçersen odaya katılan herkes senin takımında olur, boş kalan klanlar size karşı birleşir. Odada her klanın takımını düğmesiyle değiştirebilirsin. Müttefikler yan yana başlar ve aynı yerleri görür.
- Duraklatma ve hız ortaktır, herkes değiştirebilir.
- Oyuncular birbirine yazı yazamaz. Sunucu mesajları taşır, saklamaz.

## Savaşın kuralları

- Her klan vadinin bir köşesinde altı kişi ve yanan bir ocakla başlar; ileri bir çağdan başlanırsa o çağın köyü ve bilgileri hazır gelir. Bilgisayar klanları da senin gibi toplar, kurar, çağ atlar ve saldırır.
- **Kazanmak için** rakip ocakları söndür ya da on iki dikilitaşı dikip tapınağını beş dakika koru. Geri sayım başlayınca tapınağın yeri herkese görünür.
- Çember çağla büyür: Dikilitaş çağında 4 taş dikilebilir, 2000'lerde on ikinin hepsi.
- Ocağı sönen klan dağılır, ambarının üçte biri yıkana kalır. Ambara ya da stok alanına vuran savaşçı malın bir kısmını kendi klanına taşır.
- Kapıdan yalnız sahibi ve müttefikleri geçer.
- Yapılar, birimlerin giysisi ve ayaklarındaki halka klanın rengindedir. Sol üstteki listeden bir klana dokununca bildiğin ocağına gidersin.
- 0.24'ten önceki tek kişilik sonsuz oyun kaldırıldı. O oyunun tarayıcıdaki kaydı silinmez, ama açılamaz.

## Çağlar

| Çağ | Ne getirir | Yapıların biçimi |
|---|---|---|
| Ateşten önce, Ateş | Toplayıcılar, kulübe, ambar, av kampı, mızraklı | Saz kulübe |
| Dikilitaş, Tarım | Tapınak çemberi, atölye, okçu, şaman, köpek, tarla, ağıl | Taş temelli ev |
| Çömlek, Bakır | Taş sur, kapı, gözcü kulesi, bakır savaşçı | Kerpiç ev |
| Tunç, Demir | Ahır ve atlılar, tablet evi (yazı, takvim, matematik), demir savaşçı | İki katlı ev |
| Kale | Zırhlı atlı, kale suru, iki hedefi birden vuran burç | Taş konak |
| Klasik | Lejyoner, balista, kuşatma atölyesi, akademi | Sütunlu, kiremit çatılı Roma evi |
| Ortaçağ | Şövalye, arbaletçi, medrese | Ahşap iskeletli ev, yuvarlak burç |
| Barut | Tüfekli, top, üniversite, dökümhane | Cumbalı Osmanlı evi |
| Sanayi | Piyade, fabrika; buhar, elektrik | Tuğla ev ve baca |
| Dünya savaşları | Tank, seri üretim, penisilin | Beton sığınak ve yapılar |
| 2000'ler | Modern asker, ana muharebe tankı, araştırma merkezi; internet, uydu, gen | Cam ve çelik |

Çağ geçişi kaynak ve belli sayıda dikilitaş ister. 2000'lerden sonra "gelecek adımı" araştırmaları sınırsız sürer.

Bütün büyük buluşlar okulda araştırılır. Okul tunç çağında tablet evi olarak kurulur, çağla akademi, medrese, üniversite ve araştırma merkezine döner.

Balista, top ve tank yapılara karşı güçlüdür. Tanka ve topa ok ve kurşun az işler.

Sur, kapı ve kuleler çağ atladıkça kendiliğinden gelişir: görünüşleri değişir, canları artar; kuleler daha uzağa ve daha sert atar.

Atlılar hızlıdır ama evlere giremez, mızraklılar da onlara %60 daha sert vurur.

Ölen insanlar beş saniye yerde kalır, sonra solup kaybolur.

Her basamakta ev daha çok kişi barındırır ve klanı mutlu eder.

## Kiler, su ve mutluluk

Odun, taş, çakmaktaşı ve silahlar stok alanında, yiyecek ve içki ambarda durur; ocak hepsini kabul eder. Yığınlar stokla birlikte büyür. Üstteki yüze dokununca kiler açılır.

| Yapı | Yaptığı iş |
|---|---|
| Silah ustası | Odun ve çakmaktaşından mızrak ve ok. Mızraklı için mızrak, okçu için ok gerekir; atılan her ok stoktan düşer, ok bitince okçular taş atar |
| Değirmen | Tahıldan un |
| Fırın | Undan ekmek |
| Elma bahçesi | Elma |
| Şıra evi | Elmadan şarap |
| Ateş yeri | Ocaktan uzakta ışık; gece odun yakar |

Klan sürekli yer ve içer. Sofrada ne kadar çok çeşit varsa klan o kadar mutlu olur; açlık, susuzluk, kalabalık ve ölümler mutluluğu düşürür. Mutlu klan daha hızlı toplar ve üretir. Suyu dereden işçiler taşır; deredeki balık sürülerinden balık tutulur.

## Mevsimler ve keşif

Üstteki takvim ay ve yıl gösterir. Bir gündüz ve gece bir mevsim, yani üç ay sürer; kış Aralık'ta gelir. Kışın yabani yiyecek ve tarla yarı verir, ocak iki kat odun yakar, kurtlar çoğalır. Klan kışın stoktan daha çok yer; geceleri ışığın dışında kalanlar üşür ve can kaybeder, ama bundan ölmez. Sonbaharda stok yapmak gerekir.

Yağmur, toz, sis ve tipi yalnız görüntüdür.

Yükselti oyunu etkiler: yokuş yukarı yürüyen yavaşlar, yüksekten vuran daha sert, aşağıdan vuran daha zayıf vurur. Dereler sığdır; geçilir ama yavaşlatır, içine yalnız sur ve kapı kurulur.

Dağlardan geçilmez, üstlerine yapı kurulmaz; aralarındaki geçitler savunmaya yarar. Arkasında senden biri varsa dağ saydamlaşır.

Haritanın karanlık bölgelerinde mağara, ata mezarı, şifalı pınar, obsidyen ocağı, terk edilmiş kamp ve kaya resmi saklıdır. Yanına birini gönderince ödülünü alırsın.

## Yerleşimler

Göbeklitepe, Karahantepe, Sayburç, Nevali Çori, Çayönü, Aşıklı Höyük ve Çatalhöyük. Her birinin su, orman, taş ve av dengesi farklıdır. Harita her savaşta baştan üretilir.

Vadiler 90×90 karedir; klan savaşı beş altı klanla 112×112, yedi sekiz klanla 136×136 karelik vadide geçer.

## Kayıt

Savaş 15 saniyede bir tarayıcıya kaydedilir; giriş ekranındaki "Savaşa dön" ile sürer. Canlı maçta kaydı oyunu kuran tutar. Tarayıcı verilerini silersen ilerleme kaybolur.

## Tarih ve kurgu

Oyun gerçek yerlerden ve buluntulardan esinleniyor, ama bir belgesel değil. İnsanlar ateşi Göbeklitepe'den yüz binlerce yıl önce denetim altına almıştı. Oyun menüsündeki "Taşların hikâyesi" bölümü gerçekle kurguyu ayırır.

Sıradaki adımlar: [yol haritası](docs/yol-haritasi.md).

Oyunu bir adreste açmak ve sunucuyu kurmak için: [docs/cevrimici-kurulum.md](docs/cevrimici-kurulum.md)

## Dosyalar

| Dosya | İçerik |
|---|---|
| `index.html` | Sayfa ve stiller |
| `data.js` | Çağlar, birimler, yapılar, araştırmalar, yerleşimler, mevsimler, başarılar |
| `sunucu.js` | Canlı maç sunucusunun adresi |
| `dunya.js`, `harita.js`, `cevrimici.js` | Eski tek kişilik oyunun dünya haritası; menülerde açılmaz |
| `sunucu/kur.sql` | Sunucunun tabloları ve kuralları |
| `mac.js` | Canlı maç: oda, bağlantı, emirlerin kurana gitmesi, değişikliklerin misafirlere dağıtılması |
| `savas.js` | Klan savaşı: ortak harita, bilgisayar klanlarının aklı, kazanma kuralları, kayıt |
| `uretim.js` | Kiler, su, atölyeler, sofra ve mutluluk |
| `sim.js` | Oyun kuralları, harita üretimi, yol bulma, kayıt |
| `render.js` | Vadinin bütün çizimleri |
| `gorsel.js`, `gorsel/` | Üç boyutlu modellerden çekilmiş görseller ve onları yükleyen kod |
| `araclar/gorsel/` | O modelleri kuran Blender betikleri |
| `yapi.js` | Ev kademeleri, stok alanı, atölyeler ve ateş çatısı çizimleri |
| `muzik/` | Üç müzik parçası ve [kaynakları](muzik/KAYNAK.md) |
| `ses.js`, `ses/` | Ses kayıtlarını çalan kod, kayıtlar ve [kaynakları](ses/KAYNAK.md) |
| `ui.js` | Kontroller ve paneller |

Sürüm numarası `data.js` içindeki `VER` değeridir. Değiştirince `index.html` içindeki `?v=` değerlerini de aynı yap; tarayıcılar böylece yeni dosyaları alır.

Oyun saf JavaScript ve Canvas ile yazıldı; görseller `araclar/gorsel` içindeki betiklerle Blender'da modellenip çizildi (insan bedeni: MakeHuman, CC0). Görseller yüklenemezse oyun kodla çizilen eski görünümle sürer. Dışarıdan yalnızca Google Fonts yazı tipleri yüklenir.
