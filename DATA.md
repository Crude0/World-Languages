**Türkçe** · [English](DATA.en.md)

# Veri: kaynaklar, yöntem ve sınırlar

Bu belge haritadaki her sayının nereden geldiğini, nasıl hesaplandığını ve nerede
zayıf olduğunu anlatır. Rakamların hepsi **yaklaşıktır**; büyüklük mertebesi
olarak okunmalı, ondalık hassasiyetle değil.

## Katmanlar

| Katman | Dosya | Kapsam | Ne anlatır |
|---|---|---|---|
| Çoğunluk dili | `src/build_data.py` içindeki `C` | 234/234 | Ülkede en çok kişinin evde konuştuğu dil; ortak dil çoğunlukla ikinci dilse en büyük ev dili |
| Evde konuşulan diller | `src/lang_mix.py` (`MIX`) | 234/234 | Ana dil paylarının dağılımı |
| Göçmen/azınlık kuyruğu | `src/diaspora.py` | 56 ülke, 440 satır | %1'in altında kalan topluluklar, %0,05'e kadar |
| İkinci dil | `src/lang_mix.py` (`L2`) | 189/234 | Ana dili olmadığı hâlde sohbet edecek düzeyde konuşulan diller |
| Nüfus | `src/population.py` | 234/234 | BM 2024 tahmini, bin kişi |
| Eyalet / il | `src/subdiv.py` | 507 bölge, 18 ülke | Bölge bazında dil dağılımı ve nüfus |
| Yazı sistemi | `src/layers.py` (`SCRIPT_FIX`, `SCRIPT2`) | 155/155 dil | Dilin hangi alfabeyle yazıldığı; iki yazılı dillerde ikincisi |
| Resmî dil | `src/layers.py` (`OFFICIAL`, `DE_FACTO`) | 234/234 | Devletin hukuken resmî dilleri; ilan edilmemişse fiilî olan |

## Kaynaklar

