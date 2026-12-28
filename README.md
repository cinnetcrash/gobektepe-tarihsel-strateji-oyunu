# Taş Tepeler

Göbeklitepe'de geçen, tarayıcıda oynanan izometrik bir gerçek zamanlı strateji oyunu. Age of Empires tarzında, ama çok daha erken başlıyor: karanlıkta dört insan ve sönük bir ocakla.

Önce ateşi yakar, sonra kampını büyütür, dikilitaşları diker ve akınlara karşı koyarsın. Oyunun sonu yok: tamamladığın çemberi gömer, ata mirasıyla güçlenir, aynı vadide yenisini kurarsın.

İkinci bir oyun biçimi de var: klan savaşında aynı vadide bir ila yedi klana karşı oynar, savaşı kazanır ya da kaybedersin. Rakiplerin bilgisayar da olabilir, bağlantı yolladığın arkadaşların da.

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

Yeni oyunda yedi tepeden birini ve zorluğu seçersin. Rehber ilk beş dakikada her adımı bir okla gösterir. İstersen rehbersiz başlayabilirsin.

1. **Topla.** Bir toplayıcı seç, ağaca, yemiş çalısına ya da çakmaktaşına gönder.
2. **Ateşi yak.** 20 odun ve 10 çakmaktaşı birikince ocağı seçip "Ateşi yak" düğmesine bas. İşaret turuncu bölgedeyken üç kez vur.
3. **Kampı büyüt.** Ocaktan toplayıcı yetiştir. Kulübe nüfus sınırını artırır, çevresini açar ve geceleri aydınlatır; ambar taşıma yolunu kısaltır.
4. **Savun.** İlk akın ateşten yaklaşık yedi dakika sonra gelir. Av kampı kurup savaşçı yetiştir. Geceleri ışığın dışında kurtlar dolaşır. Ocak yanarken biten yapılar da çevresini aydınlatır, kurtlar ışıktakilere saldırmaz. İşçi ve savaşçılar kulübe ve kulelere sığınabilir (yapı başına 5 kişi): içeride zarar görmez ve iyileşirler, savaşçılar içeriden ok atar. Boştaki savaşçılar merkeze saldıranın üstüne kendiliğinden gider, sonra yerine döner. İşçiler silahlı düşmandan kaçıp yakındaki eve sığınır, tehlike geçince işine döner. İkisini menüden kapatabilirsin. Vurulan yerin üstünde kırmızı işaret yanar; ekran dışındaysa kenarda ok çıkar, dokununca (ya da N ile) oraya gidersin. En az iki savaşçı seçince Küme, Saf, Kol ve Çember dizilişlerinden birini verebilirsin.
5. **Dikilitaşları dik.** Dikilitaş çağında tapınak çemberini kur. Diktiğin her taş için üç hayvandan birini seçersin; hayvanın gücü çember gömülene kadar sürer.
6. **Çemberi göm.** Tarım çağına ulaşıp 8 dikilitaş dikince tapınağı gömebilirsin. Çember vadide bir höyük olarak kalır; klan, yapılar, çağ ve bilgiler sürer. Kazandığın miras puanlarıyla kalıcı güçler alırsın, ama hayvan güçleri söner ve rakipler güçlenir. Gömülen dikilitaşlar çağ atlarken sayılmaya devam eder. Yeni çemberi başka bir yere ya da höyüğün üstüne kurabilirsin.

Sol üstteki görev sıradaki adımı gösterir. "Otomatik" düğmesini açarsan boş kalan toplayıcılar kendiliğinden işe gider.

### Kontroller

| İşlem | Fare ve klavye | Dokunmatik |
|---|---|---|
| Seç | Sol tık | Dokun |
| Grup seç | Sürükle | "Alan seç" açıkken sürükle |
| Aynı türü seç | Çift tık | Çift dokun |
| Emir ver | Sağ tık | Seçtikten sonra hedefe dokun |
| Eve gir | Kulübeye sağ tık veya "Eve gir" | Kulübeye dokun veya "Eve gir" |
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

- Oyunu kuranın bilgisayarı yürütür. Kuran çıkarsa savaş durur; "Klan savaşına dön" deyince aynı bağlantıyla kaldığı yerden sürer.
- Bağlantısı kopan oyuncunun klanını bilgisayar sürdürür. Aynı tarayıcıyla, aynı bağlantıdan dönünce klanını geri alır.
- "Birlikte bilgisayara karşı"yı seçersen odaya katılan herkes senin takımında olur, boş kalan klanlar size karşı birleşir. Odada her klanın takımını düğmesiyle değiştirebilirsin. Müttefikler yan yana başlar ve aynı yerleri görür.
- Duraklatma ve hız ortaktır, herkes değiştirebilir.
- Oyuncular birbirine yazı yazamaz. Sunucu mesajları taşır, saklamaz.

## Klan savaşı

Giriş ekranındaki "Klan savaşı" düğmesi ayrı bir oyun açar; sonsuz oyunun kaydına dokunmaz. Rakip sayısını (1-7), zorluğunu (Kolay, Orta, Zor), vadiyi ve istersen takımı seçersin (ikiye iki, üçe üç, dörde dört).

