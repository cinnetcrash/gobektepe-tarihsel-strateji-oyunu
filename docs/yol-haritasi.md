# Yol haritası: ortak dünya

Hedef: vadin daha büyük bir dünyanın parçası olsun, başka oyuncular komşu vadilere yerleşebilsin.

## Seçilen yol

0.24'ten beri tek oyun biçimi klan savaşı: aynı vadide 2-8 klan oynar, savaşın sonu vardır. Rakipler arkadaşlar, bilgisayar klanları ya da ikisi birden olabilir. Tek kişilik sonsuz oyun ve dünya haritası menülerden kalktı; kaydı silinmez.

## Adımlar

1. **0.10 görsel ve zorluk (bitti).** Yükseltili arazi, yapı ve insan ayrıntısı, hava olayları. Akınlar birkaç yönden gelir, yağmacılar ambara, yıkıcılar sura yönelir, kış sertleşir. "Sakin" kolay kalır.
2. **0.11 büyük dünya (bitti).** Göbeklitepe'den Çatalhöyük'e bölge haritası. Komşu vadilere kervan ve akıncı gönderilir. Komşular önce bilgisayar klanları.
3. **0.12 gerçek oyuncular (bitti).** Boş vadilere insanlar yerleşir. Oyuncu yokken gelen akın, bıraktığı savunmaya karşı hesaplanır ve kaybı sınırlıdır.
4. **0.13 arazi ve savunma (bitti).** Belirgin tepeler, yürünebilen dereler. Savaşçılar merkezi kendiliğinden savunur, işçiler saldırıdan kaçar.
5. **0.14 saldırı işareti ve diziliş (bitti).** Saldırı yerini gösteren işaret ve ok. Savaşçılar için küme, saf, kol ve çember.
6. **0.15 yeni çağlar ve atlar (bitti).** Bakırdan sonra Tunç, Demir, Kale ve sınırsız altın çağ. Çağla gelişen sur, kapı ve kule; ahır ve atlılar; ölenler beş saniye yerde kalır.
7. **0.16 büyük harita ve yeni insanlar (bitti).** Vadi alanı iki kat. İnsanlar eklemli çizilir: yüz, arkadan görünüş, kadın ve erkek, gerçek yürüme, çalışma ve vuruş hareketleri.
8. **0.17 kiler ve üretim (bitti).** Stok alanı, un, ekmek, şarap, et ve balık; dereden su; mutluluk; mızrak ve ok yapımı; çatılı ocak ve ikinci ateş; çağla gelişen evler; daha kısa günler; gerçek ses kayıtları.
9. **0.18 gerçekçi görseller (bitti).** Bütün yapılar, bitkiler, insanlar ve hayvanlar üç boyutlu modellerden çizildi; sekiz yöne bakan birimler, gerçekçi ateş ve su, yeni zemin, yeni giriş ekranı.
10. **0.19 klan savaşı (bitti).** Aynı vadide bir ila üç bilgisayar klanına karşı savaş: üç zorluk, istenirse takım, klan renkleri, ocak yıkma ya da çemberi koruma zaferi, ayrı kayıt.
11. **0.20 canlı maç (bitti).** Bağlantıyla 2-4 kişilik klan savaşı. Oyunu kuranın bilgisayarı yürütür, sunucu yalnız mesaj taşır; bağlantısı kopanın klanını bilgisayar sürdürür. Klan rengi yapılarda ince bir şerit oldu.
12. **0.21 birlikte bilgisayara karşı (bitti).** Canlı maçta oyuncular aynı takımda, bilgisayar klanları karşıda. Odada her klanın takımı değiştirilebilir.
13. **0.22 sekiz klan (bitti).** Büyük vadi, sekiz başlangıç yeri, dört yeni renk, sekiz kişilik oda. Kare hızı klan sayısıyla düşmez; kuranın bilgisayarındaki hesap yükü dört klana göre iki üç katıdır.
14. **0.23 yerinde gömme (bitti).** Göç kalktı; tapınak aynı vadide gömülüp höyük olur, oyun sürer. 76 gerçek ses kaydı, uzaklık ve yankı; ayrıntılı giriş sayfası ve tepe seçimi; yarı boy yapı menüsü.
15. **0.24 on beş çağ (bitti).** Klasik çağdan 2000'lere altı yeni çağ; her birinin mimarisi, birlikleri ve giysileri ayrı. Okul ve kuşatma atölyesi, on yedi buluş, balistadan tanka ağır silahlar. Dağlar, üç adımda yükselen yapılar, işine yakın duran işçiler, savaşa ileri çağdan başlama. Tek kişilik oyun kalktı.
16. **0.25 telefon (beta).** İnce üst çubuk, ay ve yıl takvimi, küçük uyarılar. Dokunmak yalnız seçer; emir basılı tutarak ya da "Gönder" düğmesiyle verilir.

## Kurallar

- Eski kayıtlar açılmaya devam eder. Dışarıdan gelen her veri `checkSave` gibi bir denetimden geçer.
- Hava yalnız görüntüdür. Yükselti yürüyüşü ve vuruşu etkiler, yol bulmayı değiştirmez.
- Yavaş cihazlarda süsler kendiliğinden kapanır.
