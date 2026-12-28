# Görsellerin kaynağı

Oyundaki yapı, doğa, insan ve hayvan görselleri burada üç boyutlu modellenir, Blender'ın Cycles motoruyla oyunun açısından (30° eğik, 45° dönük) resmi çekilir ve `gorsel/*.js` içinde atlas olarak saklanır.

| Dosya | İşi |
| --- | --- |
| `kit.py` | Kamera, ışık, malzemeler ve ortak parçalar (taş örgü, saz çatı, kütük, küp) |
| `evler.py`, `yapilar.py`, `doga.py` | Evler, öteki yapılar, tapınak, bitkiler ve kayalar |
| `donem.py` | Klasik çağdan 2000'lere yapılar, kuruluş aşamaları, araçlar ve dağlar |
| `insan.py`, `hayvan.py` | Giysili insanlar, duruşlar, atlılar ve hayvanlar |
| `zemin.py`, `doku.py` | Ot ve taş örtüsü, alev, su dalgası |
| `baslik.py`, `caglar.py` | Giriş ekranındaki tablo ve çağ resimleri |
| `uret.py` | Hepsini çizer ve atlaslara dizer |

## Yeniden üretmek

```bash
python -m venv bl && bl/bin/pip install bpy numpy pillow scipy scikit-image
```

```bash
export MH=~/makehuman CIKTI=/tmp/gorsel
```

```bash
for g in bina birim kis dag dagk cag{9..14} cag{9..14}k; do bl/bin/python uret.py ciz $g; done
```

```bash
bl/bin/python uret.py topla && bl/bin/python uret.py topla dag dagk cag{9..14} cag{9..14}k && bl/bin/python doku.py && bl/bin/python zemin.py && bl/bin/python baslik.py && bl/bin/python caglar.py
```

`cag9` … `cag14` çağların atlaslarıdır, `k` ile bitenler kışlıklarıdır; oyun bunları o çağa gelince yükler.

Tek bir görseli yenilemek için `CIKTI` içindeki `.json` dosyasını silip `ciz` adımını yeniden çalıştırmak yeter.

## Lisans

İnsan bedeni, MakeHuman projesinin CC0 (kamu malı) temel modelidir: `base.obj`, `default.mhskel` ve `default_weights.mhw`. Bu üç dosya depoda yoktur; [makehumancommunity/makehuman](https://github.com/makehumancommunity/makehuman) deposunun `makehuman/data` klasöründen indirilip `MH` klasörüne konur. Giysiler, silahlar, hayvanlar, yapılar ve dokular bu depodaki kodla üretilmiştir.