- Her klan vadinin bir köşesinde altı kişi ve yanan bir ocakla başlar. Bilgisayar klanları da senin gibi toplar, kurar, çağ atlar ve saldırır.
- **Kazanmak için** rakip ocakları söndür ya da on iki dikilitaşı dikip tapınağını beş dakika koru. Geri sayım başlayınca tapınağın yeri herkese görünür.
- Çember çağla büyür: Dikilitaş çağında 4 taş, sonraki her çağda 2 taş daha.
- Ocağı sönen klan dağılır, ambarının üçte biri yıkana kalır. Ambara ya da stok alanına vuran savaşçı malın bir kısmını kendi klanına taşır.
- Kapıdan yalnız sahibi ve müttefikleri geçer.
- Yapılar, birimlerin giysisi ve ayaklarındaki halka klanın rengindedir. Sol üstteki listeden bir klana dokununca bildiğin ocağına gidersin.
- Akıncı kampı, dünya haritası, görevler ve tapınak gömme bu oyunda yoktur. Savaş tarayıcıda kendi kaydıyla bekler.

## Çağlar

| Çağ | Ne getirir | Geçiş koşulu (kaynaklara ek) |
|---|---|---|
| Ateşten önce | Toplayıcılar ve sönük ocak | |
| Ateş çağı | Kulübe, ambar, av kampı, mızraklı | Ateşi yakmak |
| Dikilitaş çağı | Tapınak çemberi, atölye, okçu, şaman, köpek | 8 kişi |
| Tarım çağı | Siyez tarlası ve ağıl | 3 dikilitaş |
| Çömlek çağı | Taş sur, kapı, gözcü kulesi | 5 dikilitaş |
| Bakır çağı | Bakır savaşçı, kerpiç sur ve kule, sınırsız araştırmalar | 7 dikilitaş |
| Tunç çağı | Ahır, at evcilleştirme, atlı mızraklı, mazgallı sur | 8 dikilitaş |
| Demir çağı | Demir savaşçı, atlı okçu, pul zırh, kesme taş sur | 9 dikilitaş |
| Kale çağı | Zırhlı atlı, kale suru, iki hedefi birden oklayan kale burcu | 10 dikilitaş |
| Altın çağ 1, 2, 3… | Her basamakta toplama, saldırı ve can +%5, yapılar +%10 | Yalnız kaynak, sınırsız |

Sur, kapı ve gözcü kuleleri çağ atladıkça kendiliğinden gelişir: görünüşleri değişir, canları artar; kuleler daha uzağa ve daha sert atar.

Atlılar hızlıdır ama evlere giremez, mızraklılar da onlara %60 daha sert vurur. Tunç çağından sonra akınlara rakip atlılar da katılır (Sakin zorlukta katılmaz).

Ölen insanlar beş saniye yerde kalır, sonra solup kaybolur.

Evler de çağla gelişir: saz kulübe, taş temelli ev, kerpiç ev, iki katlı ev ve taş konak. Her basamak daha çok kişi barındırır ve klanı mutlu eder.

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

Her oyun günü bir mevsimdir ve her dördüncü gün kış gelir. Kışın yabani yiyecek ve tarla yarı verir, ocak iki kat odun yakar, kurtlar çoğalır. Sakin dışındaki zorluklarda klan kışın stoktan yer; geceleri ışığın dışında kalanlar üşür ve can kaybeder, ama bundan ölmez. Sonbaharda stok yapmak gerekir.

Yağmur, toz, sis ve tipi yalnız görüntüdür.

Yükselti oyunu etkiler: yokuş yukarı yürüyen yavaşlar, yüksekten vuran daha sert, aşağıdan vuran daha zayıf vurur. Dereler sığdır; geçilir ama yavaşlatır, içine yalnız sur ve kapı kurulur.

Haritanın karanlık bölgelerinde mağara, ata mezarı, şifalı pınar, obsidyen ocağı, terk edilmiş kamp ve kaya resmi saklıdır. Yanına birini gönderince ödülünü alırsın.

## Zorluk ve başarılar

Sakin, Dengeli ve Çetin olmak üzere üç zorluk var; oyun sırasında menüden değiştirebilirsin. Sakin'de akınlar tek yönden gelir. Dengeli'de üçüncü akından sonra iki, Çetin'de yedinciden sonra üç yöne kadar çıkar. Yağmacılar ambara ve tarlaya, dördüncü akından sonra katılan yıkıcılar sura ve kuleye saldırır. 21 başarının her biri miras puanı verir. Başarılar yenilsen de kaybolmaz.

## Dünya haritası

"Dünya" düğmesi (ya da M) Akdeniz'den Batman'a uzanan haritayı açar. Üstünde seninki dışında on bir vadi var; en yakın birkaçını ateşi yakınca tanırsın, uzaktakiler çağ atladıkça açılır. Komşuları bilgisayar yönetir; istersen yakındakilerin yerine gerçek oyuncular gelir.