**Sınırlar** — [Natural Earth](https://www.naturalearthdata.com/): ülkeler için
1:50m, alt bölgeler için 1:10m. Kamu malı. Sınırlar hiçbir egemenlik iddiasını
yansıtmaz; Kosova, Kuzey Kıbrıs ve Somaliland ayrı gösterilir çünkü dil
dağılımları çevrelerinden farklıdır.

**Nüfus** — BM Nüfus Bölümü, *World Population Prospects 2024*. Bağımlı bölgeler
için ulusal istatistik kurumları.

**Dil payları** — ulusal nüfus sayımlarının dil soruları (Kanada, ABD ACS,
İsviçre yapısal anketi, Hindistan 2011, Avustralya, Yeni Zelanda, Ukrayna 2001,
Bolivya 2012 ve diğerleri), Ethnologue ve resmî dil politikaları derlenerek
yuvarlandı.

**İkinci dil** — Avrupa'da Eurobarometre 386 (2012), "bir sohbeti sürdürecek
düzeyde" ölçütü. Diğer bölgelerde ulusal sayım ve tahminler.

**Eşleşmeyen dil adları.** Dağılım tabloları (`src/lang_mix.py`, `src/subdiv.py`,
`src/diaspora.py`) dil adlarını metin olarak taşıyor; bir ad `src/build_data.py`
içindeki dil tablosunda karşılık bulamazsa o satır düşer. 0.8.0'a kadar
düşen satırların toplamı 0,94 milyar kişiydi. İki milyondan çok konuşanı
olan 63 dilin hepsi eklendi ve aynı dilin farklı yazımları için bir takma
ad tablosu (`ALIAS`) kuruldu. Geriye 89 küçük dil kaldı (toplam ~57
milyon); bunlar ülke kartındaki dağılım çubuklarında görünüyor ama dil
dizininde ve haritada yer almıyor.

**Bölge dil verisi** ülkeye göre değişen kaynaklardan derlendi: Rusya 2021
sayımı, Çin dil atlası (中国语言地图集) ve 2020 sayımının etnik dağılımı, Güney
Afrika Census 2022, Almanya Mikrozensus 2023 (eyalet başına evde ağırlıklı
konuşulan dil, Integrationsmonitoring der Länder J2 ve A1a; önceki not dil
sorusunu yanlışlıkla Zensus 2022'ye bağlıyordu), Nijerya için Ethnologue ve etnik dağılım
tahminleri (dil sorusu soran sayım yok), Fransa için INED/INSEE anketleri
(sayım dil sormaz). Nijerya ve Fransa rakamları bu yüzden tahmindir.

**Bölge verisi ülke listesini tamamlıyor.** Bölgelere ayrılmış ülkelerde il ve
eyalet tabloları ülke listesinden zengindi: Nijerya'nın eyaletlerinde Fulaca,
Kanuri ve Tiv vardı, ülke listesinde yalnız dört dil. Derleme artık ülke
listesinde olmayan her dili bölgelerin nüfusuyla ağırlıklandırılmış payıyla
ekliyor (%0,1 ve üzeri; 12 ülkede 54 satır). Ülke listesinde zaten olan bir
dilin payına dokunulmuyor, o rakam kendi kaynağından geliyor. İtalya ve
Fransa'nın bölgesel dilleri (Napolice, Sicilyaca, Oksitanca, Bretonca…) de
dâhil: bölge katmanı onları zaten ev dili sayıyor.

**Uganda** için dil sorusu soran sayım yok. Ülke listesindeki altı dil (Soga,
Kiga, Masaba, Açoli, Lugbara, Nyoro) UBOS 2014 Ulusal Nüfus ve Konut Sayımı Ana
Raporu'nun etnik dağılım tablosundan (Tablo 4.3 ve Ek Tablo A8) vekil olarak
alındı, Nijerya'daki gibi; rakamlar alt uçtan yuvarlandı.

**Pakistan, Nepal ve Kenya** yeni sayımlarla güncellendi. Pakistan 2023 sayımının
ana dil tablosu (PBS, Gilgit-Baltistan ve Azad Keşmir hariç) Beluçça, Hintko ve
Brohice'yi getirdi; Nepal 2021 sayımının ana dil tablosundan %0,5 ve üzerindeki
16 dil alındı. Kenya sayımı dil sormuyor: 2019 sayımının etnik grup tablosu
(KNBS Cilt IV) vekil olarak kullanıldı. Svahili Kenya'da ortak dil olarak
sayılıyor: ev dili listesinde değil, ikinci dil listesinde (%75). Bu yüzden
Kenya'nın çoğunluk dili yok; haritada en büyük ev dili Kikuyu (%17) görünüyor.
Önceki %90'lık Svahili ev dili payı hiçbir sayımdan gelmiyordu. Aynı tablodan
%0,1 üstündeki küçük gruplar da eklendi (Teso, Embu, Taita, Samburu, Kuria,
Tharaka, Mbeere, Suba, Pokomo, Rendille); Borana, Orma, Gabra ve Sakuye
Oromoca konuştuğu için Oromoca'ya (%1,27), Swahili ve Bajuni toplulukları
Svahili'ye ana dil olarak (%0,31) yazıldı. Tanzanya'da da
aynı kural uygulandı (önce %95); orada sayım ne dil ne etnik köken sorduğu için
ev dillerinin yalnız Sukuma ve Chagga payı biliniyor, nüfusun büyük kısmı
bilinçli olarak hiçbir dile atanmamış kalıyor.

**Göç alan dört ülke** resmî tablolarla yeniden yazıldı. Kanada 2021 sayımı
(evde en sık konuşulan dil, StatCan 98-10-0200), Avustralya 2021 sayımı (evde
kullanılan dil, ABS G13), İngiltere ve Galler 2021 sayımı (ana dil, ONS TS024;
Birleşik Krallık nüfusunun %89'u) ve Almanya Mikrozensus 2024 (evde ağırlıklı
konuşulan dil, Destatis 12211-40). Her ülkede %0,05 ve üzerindeki diller alındı;
önceki göçmen satırları yuvarlak tahminlerdi. İki ana dil payı ölçü değiştirdi:
Almanya'da Almanca %95'ten %81'e, Birleşik Krallık'ta İngilizce %98'den %91'e
indi. Eski rakamlar dili konuşanların payıydı ve ülke satırında öyle kalıyor;
ev dili listesi artık evde ağırlıklı konuşulan dili veriyor. Kanada'da eski
satır ana dil (mother tongue) ölçüsündeydi, evde en sık konuşulan dile geçildi.
Sayımın dile bölmediği gruplar (Avustralya yerli dilleri, İngiltere'de "diğer
Çince") eklenmedi. Almanya'nın 16 eyaleti de Mikrozensus 2023'ün eyalet
tablosuyla güncellendi (Almanca %72 Bremen ile %93 Mecklenburg-Ön Pomeranya
arası); tablo yalnız göç geçmişi olanları dile böldüğü için geri kalanlar
Almanca sayıldı.

**Mozambik** 2017 sayımından (INE, IV. RGPH) yeniden yazıldı. INE'nin sitesi
erişilemediği için tablolar İnternet Arşivi'ndeki 2019–2020 kopyalarından
alındı. Ülke tablosu (Quadro 23, evde en sık konuşulan dil) dokuz dil veriyor;
"diğer Mozambik dilleri" (%11,9) 11 eyaletin tablolarından Yao, Chopi, Bitonga,
Ronga, Mwani, Makonde, Koti ve Manica'nın Şona varyantlarına ayrıldı. Evde en
sık konuşulan dil Makhuwa (%26,3); Portekizce %16,8 ile ikinci, ama nüfusun
%47,4'ü konuşuyor (Quadro 24). Kenya'daki kural uygulandı: Portekizce ortak
dil olarak ikinci dil listesinde (%30,6), haritada en büyük ev dili Makhuwa
görünüyor. Önceki %50'lik Portekizce ev dili payı hiçbir sayımdan gelmiyordu.
Cabo Delgado'da yanıtların %16'sı "bilinmiyor"; Makonde'nin düşük çıkması
(%0,28) büyük olasılıkla bundan.

**Endonezya** 2010 sayımının tam dil tablosuyla güncellendi (BPS, *Kewarganegaraan,
Suku Bangsa, Agama, dan Bahasa Sehari-hari Penduduk Indonesia*, 2011, Tablo L4.1:
evde günlük kullanılan dil). BPS'nin sitesi otomatik erişimi bir doğrulama
ekranıyla engellediği için yayının İnternet Arşivi'ndeki 2015 kopyası
kullanıldı. Önceki 14 satır 35 gruba çıktı; BPS'nin kendi toplu grupları
("Maluku dilleri", "Dayak dilleri" gibi) bölünmeden alındı. Ülkenin atanmamış
payı 34,6 milyondan 1,7 milyona indi.

**Kenya kuralı Endonezya ve Pakistan'a da uygulandı.** İki ülkede de ulusal dil
nüfusun çoğunluğunca konuşuluyor ama ev dili olarak küçük: Endonezce %94'e karşı
evde %20, Urduca %77'ye karşı ana dil olarak %9,2. Kenya, Tanzanya ve Mozambik'teki
gibi ulusal dil ortak dil olarak ikinci dil listesinde duruyor; haritada en büyük
ev dili görünüyor: Endonezya'da Cava dili (%31,8), Pakistan'da Pencapça (%37).

**Etiyopya** 2007 sayımının ulusal raporundaki ana dil tablosuyla (CSA, Tablo 3.2)
güncellendi; CSA'nın sitesi yanıt vermediği için raporun İnternet Arşivi
kopyası kullanıldı. Tablonun 92 dilinden %0,1 ve üzerindeki 34'ü alındı (önce
10 dil vardı; Sidamo %4,8 değil %4,0). Etiyopya o tarihten beri sayım yapmadı,
paylar 2007'nin. Kenya kuralı burada da uygulandı: haritada en büyük ana dil
Oromoca (%33,8); Amharca federal çalışma dili ve ortak dil olarak ikinci dil
listesinde (%33).

**Benin** 2002 sayımının (RGPH3) dil adıyla kodlanmış etnik alt gruplarıyla
güncellendi: Benin sayımı dil sormuyor, Kenya'daki gibi etnik grup vekil.
Kaynak, sayımı işleyen Assani'nin ODSEF raporu (2009, ek tablolar A2–A9);
2013 sayımı yalnız dokuz ana grubu yayımladı. %0,1 ve üzerindeki 38 dil alındı
(önce 4 satır vardı). Fransızca ev dili listesinde %35 ile duruyordu; oysa
ortak dil, ikinci dil listesinde zaten %35'ti. Kenya kuralına uygun olarak ev
dili listesinden çıktı. Haritada yine Fon görünüyor, ama payı %25 değil %17,6:
Gun, Ayizo, Mahi gibi yakın Gbe dilleri sayımda ayrı sayılıyor.

**Beş ülke daha sayım tablolarıyla güncellendi**; her birinde listede yalnız
dört dil vardı:
- **Gana:** 2021 sayımının dokuz ana etnik grubu (GSS, Cilt 3C, Tablo 5.5).
  Sayım dil sormuyor ve alt grupları yayımlamadı; satırlar bu yüzden dil
  grupları (Mole-Dagbani dilleri %18,5, Gurma, Guan, Gurunsi ve Mande dilleri).
  Ga ile Dangme tek grupta sayıldığı için dil dizinindeki Ga girişi Ga-Dangme
  oldu.
- **Vietnam:** 2019 sayımının etnik grup tablosu (GSO, Tablo 2); %0,1 üstü 21
  grup, Kinh (Vietnamca) %85,32. Tày dili bir eşleme hatası yüzünden Tayca'ya
  (Tayland dili) bağlanıyordu; artık kendi adıyla duruyor.
- **Zambiya:** 2022 sayımında evde en çok konuşulan dil (ZamStats, Ulusal
  Analitik Rapor, Şekil 10.1). Sayım Nyanja ile Chewa'yı ayrı sayıyor; ikisi
  aynı dil olduğu için Çeva altında toplandı (%18,1). %1 altındaki diller
  (%10,2) ayrılmamış.
- **Mali:** 2022 sayımının ana dil tablosu (RGPH5, INSTAT, Tablo 3.01);
  Bambara %49,9. Hassaniya Moritanya'daki gibi Arapça altında.
- **Burkina Faso:** 2019 sayımında başlıca konuşulan dil (INSD, Tablo 11);
  Moore %52,9, Fransızca evde %2,2.

**Dışarıdan karşılaştırma.** `tools/check-cldr.py` atlası Unicode CLDR'ın
ülke-dil tablosuyla karşılaştırıp bir iş listesi çıkarıyor: hiçbir ülkeye
bağlanmamış diller, dil tablosuyla eşleşmeyen adlar, CLDR'ın sayıp atlasın hiç
saymadığı diller. CLDR'ın yüzdesi ikinci dili de katabildiği için çıktı bir
düzeltme değil; her satır bir sayımla doğrulanmadan veriye girmiyor.

**Kapsam dışında bırakılanlar.** Brezilya'nın 27 eyaleti alınmadı: hepsinde
Portekizce ~%98, yani 2389 noktalık geometrinin karşılığı tek renkli bir yüzey
olurdu. Kırım, Sivastopol ve Paracel Adaları da alınmadı — Natural Earth
admin-1 bunları Rusya'ya ve Çin'e bağlıyor, bu depo ise sınırlarda taraf
tutmuyor. Böylece bölge kipine geçmek hiçbir yerin hangi ülkeye sayıldığını
değiştirmiyor.

**Yazı sistemi** elle yazılmadı: dilin kendi dilindeki adının (endonim) harfleri
Unicode bloklarına göre sayılıyor, en çok geçen blok yazı sistemi kabul ediliyor.
Böylece 155 dilin hepsi kendiliğinden kapsanıyor ve elde bakım gerektiren bir
tablo kalmıyor. Yalnız altı istisna elle yazıldı (`SCRIPT_FIX`): Japoncanın
endonimi salt kanji görünür ama yazı kanji + hiragana + katakana'dır; Konkani'nin
resmî yazısı Goa'da Devanagari'dir; Çince ve Kantonca "CJK" bloğundan gelir;
Meitei ve İnuktitut'un Unicode blok adları yazı adına birebir çevrilmez.

**İki yazılı diller** (`SCRIPT2`) ayrı bir tablodur — 13 dil. Sırpçanın resmî
yazısı Kiril'dir ama Latin de her yerde kullanılır; Pencapça Hindistan'da
Gurmukhi, Pakistan'da Şahmukhi ile yazılır; Kazakça 2023–2031 arasında Latin'e
geçmektedir. Harita ana yazıyı boyar, ikincisi ülke kartında yazar.

**Resmî diller** ülkelerin anayasa ve dil yasalarından derlendi; sıralama
**yasal önceliğe** göredir, günlük kullanıma göre değil. İrlanda'da Anayasa
İrlandacayı "birinci resmî dil" sayar, günlük hayatın dili İngilizcedir — ikisi
de listede, sıralama anayasanınki. Hukuken resmî dil ilan etmemiş 16 ülke
(ABD hariç: 2025 kararnamesi) `DE_FACTO` tablosunda fiilî devlet diliyle durur
ve kartta "hukuken resmî dil yok" diye işaretlenir.

## Hesaplamalar

**Konuşan sayısı** = ülke (veya bölge) nüfusu × o dilin payı, tüm ülkeler
toplanarak. Yani "İspanyolca 503 milyon" demek, İspanyolca'nın ana dil payıyla
her ülkenin nüfusunun çarpımının toplamı demektir.

**Bir dilin toplamı** ana dil ve ikinci dil olarak ayrı tutulur. İngilizce'de
ana dil ≈ 418 milyon, ikinci dil ≈ 1,36 milyar; "Toplam" sıralaması ikisini
toplar (≈ 1,8 milyar).

**Yüzdeler %100'ü aşabilir.** Çok dilli ülkelerde pek çok kişi evde birden fazla
dil konuşur; İsviçre'nin yapısal anketi gibi kaynaklar çoklu yanıta izin verir.

## Bilinen sınırlar

**Ölçütler ülkeden ülkeye değişir.** Bir sayım "ana diliniz nedir" diye sorar,
diğeri "evde hangi dili konuşuyorsunuz". İkisi aynı şey değildir ve rakamlar
buna göre kayar. Ülkeler arası karşılaştırmalarda bunu hesaba katın.

**Köken ≠ dil.** Diaspora rakamları dili *evde konuşanları* sayar, o kökenden
gelen herkesi değil. Belçika'da Türk kökenli nüfus ~220 bin ama Türkçe'yi evde
konuşan ~150 bin; fark ikinci ve üçüncü kuşaktaki dil kaybından.

**Türkiye il rakamları tahmindir.** Türkiye'de resmî dil sayımı yapılmıyor; il
düzeyindeki Kürtçe, Zazaca ve Arapça payları anket temelli (KONDA benzeri)
çalışmalardan türetilmiş yaklaşık değerlerdir.

**Diaspora kapsamı eşitsiz.** Göçmen topluluk kuyruğu başlıca göç alan 56 ülke
için doldurulmuştur; her ülkedeki her küçük topluluk listelenmiş değildir.
Eksik gördüğünüz bir topluluk varsa `src/diaspora.py` içine eklenebilir.

**Şehir düzeyi veri yok.** Belediye bazında dil istatistiği çoğu ülkede
yayımlanmaz. İsveç örneğin belediye başına *doğum ülkesi* yayımlar, konuşulan
dili değil — bu farklı bir ölçüdür ve dil verisi gibi sunulması yanıltıcı olur.
Bu yüzden en ince ayrıntı düzeyi il/eyalet/kantonda bırakıldı.

**Savaş ve göç hareketleri hızlı eskir.** 2022 sonrası Ukrayna göçü Polonya,
Çekya, Almanya ve Baltık ülkelerinin rakamlarına yansıtıldı; bu sayılar
diğerlerinden daha oynaktır.

**"Dil" ile "lehçe" arasındaki çizgi tartışmalıdır.** Arapça tek satırda
toplanmıştır, oysa Fas ve Irak konuşmaları karşılıklı anlaşılır değildir. Çince
Mandarin ve Kantonca olarak ayrılmıştır ama Vu ve Min ayrı satırlarda durur.
Sırp-Hırvatça bazı ülkelerde tek, bazılarında ayrı sayılır. Bunlar veri
hatası değil, sınıflandırma tercihidir.

**Dil aileleri renk için gruplanmıştır.** Haritada sekiz aile rengi ve bir
"diğer" var; daha fazlası güvenilir biçimde ayırt edilemiyor (README'deki palet
notuna bakın). "Doğu ve Güney Asya dilleri" bu yüzden *coğrafi* bir gruptur —
Çin-Tibet, Japon, Kore, Dravit, Avustroasyatik ve Tai-Kadai ayrı ailelerdir ve
etiket aksini iddia etmez. Her dilin gerçek ailesi kendi satırında ve ipucunda
yazılıdır.

## Katkı

Bir rakamın yanlış olduğunu düşünüyorsanız, kaynağıyla birlikte bir issue açın.
Veri dosyaları düz Python sözlükleridir, düzenlemesi kolaydır:

- `src/lang_mix.py` — ülke başına ana dil ve ikinci dil dağılımı
- `src/diaspora.py` — küçük topluluklar
- `src/population.py` — nüfuslar
- `src/subdiv.py` — eyalet/il dağılımları
- `src/build_data.py` içindeki `L` ve `C` — dil listesi ve ülke başına çoğunluk dili

Değişiklikten sonra `make` yeterlidir; `src/build_data.py` tanımsız ülke veya dil
bulursa hata verip durur.