- **Kervan:** Her klanın bol bir malı ve aradığı bir mal var. Aradığını götürüp bolca verdiğini istersen kârlı çıkarsın. Karşılık istemezsen hediye olur ve dostluk daha çok artar. Düşman klanların yanından geçen kervan pusuya düşebilir; muhafız ekle.
- **İttifak:** Dostluk 60 olunca 150 yiyecek ve 60 inançla kurulur. Müttefikler büyük akınlardan önce savaşçı yollar.
- **Akın:** Savaşçılarını komşuya yolla. Güç karşılaştırması gönderirken görünür. Ganimet getirir, dostluğu bozar; düşman olan klan öç almak için yola çıkar.

Yoldaki insanlar dönene kadar vadide yoktur. Tapınağı gömünce dünya ve dostluklar değişmez.

### Gerçek komşular

Dünya ekranında "Katıl" düğmesi çıkar. Herkes kendi vadisinde oynar; dört komşu vadiye başka oyuncular yerleşir. Onlara kervan yollayabilir, ittifak kurabilir ya da akın yapabilirsin. Üyelik gerekmez. Yokken gelen akın köyünü yıkmaz, malının en çok %15'ini alır ve seni 8 saat koruma altına sokar. Yeni klanlar ilk 24 saat korunur.

Oyunu bir adreste açmak ve sunucuyu kurmak için: [docs/cevrimici-kurulum.md](docs/cevrimici-kurulum.md)

## Yerleşimler

Göbeklitepe, Karahantepe, Sayburç, Nevali Çori, Çayönü, Aşıklı Höyük ve Çatalhöyük. Her birinin su, orman, taş ve av dengesi farklıdır. Harita her yeni oyunda baştan üretilir.

Vadiler 90×90 karedir; klan savaşı beş altı klanla 112×112, yedi sekiz klanla 136×136 karelik vadide geçer. 0.16'dan önce başlanan oyunlar 64×64'lük haritalarıyla açılır; büyük harita için yeni oyun gerekir.

## Kayıt

Oyun 15 saniyede bir tarayıcıya otomatik kaydedilir. Tarayıcı verilerini silersen ilerleme kaybolur.

Başka cihaza geçmek için Menü → Oyun → Kayıt kodu ile kodu kopyala, öbür cihazda açılış ekranındaki "Kayıt koduyla devam et" düğmesine yapıştır.

## Tarih ve kurgu

Oyun gerçek yerlerden ve buluntulardan esinleniyor, ama bir belgesel değil. İnsanlar ateşi Göbeklitepe'den yüz binlerce yıl önce denetim altına almıştı. Tapınağın bilerek gömüldüğü görüşü de tartışmalı. Oyun menüsündeki "Taşların hikâyesi" bölümü gerçekle kurguyu ayırır.

Sıradaki adımlar: [yol haritası](docs/yol-haritasi.md).

## Dosyalar

| Dosya | İçerik |
|---|---|
| `index.html` | Sayfa ve stiller |
| `data.js` | Çağlar, birimler, yapılar, araştırmalar, yerleşimler, mevsimler, başarılar |
| `dunya.js` | Dünya haritasının kuralları: komşu klanlar, kervan, akın, ittifak |
| `cevrimici.js`, `sunucu.js` | Gerçek oyuncularla bağlantı ve sunucu adresi |
| `sunucu/kur.sql` | Sunucunun tabloları ve kuralları |
| `mac.js` | Canlı maç: oda, bağlantı, emirlerin kurana gitmesi, değişikliklerin misafirlere dağıtılması |
| `savas.js` | Klan savaşı: ortak harita, bilgisayar klanlarının aklı, kazanma kuralları, kayıt |
| `uretim.js` | Kiler, su, atölyeler, sofra ve mutluluk |
| `sim.js` | Oyun kuralları, harita üretimi, yol bulma, kayıt |
| `render.js` | Vadinin bütün çizimleri |
| `gorsel.js`, `gorsel/` | Üç boyutlu modellerden çekilmiş görseller ve onları yükleyen kod |
| `araclar/gorsel/` | O modelleri kuran Blender betikleri |
| `yapi.js` | Ev kademeleri, stok alanı, atölyeler ve ateş çatısı çizimleri |
| `harita.js` | Dünya haritasının çizimi |
| `muzik/` | Üç müzik parçası ve [kaynakları](muzik/KAYNAK.md) |
| `ses.js`, `ses/` | Ses kayıtlarını çalan kod, kayıtlar ve [kaynakları](ses/KAYNAK.md) |
| `ui.js` | Kontroller ve paneller |

Sürüm numarası `data.js` içindeki `VER` değeridir. Değiştirince `index.html` içindeki `?v=` değerlerini de aynı yap; tarayıcılar böylece yeni dosyaları alır.

Oyun saf JavaScript ve Canvas ile yazıldı; görseller `araclar/gorsel` içindeki betiklerle Blender'da modellenip çizildi (insan bedeni: MakeHuman, CC0). Görseller yüklenemezse oyun kodla çizilen eski görünümle sürer. Dışarıdan yalnızca Google Fonts yazı tipleri yüklenir.
