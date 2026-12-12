# Sürüm geçmişi

Numaralandırma [semantik sürümleme](https://semver.org/lang/tr/) mantığını izler,
1.0 öncesi ölçekte:

- **0.0.x** — hata düzeltmesi, veri düzeltmesi. Görünüm ve davranış aynı kalır.
- **0.x.0** — yeni bir yetenek ya da uygulamanın genelini elden geçiren bir
  değişiklik kümesi. Tek tek görünür düzeltmeler değil; "epey şey değişmiş"
  denecek kadarı.
- **1.0.0** — veri katmanı oturduğunda, kaynakların tamamı belgelenip il
  rakamlarının anket temelli olanları ayrıştırıldığında.

## v0.27.0 — 12 Aralık 2026

**Haritanın ölçütü netleşti.** Harita her ülkede en çok kişinin evde konuştuğu
dili gösteriyor. Ortak dil çoğunlukla ikinci dil olarak konuşuluyorsa o dil
artık kartta ikinci diller arasında, haritada ise en büyük ev dili var. Altı
ülkenin rengi bu yüzden değişti: Kenya'da Kikuyu, Tanzanya'da Sukuma,
Endonezya'da Cava dili, Pakistan'da Pencapça, Etiyopya'da Oromoca,
Mozambik'te Makhuwa. Svahili, Endonezce, Urduca, Amharca ve Portekizce bu
ülkelerde ikinci dil listesinde.

**Veri sayımlardan.** 16 ülkenin dil listesi ulusal sayım tablolarıyla yeniden
yazıldı; kaynaklar DATA.md'de:
- Pakistan 2023, Nepal 2021, Kenya 2019 (etnik grup tablosu, küçük gruplar
  dahil).
- Göç alan dört ülke: Kanada, Avustralya, Birleşik Krallık ve Almanya (16
  eyaletiyle birlikte, Mikrozensus 2023).
- Mozambik 2017, Endonezya 2010 (35 dil grubu), Etiyopya 2007 (34 dil),
  Benin 2002 (38 dil).
- Gana 2021, Vietnam 2019, Zambiya 2022, Mali 2022, Burkina Faso 2019.

Tanzanya dışında hiçbir dile atanmamış nüfus 176 milyondan 90 milyona indi.
Tanzanya sayımı dil ve etnik köken sormuyor; ev dillerinin çoğunun payı
bilinmiyor.

**Düzeltmeler.** Vietnam'daki Tày dili bir eşleme hatası yüzünden Tayland'ın
diline (Tayca) bağlanıyordu; artık kendi adıyla duruyor. Benin'de Fransızca
ev dili listesinde %35 görünüyordu; ortak dil olarak ikinci dil listesine
geçti.

## v0.26.0 — 12 Aralık 2026

**Sayfa sadeleşti.** "Yapay zekâyla yapılmış site" izi taşıyan kalıplar
temizlendi: manşetteki italik kelimeler düz yazıldı, aralıklı büyük harf
etiketler cümle düzenine döndü, düğmelerdeki 17 kalıcı ok kalktı (kart
bağlantılarında ok yalnız üstüne gelince ya da klavyeyle odaklanınca açılıyor),
veri ayırmayan "·" işaretleri masaüstünde 63'ten 11'e, telefonda 29'dan 4'e
indi. Telefon kartındaki üç gri kutu ince çizgili bir diziye döndü. Kimlik aynı:
Newsreader, IBM Plex ve dil ailesi renkleri.

**Geçişler.** Kart rakamları değer değişince sırayla netleşerek beliriyor; soru
ya da katman değişince manşet yumuşakça değişiyor; menüler kendi düğmesinden
büyüyerek açılıyor; sonuçsuz aramada kutu bir kez sallanıyor; bağlantı
kopyalama ve PNG/SVG indirme kısa bir bildirim ve onay işaretiyle
doğrulanıyor. Hareket azaltma tercihi açıkken hepsi kapalı.

**Veri daha eksiksiz.** Yeni `tools/check-cldr.py` atlası Unicode CLDR'ın
ülke-dil tablosuyla karşılaştırıp bir iş listesi çıkarıyor; ilk turda bulunan
boşluklar kapatıldı:
- Bölgelere ayrılmış ülkelerde bölge verisinde olup ülke listesinde olmayan 54
  dil, bölge nüfusuyla ağırlıklandırılmış payıyla ülke kartına girdi (Nijerya 4
  dilden 14'e, Rusya 16'dan 31'e). Napolice ve Sicilyaca dil dizinine eklendi.
- Çin'deki Yi (8,5 milyon kişi) adı eşleşmediği için haritada yoktu; artık var.
- Uganda'nın dil tablosunda olup hiçbir ülkeye bağlanmamış altı dili, UBOS 2014
  sayımıyla ülkeye bağlandı; atanmamış nüfus %36'dan %6,5'e indi.
- ABD'de ACS 2019–2023'e göre listede olmayan sekiz azınlık dili eklendi: Haiti
  Kreolcesi, Telugu, Gucaratça, Tamilce, Sırp-Hırvatça, Hmong, İbranice, Khmerce.

Hiçbir dile atanmamış nüfus 194 milyondan 177 milyona indi.

**Türkçe ekler doğru.** "İspanya'yi bölgelere ayır" artık "İspanya'yı",
"halkın %34'i" artık "%34'ü"; ekler ada ve sayıya göre kuruluyor. Görünüm
menüsünün başlıkları da tasarlandığı boyutta.

## v0.25.0 — 12 Aralık 2026

**Bölgelere tıklayınca artık en büyük şehirleri de görünüyor.** Bölge kipinde
ipucu bölgenin en kalabalık üç şehrini yazıyor (Bavyera: Münih, Nürnberg,
Augsburg), sağdaki kart ve telefondaki kart altısını nüfuslarıyla birlikte
listeliyor. Kaynak Natural Earth'ün 7342 yerleşim yeri. Şehirler bölgeye adla
değil haritadaki konumuyla bağlanıyor: Natural Earth Fransa'da hâlâ 2016 öncesi
bölge adlarını taşıyor (Rhône-Alpes, Midi-Pyrénées), harita ise yenilerini
gösteriyor; adla eşleştirme orada sessizce boş kalırdı. 2902 şehir bir bölgeye
düştü, 507 bölgenin 492'sinde liste var. Kırım'daki şehirler bilerek dışarıda:
yarımada bölge katmanında yok.

**On dilin İngilizce adı Türkçe kalmıştı.** İngilizce arayüzde "Bali dili",
"Açece", "Afarca" yazıyordu; artık Balinese, Acehnese, Afar. Omotik dillerin
aile adı da çevrildi.

**Temiz bir kopyada derleme çöküyordu.** `build_subs.py` Natural Earth dosyasını
indirmeye kalktığında bir yol nesnesine metin eklemeye çalışıp düşüyordu. Bu
yüzden CI 29 Ağustos'tan beri kırmızıydı; şimdi yeşil.

**Android paketi yeni bir anahtarla imzalandı.** Önceki imza anahtarı
kayboldu. Eski APK'yı kurmuş olanlar yeni sürümü güncelleme olarak kuramaz:
uygulamayı bir kez silip yeniden kurmak gerekiyor.

## v0.24.2 — 21 Ağustos 2026

**Geniş ekranda sayfanın kenarları boş duruyordu.** Genişlik sınırı 1560
pikselde sabitti: 2560'lık bir ekranda içerik 1492 piksel kalıyor, iki yanda
534'er piksel — ekranın %42'si — kullanılmıyordu. Sınır artık ekranla birlikte
açılıyor (en çok 2140). Yan sütunlar sabit genişlikte olduğu için büyüyen tek
yer harita: 2560'ta 1170'ten 1750 piksele çıktı, kenar boşluğu 534'ten 244'e
indi. 1560'ın altında kural hiç bağlamıyor, yani dar ekranlarda hiçbir şey
değişmiyor.

## v0.24.1 — 21 Ağustos 2026

**Aynı kutuda hem "%69'u ile konuşabilirsin" hem "hiçbir diliniz burada
geçmiyor" yazıyordu.** Karşılıklı anlaşılırlık modelini yazarken haritanın
üstündeki ipucunu besleyen `knowLine()` atlanmış, o hâlâ dilin adını birebir
arıyordu. Yeni bir kullanıcı için bu, bozuk bir program görüntüsü. Düzeldi ve
bir adım öteye gitti: sebebi de orada yazıyor — "Türkçe bilen biri
Azerbaycanca konuşulanın yaklaşık %75'ini anlar". Açıklamanın sol sütunda uzun
bir paragraf olarak durması işe yaramıyordu; kimse okumuyor.

**Haritada artık ülke adları var.** Harita bugüne kadar adsızdı: neye baktığını
anlamak için imleci üstüne götürmek gerekiyordu. Ad, ülke ekranda yeterince
büyüdüğünde çıkıyor — dünya görünümünde 11 tane (Rusya, Kanada, ABD, Çin,
Brezilya, Avustralya gibi), yakınlaştıkça 131, sonra 177. Punto ekran
pikselinde sabit; metnin kendi ince konturu var, çünkü ülke renkleri hem çok
açık hem çok koyu olabiliyor.

## v0.24.0 — 21 Ağustos 2026

**"Kimlerle anlaşabilirsin" sorusunun modeli yanlıştı.** Harita bu soruyu dilin
adı birebir eşleşiyor mu diye cevaplıyordu; Türkçe seçen biri Azerbaycan'da %0
görüyordu. Azerbaycan'ın verisi eksik değildi — nüfusun %92'si Azerbaycanca
konuşuyor ve kayıtlı — model iki dili birbirine tamamen yabancı sayıyordu. Aynı
hata bir düzine başka çiftte de vardı. Artık karşılıklı anlaşılırlık ağı var:
42 dil, 90 yönlü bağ. Türkçe bilen biri için Azerbaycan %69, Türkmenistan %44,6,
Kırgızistan %23, Kazakistan %19,9, Özbekistan %21,2 oldu. Hintçe → Pakistan %62,
Çekçe → Slovakya %100, Danca → Norveç %81 / İsveç %51.

Katsayı yönlü, çünkü anlaşılırlık simetrik değil: Portekizce bilen İspanyolcayı
(%60), İspanyolca bilenin Portekizceyi (%45) anladığından daha iyi anlar.
Kartta çipin üstünde "≈%75" yazıyor ve üzerine gelince sebebi çıkıyor, yoksa
%69'un nereden geldiği anlaşılmıyor.

**Veri denetimi artık kalıcı bir araç:** `tools/audit-data.py`. Tek tek örnek
kovalamak yerine dokuz sınıfta bütün veriyi tarıyor. İlk koşusunda çıkanlar:
377 milyon insan hiçbir dile atanmamıştı, 20 milyondan büyük 45 ülkede beş ya da
daha az dil kayıtlıydı, Mısır'da bir tek dil vardı.

**33 dil kaydedildi ve dört ülkenin listesi kaynağından yeniden yazıldı.**
Endonezya BPS 2010 sayımının "evde günlük konuşulan dil" tablosundan (Cava,
Endonezce, Sunda'nın yanına Malayca, Madura, Minangkabau, Banjar, Bali, Bugis,
Betawi, Açece, Sasak, Batak, Makassar): %70 → %87,7. Filipinler PSA 2020
sayımından (Bikol, Waray, Kapampangan, Pangasinan, Maguindanao, Maranao,
Tausug): %64 → %90,6 — sayımın ayrı saydığı Bisaya/Binisaya ile Cebuano aynı
öbek olduğu için birleştirildi. Etiyopya 2007 sayımından (Sidamo, Wolaytta,
Gurage, Afarca, Hadiyya, Gamo): %75 → %89,2. İran'a Gilekçe, Mazenderanca,
Beluçça, Kaşkayca ve Arapça girdi. Çin'in lehçe grupları ayrıştırıldı (Jin,
Xiang, Gan, Hakka) ve başlıca azınlık dilleri eklendi (Zhuangca, Uygurca,
Miao, Yi, Tibetçe, Moğolca, Korece).

Atanmamış nüfus **377 milyondan 194 milyona** indi.

**Almanya'da Türkçe %2 değil %2,5.** Mikrozensus 2023, nüfusun %2,5'inin evde
ağırlıklı olarak Türkçe konuştuğunu veriyor. Bu arada sık karışan bir ayrım:
Almanya'da Türkiye kökenli nüfus 2,9 milyon, ama harita kökeni değil evde
konuşulan dili sayıyor — üçüncü kuşağın büyük bölümü evde Almanca konuşuyor.
Denetime bu sınıf için ayrı bir başlık eklendi.

## v0.23.1 — 20 Ağustos 2026

**0.23.0'daki folyo çalışıyordu ama görünmüyordu.** Efekt mekanik olarak
yerindeydi — imleç değişkenleri yazılıyor, katmanlar kayıyordu — yalnız görünür
olma eşiğinin altındaydı: iki imleç konumu arasındaki değişim ortalama 9,3
parlaklık birimiydi. 309×81 piksellik balonda bu fark edilmiyor. Sayıları
336 piksellik demo kartlarında ve kontakt sayfasında iki kat büyük bakarak
seçmiştim; gerçek boyutta karşılığı olmadı. Prizma hover'da %16,5'ten %42'ye
çıktı ve çizgilerin kendi karşıtlığı artırıldı — aynı ölçüm şimdi ortalama 14,7,
en büyük 83,6 birim veriyor; desenin tepe-çukur farkı 100 birimin üstünde.

**Dururken balon artık gerçekten tek renk.** Prizma dokusunu dururken de
bırakmıştım; ölçünce üstünde 13,1 birimlik, kımıldamayan bir dalgalanma olduğu
çıktı — sebebi anlaşılmayan bir kirlilik gibi duruyordu. Şimdi bütün katmanlar
imleç payıyla çarpılıyor, yani boşta tepe-çukur farkı 0,0.

Şiddet artınca yazının karşıtlığı 3,1'e düştü. İki şey yapıldı: prizma
çizgilerinin çukurları saydama çevrildi (genlik aynı kalıyor, ortalama yarıya
iniyor — koyu-açık ara renklerde genlik için ödenen bedel ortalamanın da
yükselmesiydi), ve yazının arkasına soldan sağa sönen bir plaka kondu. Folyo
sağ yanda serbestçe parlıyor, yazı kendi zemininde duruyor. Karşıtlık koyu
temada 8,2, açık temada 9,7.

Hız değişmedi: hover'da 0/219 uzun kare, orta kare süresi 16,7 ms.

## v0.23.0 — 20 Ağustos 2026

**Balonun folyosu baştan yazıldı: gümüş prizma, gerçek paralaks, 60 fps.**
Önceki sürümdeki ışık bandı hem fazla gösterişliydi hem de takılıyordu. Yerine
dururken de var olan sönük bir gümüş prizma dokusu geldi; parlama ise yalnız
imleç balonun üstüne gelince beliriyor, çok sönük, ve katmanlar imleçle birlikte
ayrı hızlarda kayıyor.

Takılmanın sebebi efektin ağırlığı değil, yanlış özelliğin canlandırılmasıydı —
üst üste iki tane:

- Balonun "dururken de yaşasın" diye eklenmiş salınımı, kayıtlı özel
  değişkenleri canlandırıyordu; o değişkenler beş katmanın
  `background-position`, `mask-position`, `box-shadow` ve `filter`'ının içinde
  `calc()` ile geçtiği için fare hiç kımıldamasa bile her karede hepsi yeniden
  boyanıyordu. Orta kare süresi 50 ms, yani 20 fps.
- Paralaksı `transform`'a çevirmek tek başına yetmedi, hatta kötüleştirdi.
  Ölçüldü: `mix-blend-mode` kompozisyonla hareketi baltalıyor — karışan bir
  katman altındaki zemini okumak zorunda olduğu için bağımsız katman olarak
  taşınamıyor, her `transform` değişiminde bütün grup yeniden rasterleniyor.
  Katmanları kart boyuna küçültmek hiç fark etmedi (50,0'a karşı 50,0), yani
  mesele raster alanı değil karışımın kendisi. Karışımın verdiği ışık ekleme
  etkisi, zeminin koyu olduğu bilindiği için doğrudan renklerin içine pişirildi.

Bir de paralaks diye gösterilen şey aslında paralaks değildi: maske hareket eden
katmanın üstündeydi, yani desen ile onu gösteren pencere birlikte kayıyordu ve
aralarında bağıl hareket kalmıyordu — ortaya düz bir resmin sağa sola kayması
çıkıyor. Artık pencere sabit, desen onun arkasında kayıyor. Ölçülen bağıl kayma:
zemin −37, prizma −137, parlama +241 piksel; katmanlar arası fark 378 piksel.

Hover'daki kademelilik ayrı bir şeydi: `transform` üzerindeki 0,22 sn'lik geçiş
her `pointermove`'da baştan başlıyordu. Geçiş kalktı, yumuşatma
`requestAnimationFrame` döngüsüne taşındı — her karede hedefe sabit oranda
yaklaşıyor, böylece ne geçiş yeniden başlıyor ne de seyrek imleç örnekleri
arasında boşluk kalıyor.

**Dururken hiçbir şey kımıldamıyor.** Okunacak bir yazının arkasında sürekli
gezinen ışık dikkat dağıtıyor ve okumayı zorlaştırıyordu; efektin tamamı artık
imlece bağlı ve boşta sayfa tek kare bile harcamıyor. Yamulma da bir tık kısıldı:
44°/30° iken 26°/17° oldu.

Ölçülen sonuç: imleç balonun üstünde gezerken **0/220 uzun kare**, boşta
**0/238**, ikisinde de orta kare süresi 16,7 ms.

## v0.22.0 — 20 Ağustos 2026

**Bir dile tıklayınca sağda o dilin kartı açılıyor.** Orada eskiden yalnız
"azınlık olarak konuşulduğu ülkeler" listesi vardı; liste boşsa kutu hiç
açılmıyordu. Resmî dil katmanında bu liste kasten boş üretildiği için orada
hiçbir dil için hiçbir şey görünmüyordu — Hintçe'ye tıklayıp sağda boşluk
görmenin sebebi buydu. Kart artık dilin kendisini anlatıyor: adı ve öz adı,
ailesi ve yazısı, üç rakam (ana dili, ikinci dil, kaç ülkede çoğunluk),
ardından çoğunluğun dili olduğu yerler ve azınlık listesi. Azınlık bölümü
boşsa yalnız o bölüm düşüyor. Üçüncü rakam katmanı izliyor: resmî dil
katmanında "kaç ülkede resmî" oluyor ve üstteki bölüm de resmî olduğu ülkeleri
listeliyor.

**"Sen kimlerle konuşabilirsin" sorusunda üstteki arama kutusu kalktı.** O
kutu dil dizinini süzüyor, dizin de o soruda gizli; yazdığın hiçbir şey bir
sonuç vermiyordu. Seçicinin kendi araması zaten var.

**Balonun üstündeki ışık gerçek bir parlamaya benzedi.** Eğim iki katına
çıktı ve perspektif kısaldı — imleç köşeye gidince kart parmakla oraya
bastırılıyormuş gibi yatıyor, üstüne bir tık büyüyor. Yıldız tozu söndü.
Yerine Steam'in folyo kartlarındaki gibi bir ışık bandı geldi ve bu bandın
davranışı bilerek fiziksel: ışığın yönü sabit, kayan şey kartın kendisi, yani
bant imleçle birlikte tek bir eksende süzülüyor, dönmüyor. Ortasında dar ve
sıcak bir çekirdek, iki yanında geniş ve yumuşak bir etek var; giren kenarı
sarıya, çıkan kenarı maviye kaçıyor — cam bir kaplamanın kırılması böyle
görünüyor. Arkasında bir de sönük ikincil yansıma duruyor.

İlk denemede bant kartın tamamını yalayınca yazı okunmaz oluyordu: folyo
maskesi imlecin çevresindeki dar bir yamadan bütün karta genişletildi, folyo
bantları ile imleç hâlesi ise kısıldı. Ölçüldü — bandın tepesi imleci birebir
izliyor (imleç %12'de tepe %17'de, %88'de %83'te), tepe parlaklığı 139–156,
kartın geri kalanı 30–47.

**Veri: üç ülke göçmen tablosuna, üç ülke ikinci dil tablosuna girdi.** Tayland
tabloda hiç yoktu, oysa Burmalı göçmen işçiler ülkedeki en büyük yabancı
topluluk — belgeli 2,3 milyon, 71,7 milyonluk nüfusta alt uçtan %3,2; yanına
Khmerce ve Laoca eklendi. Malezya da yoktu: Endonezyalılar %4,5, Nepalliler
%1,4, Bangladeşliler %1,2. Şili'ye 2017 sonrası Haiti göçü (~180 bin, %0,9)
girdi; Venezuelalılar daha kalabalık ama onlar da İspanyolca konuştuğu için
haritada bir fark yaratmıyor.

İkinci dil tarafında Afganistan'ın listesi bomboştu, oysa Darice ülkenin ortak
dili: Peştuca, Özbekçe ve Türkmence konuşanların büyük bölümü onu da biliyor
(alt uçtan %25). Somaliland ve Ekvator Ginesi de boştu; ilki Somali'ninkiyle
aynı düzeni izliyor, ikincisinde Fransızca ve Portekizce de resmî dil.

Tarama bunlardan ibaret değildi: 56 varış ülkesi × 91 dilden oluşan tablo ile
234 ülkenin evde konuşulan dil ve ikinci dil listeleri baştan sona gözden
geçirildi. Büyük ülkelerin listeleri beklenenden derin çıktı (Hindistan 22
satır, Nijerya'nın ikinci dilleri, Filipinler'in İngilizcesi hep yerinde);
boşluklar uzun kuyrukta. Kalan adaylar — Arjantin'deki Bolivyalı topluluk,
Lübnan'daki Ermenice, Mısır'daki Nubyanca ve Beja — bu turda eklenmedi, çünkü
her biri ya kaynak ya da yeni bir dil kaydı istiyor. Uydurma sayı yerine boşluk
bırakmak yeğlendi.

## v0.21.0 — 20 Ağustos 2026

**Sıfır artık kendi rengine sahip.** Kürtçeyi seçtiğinizde İsveç'te nüfusun
%0,9'uyla anlaşabiliyorsunuz, Norveç'te hiç kimseyle — ama ikisi de şeridin ilk
kutusuna düşüyor ve harita "ikisinde de yok" diyordu. Gerçek sıfır bordoya
ayrıldı; eşik 0,05 çünkü altındaki her şey zaten "%0,0" olarak yazılıyor.
Şeridin başına da bir sıfır kutusu eklendi, telefonda da aynısı.

**Kürtçe Fransa, Hollanda, Belçika ve Danimarka'da hiç yoktu.** Göçmen
toplulukları tablosu elle derlenmiş ve Kürtçe yalnız Almanya, İsveç, Avusturya
ve İsviçre'ye işlenmiş; oysa Fransa Almanya'dan sonraki en büyük topluluğa ev
sahipliği yapıyor (150–240 bin). Dördü de eklendi. Norveç için güvenilir bir
rakam bulunamadığı için o bilerek boş bırakıldı — uydurmaktansa eksik kalması
daha iyi.

Tablo bir bütün olarak tarandı: 20 varış ülkesi × 24 göçmen dili matrisi
çıkarıldı ve başka boşluklar da görüldü (Fransa, Belçika ve Hollanda'da
Farsça; İngiltere, İtalya ve İspanya'da Filipince gibi). Onlar bu sürüme
girmedi; her biri kaynak gerektiriyor ve ayrı bir turda ele alınacak.

**Kartın üç rakamı Türkçede üst üste biniyordu.** "anlaşabildiğiniz" tek parça
bir sözcük ve 85 piksellik sütunda 99 piksel yer kaplıyor, yani komşusunun
üstüne taşıyordu. Etiketler kısaldı ("anlaşma payı", "anlaşılan kişi"), sütun
aralığı açıldı ve uzun sözcüklerin kırılmasına izin verildi — başka bir dilde
ya da büyük puntoda kırpmak yerine hecelensin.

**Tanıtımın kapısı Görünüm yaprağından çıkıp soruların yanına geldi:** ikinci
sorunun sağında küçük bir soru işareti. İlk ziyaret balonu da ona bağlandı —
ikinci soruya bağlıyken tam da o düğmenin üstünü örtüyordu, üstelik ikisi aynı
şeyi öneriyor. Tanıtım bittikten sonraki vurgu zinciri üç durağa çıktı: dil
seçici, tam ekran düğmesi, ve tam ekrandan çıkınca "tanıtımı buradan tekrar
açabilirsin". Üçüncüsü bilerek çıkışa bağlı, çünkü işaret ettiği düğme manşette
ve tam ekranda manşet görünmüyor.

**Balon her yeni sürümde bir kez çıkıyor.** "Görüldü" işareti artık sürüm
numarasını saklıyor; dillerini çoktan seçmiş birine "dillerini seç" demek
anlamsız olduğu için ona "Atlas güncellendi" yazıp tanıtımı öneriyor. Sürüm
numarası derleme sırasında sayfaya yerleştiriliyor.

**Katman değişimi de soru değişimi gibi görünüyor.** Ana dil ↔ Yazı ↔ Resmî
dil geçişinde harita yeni renklerine eriyor, altyazı ve sol sütundaki kart
yükselerek tazeleniyor — aynı yarım saniyelik dolgu geçişi.

Dar ekranda balon sayfayı yatay kaydırılır yapıyordu: soldan hizalıyken
360 piksellik ekranda sağ kenarı 587 pikselde kalıyordu. Artık sağa hizalı ve
genişliği görünüm alanına bağlı.

## v0.20.0 — 19 Ağustos 2026

**Tanıtımın kalıcı bir kapısı var artık: Görünüm → Tanıtım.** İlk ziyaret
balonu bir kez çıkıp kayboluyor ve yalnız hiç dil seçilmemişken görünüyor —
yani uygulamayı zaten kullanan biri onu hiç görmüyordu. Masaüstü uygulamasında
bu daha da belirgin: `localStorage` bundle kimliğine bağlı olduğu için .app'i
değiştirmek eski durumu silmiyor, dolayısıyla yeni sürümü kuran eski kullanıcı
balonla hiç karşılaşmıyor. Tanıtım artık her zaman açılabiliyor; tam ekranda
başlatılırsa pencere kipine dönüyor, çünkü anlattığı yerlerin ikisi sol
sütunda.

**Tanıtım bitince yol göstermeye devam ediyor.** "Denemeye başla"dan sonra iki
duraklı yumuşak bir vurgu geliyor: önce dil seçici, ilk dil seçilince de tam
ekran düğmesi. Karartma hafif ve kaplama tıklamaları geçiriyor — vurgulanan
yere gerçekten basılabiliyor. Halka yanıp sönüyor, tek satırlık bir cümle
eşlik ediyor, hedefe basılınca ya da süre dolunca kendiliğinden kalkıyor.

**Balonun ışığı koyu temada hiç görünmüyordu.** Zemini `--ink` idi; koyu temada
`--ink` beyaza döndüğü için balon beyaz oluyor, üstündeki beyaz ışık da
kayboluyordu. Balonun kendi renkleri var artık, iki temada da koyu kalıyor.
Işık da güçlendi: yay genişledi, arkasına aynı ritimde nefes alan bir hâle
eklendi. Ölçüldü — açık temada kenar 65'te duruyor, ışığın tepesi 252; koyu
temada 81 → 199, ve tepe üstten sağa, sağdan alta kayıyor.

**Balonun üstüne gelince holografik bir yüzey beliriyor.** İmlecin altında bir
parlama, açısı imlece göre dönen folyo bantları ve üstlerinde yıldız tozu; üçü
üç ayrı hızda kayıyor, aradaki fark derinlik hissini veriyor. Balon da imlece
doğru birkaç derece yatıyor. Hepsi imleci izleyen bir maskeyle sınırlı: ilk
denemede folyo bütün kutuyu kaplıyor ve döşeme dikişleri görünüyordu, artık
gezinen bir yama.

## v0.19.0 — 19 Ağustos 2026

**Atlas artık iki soruya cevap veriyor ve bunu manşetin altında söylüyor.**
"Bildiğim diller" haritanın üstünde yüzen cam çubukta iki kelimelik bir
düğmeydi; uygulamayı ilk kez gören biri bulamadı bile. Manşetin altında iki
sekme var: *Dünya ne konuşuyor?* ve *Sen kimlerle konuşabilirsin?* İkincisine
geçince manşet ve giriş cümlesi de değişiyor — sayfa hangi soruyu
cevapladığını kendi söylüyor. Özellik bir kip ayarı olmaktan çıkıp atlasın
yaptığı iki şeyden biri oldu.

Sekmeler manşetin serifiyle ve 22 punto; künyedeki dil ve tema anahtarları 11
punto sans, aynı türden görünmesinler diye ölçüden ayrıldılar. Seçili olmayan
sekmede ok her zaman duruyor, üstüne gelince üç piksel kayıyor ve alt çizgi
soldan sağa çiziliyor. Ok iki sekmede de yer kaplıyor: seçim değişince
yazıların yeri oynamıyor.

**Her soru yalnız kendi araçlarını gösteriyor.** İkinci soruda dil dizini,
"en çok konuşulan diller" bandı ve Görünüm yaprağındaki katman/renk/ton
grupları kalkıyor; geriye senin dillerin, erişim haritası ve rampa kalıyor.
Birinci soruda "Bildiğim" hiçbir yerde geçmiyor — katman listesinden çıktı,
haritanın üstündeki düğme de yalnız tam ekranda görünüyor, çünkü orada manşet
yok. Her bağlamda tek giriş noktası kaldı.

**Dil seçici haritanın üstünden sol sütuna indi.** İkinci soruda o sütun zaten
kısalıyordu; seçici oraya inince haritanın üstü hiç kapanmıyor. 1000px altında
ve tam ekranda yaprak olarak geri dönüyor. Bu arada iki özdeş temsil de
ayıklandı: sol sütundaki kart ile yaprak aynı üç rakamı, aynı Pay/Ana dil
anahtarını ve aynı açıklamayı iki kez gösteriyordu.

**Geçiş animasyonu.** Sekmelerin altındaki çizgi artık her sekmenin kendi
kenarlığı değil, ikisi arasında kayan tek bir çubuk (0,44 sn; ölçüsü etiket
genişliğinden, yedi genişlik × iki dilde sapma 0 piksel). Manşet, giriş
cümlesi ve sol sütundaki kart yedi piksel yükselerek beliriyor. Harita da yeni
renklerine eriyor: dolgu geçişi yalnız o yarım saniye boyunca açık — sürekli
açık olsa her süzgeç ve katman değişimi de yavaşlardı.

**İlk ziyarette bir balon ve kısa bir tanıtım.** Balon yalnız hiç dil
seçilmemişken ve bir kez çıkıyor, ikinci soruyu işaret ediyor. Kenarında bir
ışık dolaşıyor: koni gradyanın açısı 3,4 saniyede bir tur atıyor ve gradyan
yalnız kenarlıkta görünüyor. Balona tıklayınca dört adımlık tanıtım açılıyor —
sayfa kararıyor, yalnız anlatılan yer aydınlık kalıyor, delik ve kutu adımlar
arası kayarak geçiyor. Son adımın düğmesi ikinci soruya geçirip seçiciyi
açıyor. Esc çıkıyor, → ve Enter ilerletiyor.

**Seçili ülkenin kartı dil listesine bağlıydı ama onu dinlemiyordu.** Önce bir
ülkeye, sonra bir dile tıklandığında kart eski hâlinde kalıyor ve "o ülkede
kaç kişiyle konuşabilirsin" yerine ülkenin ana dilini öne çıkarmaya devam
ediyordu. Dil listesi değişince kart da yeniden çiziliyor artık.

Küçük düzeltmeler: "Speakers" düğmesi 300 piksellik sütunda kırpılıyordu (yan
boşluk 13'ten 11'e, düğme boşluğu 8'den 6'ya; on iki piksel pay kaldı, başlık
satırı gerekirse sarıyor). "Bildiğim diller" yaprağındaki Pay/Ana dil anahtarı
dikey kutunun içinde satırın tamamını kaplayıp 146 piksellik içeriğin
çevresinde 272 piksellik boş çerçeve bırakıyordu.

## v0.18.0 — 19 Ağustos 2026

**Göstergede bir ailenin üstüne gelmek onu haritada yalnız bırakıyor.**
Tıklamak süzgeci kalıcı kuruyor, üstüne gelmek yalnız gösteriyor: kalan
ülkeler sönük toprağa dönüyor, aile kendi renginde kalıyor, imleç ayrılınca
hepsi geri geliyor. 0,22 saniyelik renk geçişiyle; "hareketi azalt" açıkken
geçiş yok. Tam ekrandaki alt bantta da çalışıyor. Süzgeç zaten açıkken
devreye girmiyor — harita o soruya çoktan cevap veriyor.

Bu, birkaç sürümdür sözü verilip aslında hiç yayımlanmamış olan şeydi:
denemesi yerel bir dalda, `#anim=1` arkasında kalmıştı ve `main`'e hiç
geçmemişti. Sönme dolgu üzerinden ve `!important` ile yapılıyor; yoğunluk ve
kişi boyamalarında renk `style` özniteliğine yazıldığı için başka türlü
geçilemiyordu. Ölçüldü: Cermen'in üstünde 596, Roman'ın üstünde 655 düğüm
sönüyor, imleç ayrılınca sıfır; kare ortancası 16,7 ms.

**"Speakers" düğmesi kutunun dışında kalıyordu.** 300 piksellik sütunda
başlık 86, üçlü anahtar 182, aralarındaki boşluk 8 piksel — kullanılabilir
272'ye dört piksel kalmıyordu ve üçüncü düğme kırpılıyordu. Yan boşluk 13'ten
11'e, düğme boşluğu 8'den 6'ya indi; artık on iki piksel pay var. Başlık
satırı ayrıca sarabiliyor: yazı tipi büyüdüğünde kırpmak yerine anahtar alt
satıra iniyor.

**"Bildiğim diller" yaprağında iki düğmenin sağında boş bir çerçeve
duruyordu.** Pay/Ana dil anahtarı dikey bir kutunun içindeyken satırın
tamamını kaplıyor, içeriği 146 piksel olduğu hâlde kutusu 272 piksel
oluyordu. Anahtar artık içeriği kadar geniş.

## v0.17.0 — 19 Ağustos 2026

**Tam ekranda gösterge sol sütunu bırakıp alt banda taşındı.** Dokuz satırlık
liste ekranın en okunaklı kenarını boydan boya kapatıyordu. Bant ekranın
eninde ve 47 piksel: üst kenarında ailelerin ülke payını gösteren ince bir
tayf, altında rozetler. Kararma ve buzlu cam yerinde, rozete tıklamak eskisi
gibi süzüyor — bantla Cermen'e basınca 50 ülke mavi kalıyor, 178'i griye
düşüyor.

Tek satıra sığması hesapla oldu, denemeyle değil: dokuz rozet İngilizce
adlarla 1483 piksel istiyor ve "DİL AİLELERİ" başlığı tam da o satırı ikiye
bölen 155 pikseldi. Başlık görsel olarak kalktı (bölümün erişilebilir adı
ondan geldiği için ekran okuyucuda duruyor), punto ve iç boşluklar bir tık
kısıldı. Sonuç: İngilizcede 1366 pikselden, Türkçede 1180'den itibaren tek
satır; altında ikiye sarıyor ve alt köşedeki denetimlerle ölçek şeridi bandın
yeni yüksekliğine göre kayıyor.

**Tam ekrana giriş ve çıkış artık tak diye olmuyor.** Harita kutusunun kip
değişmeden önceki ve sonraki yeri ölçülüp aradaki fark ters dönüşüm olarak
uygulanıyor, sonra kimliğe doğru oynatılıyor. 420 ms, yalnız `transform`,
yani her kare compositor'da: kare ortancası 16,7 ms. Denetimler soluk
açılıyor, gösterge bandı aşağıdan yükseliyor.

Buradaki tuzak ölçümün ne zaman yapıldığıydı: düğme `requestFullscreen()`
çağırıyor ve tarayıcı isteği karşılar karşılamaz kaplamayı ekrana yayıyor, yani
kipi kuran koda gelindiğinde "önceki yer" çoktan yeni yer olmuş oluyordu ve
animasyon hiç başlamıyordu. Ölçüm artık istekten önce. Gerçek tam ekran görünüm
alanını da büyüttüğü için, ölçümün iki yanı farklı pencerelere denk geldiyse
öteleme bırakılıp yalnız oran korunuyor — yanlış köşeden başlamaktansa yerinde
yumuşak bir yakınlaşma.

**Yayım denetimi biçem sayfasının bütünlüğüne de bakıyor.** Bu turda bir
kuralda seçiciyi iki kez yazdım; fazladan açılan tek bir süslü parantez ondan
sonraki bütün kuralları yuttu ve harita bomboş siyah çıktı — ne konsolda hata
vardı, ne sayfa çöktü, yani sessizce yayımlanabilirdi. `check-desktop.mjs`
artık kural sayısına ve bilinen bir sonuca bakıyor: Brezilya Roman kırmızısı
mı. Kasten bozulmuş bir kopyayla sınandı, 410 kural yerine 58 gördü ve
düşürdü.

## v0.16.0 — 18 Ağustos 2026

**Ülke seçili değilken harita kart sütununa doğru büyüyor.** Sütun gösterecek
bir şeyi yokken 312 piksellik boş bir şerit olarak duruyordu. Artık kapalı
başlıyor ve o yeri haritaya bırakıyor: 1500 piksellik bir pencerede harita
776'dan 1110 piksele çıkıyor, %43 daha geniş. Bir yere tıklayınca sütun
açılıp harita yerini geri veriyor; ikisi de aynı 0,44 saniyelik eğride.

Sütun aralığı bu iş için ızgaradan alınıp sütunun kendi kenar boşluğuna
taşındı: `gap` üçüncü sütun sıfırlansa da yerinde duruyor, yani kapalıyken
haritanın sağında 22 piksellik ölü bir şerit kalıyordu. Kart sütunla birlikte
genişlediğinden ilk anlarda metin dar bir kutuda sarılıp duruyor; sütun
220 ms'de son ölçüsünün %94'üne vardığı için karartılı açılış tam o evreyi
örtüyor. İmleç–harita koordinat çevriminin dayandığı kutu geçiş boyunca ve
bittiğinde tazeleniyor, yoksa animasyondan sonra tıklamalar kayardı.
"Hareketi azalt" açıkken geçiş yok, ölçü anında oturuyor; 1360px altında
sütun zaten yok, orada hiçbir şey değişmedi.

**Künye bandı İngilizcede ikiye bölünüyordu.** Dördüncü rakam ("21 · no
majority language") alt satıra düşüyor, sol cetveli boşlukta kalıyor ve sayısı
bir üstteki etiketin dibine giriyordu. Sebep esnek kutunun satır kırma kuralı:
satır, her ögenin sarılmamış genişliğine göre hesaplanıyor, bu yüzden uzun
etiket tek parça sayılıp bandı taşırıyordu — Türkçe etiketler kısa olduğu için
yalnız İngilizcede görünüyordu. Bant artık ızgara: ilk üç sütun içeriğine
göre, dördüncüsü kalan yeri alıp etiketini kendi içinde sarıyor. 560px altında
ikiye ikilik bloğa geçiyor.

**Seçilen yerin kartı artık haritanın altında değil yanında.** Bir ülkeye
tıklayıp kartını görmek için aşağı inmek gerekiyordu; geniş ekranda üçüncü bir
sütun açıldı ve kart oraya taşındı. 1360px altında sütun çözülüp kart eski
yerine, haritanın altına iniyor — dar ekranda hiçbir şey değişmedi.

Yanında masaüstü tipografisi ve levha elden geçti: Newsreader'ın optik boyut
ekseni açıldı (büyük puntoda harfler kendiliğinden inceliyor), manşet
3.1rem'e çıkıp harf aralığı −.032em'e sıkıldı, künye rakamları kendi dikey
cetvelleriyle bir bant oldu. Haritanın basılı levha çerçevesi (1px kenarlık +
içeride ikinci kılcal çizgi) yerini 8px köşeye ve yumuşak bir yükseltiye
bıraktı; kaynak satırı küçük kapitallere geçti; gösterge noktaları yuvarlandı.

**Gösterge tam ekranda da elde.** Yan panel görünmediği için renklerin ne
anlama geldiğini söyleyecek bir şey kalmıyordu. Kopya bir liste üretmek yerine
anahtarın kendisi cam sütuna taşınıyor, dolayısıyla tıklayınca süzme davranışı
da geliyor; çıkışta eski yerine dönüyor.

**Ülke adı haritada ortada durmuyordu.** Ad, çapasının 18 piksel altına
konuyordu — o kaydırma küçük ülkelerdeki iğne dairesiyle çakışmamak içindi ama
iğne çizilmediği hâlde de uygulanıyordu, üstüne yazı taban çizgisine hizalı
olduğu için gövdesi birkaç piksel daha aşağı düşüyordu. Artık kaydırma yalnız
iğne varken uygulanıyor, yoksa ad çapanın tam üstünde ortalanıyor.

**Fare ipucu da katmanı izliyor.** Yazı katmanında bir ülkenin üstüne
gelince "Latin" değil evde konuşulan dil yazıyordu; resmî dil katmanında da
öyle. Artık ipucu kartla aynı kuralı izliyor: yazı katmanında yazıyı, resmî
dil katmanında devletin dilini (ve varsa evin dilinin resmî olmadığını) önce
söylüyor.

Bunu düzeltirken ipucunun içinde çevrilmemiş bir Türkçe dizge daha çıktı
("· çoğunluk yok"): yalnız çoğunluğu olmayan 21 ülkede göründüğü için önceki
taramaya yakalanmamıştı.

Yayım denetimi masaüstü paketlerinin içine de bakıyor artık. Sürüm dizgesinin
ikilide bulunması paketin bu sürümde derlendiğini gösteriyordu ama sayfanın
güncel olduğunu göstermiyordu: numara `-X main.version` ile, sayfa `go:embed`
ile giriyor, ikisi birbirinden bağımsız. APK'da sayfa zaten karşılaştırılıyordu,
masaüstünde karşılığı yoktu — 0.9.0–0.9.2'de eski ikililerin yayımlanmasına yol
açan boşluğun kalan yarısı buydu. Denetim, bir önceki derlemenin `.exe`'siyle
sınandı ve onu bayat saydı.

Çapa algoritmasında sorun yoktu, ölçtüm: 177 ülkenin hepsinde çapa kendi
çokgeninin içinde ve kenara uzaklığın eşdeğer yarıçapa oranı medyanda 0,625
(Polonya 0,742). Erişilmezlik kutbu görsel merkez değildir — içbükey ülkelerde
etiketin sığdığı en geniş yere kayar, ki istenen de odur.

## v0.15.0 — 17 Ağustos 2026

**Aynı renk artık aynı dil sanılmıyor: ton.** Aile rengi aynı kalıyor ama
ailedeki her dil farklı bir açıklık basamağı alıyor — Brezilya, İspanyolca
konuşan komşularından ayrılıyor; Portekiz İspanya'dan; Balkanlar tek mor blok
olmaktan çıkıyor. **Ayarlar → Ton**, varsayılan kapalı.

Kaç basamak gerektiği tahmin edilmedi, hesaplandı. Natural Earth'ün paylaşılan
sınır yaylarından ülke komşuluk grafiği çıkarıldı (316 kara sınırı çifti) ve
her ailenin içinde boyandı: **dört basamak dokuz ailenin hepsine yetiyor**,
sıfır komşu ihlaliyle — yani aynı ailede kara sınırı olan iki ülke asla aynı
tona düşmüyor. Ailenin en çok ülkeye yayılan ilk dört diline sabit basamak
veriliyor, böylece İspanyolca/Fransızca/Portekizce/İtalyanca ve
İngilizce/Almanca/Felemenkçe/İsveççe dünyanın her yerinde ayrı okunuyor.

Merdiven OKLCH'de kuruldu: hue sabit, yalnız açıklık değişiyor, açılan
basamakta chroma biraz kısılıyor. Komşu basamaklar arasındaki en küçük fark
ΔEok 0,089. Haritadaki ayrı dolgu sayısı 9'dan 36'ya çıkıyor. Kurallar tek bir
sınıfa bağlı, açıp kapamak haritayı yeniden çizdirmiyor. Seçim bağlantıya da
giriyor.

Tonun söylemediği şey: **basamak dili tanımlamıyor**, yalnız komşuların farklı
olmasını garanti ediyor. İspanya ile Romanya aynı tonu paylaşır, çünkü komşu
değiller. Haritada çoğunluk olan 121 dilin 98'i tek bir ülkede çoğunluk;
hepsine ayrı ton vermek okunmaz bir harita demekti.

**İngilizce arayüzde Türkçe metinler kalıyordu.** Düğme açıklamaları (title) ve
erişilebilirlik etiketleri yalnız açılıştaki Türkçe iskeletten geliyordu; dili
değiştirmek onlara hiç dokunmuyordu. Masaüstünde 27, telefonda 9 metin dile
bağlandı. Ölçüm sıfıra indi — kalanlar dillerin kendi adları (Français,
Türkçe, Sängö) ve öyle kalmalı.

**Haritadaki seçim etiketi de Türkçe kalıyordu**, iki ayrı sebeple: masaüstünde
ülke adı çeviri işlevinden hiç geçmiyordu (ham ad kullanılıyordu), telefonda
ise dil değişince işaretler yeniden çizilmiyordu. İkisi de düzeltildi.

## v0.14.0 — 17 Ağustos 2026

**Telefonda dışa aktarma yanlış haritanın resmini çekiyordu.** PNG/SVG yalnız
Ayarlar sekmesindeydi ve Ayarlar'a basmak katmanı da geri alıyordu: "Bildiğim
diller" haritasına bakarken dışa aktarmak için Ayarlar'a geçtiğinde harita ana
dile dönüyor, çekilen resim de o oluyordu.

Kökünden düzeltildi: **katman artık yalnız iki yönde sekmeyi izliyor** —
Bildiğim'e girince "bildiğim", Harita'ya girince oradaki seçim. Diller ve
Ayarlar haritaya hiç dokunmuyor.

Üstüne, dışa aktarma **üst çubuktaki bir paylaş simgesine** taşındı: her
sekmede aynı yerde, iki satırlık küçük bir menü (PNG · SVG) açıyor. Ayarlar'daki
"Dışa aktar" kümesi kaldırıldı — aynı şey iki yerde durmasın.

**Masaüstünde "Bildiğim diller" fazla gömülüydü.** Görünüm yaprağını açıp
katman satırından seçmek gerekiyordu; uygulamanın en anlatılası özelliği ek bir
seçenek gibi duruyordu. Artık haritanın üstündeki çubukta kendi düğmesi var:
tek tıkla hem katmanı açıyor hem dil seçimini getiriyor, ikinci tıkta yaprağı
kapatıp önceki katmana dönüyor.

**Masaüstünde "Paylaş" metin yerine simge.** Çubuktaki tek eylem düğmesi ve
simgesi evrensel; yer de açıyor.

Panel tam açıkken üst çubuğun çekilmesi geri alındı: üst çubuk artık paylaş
düğmesini taşıyor, gizlemek bir işlevi elden almak olurdu.

## v0.13.0 — 17 Ağustos 2026

**Kartın en büyük yazısı artık sorduğun soruya cevap veriyor.** Yer kartı hangi
katmanda olursan ol aynı şeyle açılıyordu: ana dilin payı üç büyük rakam, geri
kalan her şey küçük satırlar. Yani "Bildiğim diller" katmanındayken
Bulgaristan'a bakarken en büyük yazı *%85 Bulgarca* oluyor, aradığın *%34 ile
anlaşabilirsiniz* küçük bir dipnotta kalıyordu. Aynı ters hiyerarşi iki katmanda
daha vardı ve iki platformda da aynıydı.

Artık kartın tepesinde katmanın sorduğu soruya cevap veren şey duruyor:

- **Bildiğim diller** — anlaşabildiğin pay, kaç kişi ettiği ve nüfus üç büyük
  rakam olarak; altında payı oluşturan diller kendi renkli rozetleriyle
  (Bulgaristan'da İngilizce %25 · Türkçe %9). Ülkenin ana dili "Ülkenin ana
  dili" başlığı altına, kendi rakamlarıyla iniyor.
- **Yazı** — yazı sistemi en büyük satır, altında hangi dile ait olduğu. Eskiden
  "Yazı sistemi · Kiril" kartın en küçük yazılarından biriydi.
- **Resmî dil** — devletin dili en büyük satır, hukuken mi fiilî mi olduğuyla
  birlikte; ana dil bloğu altına iniyor. Resmî dil ayrıca aşağıda tekrar
  edilmiyor.
- **Ana dil** — olduğu gibi kalıyor; orada zaten doğruydu.

Bu dört durum iki platformda da ölçüldü.

## v0.12.3 — 17 Ağustos 2026

**macOS uygulaması PNG'ye basınca çöküyordu.** Köprü 0.12.1'de ilk kez
gerçekten koştu ve içindeki bir satır süreci düşürdü: sayfaya sonucu bildiren
`evaluateJavaScript:completionHandler:` çağrısına, blok beklenen yere `$()`
verilmişti. Blok bekleyen bir parametreye nesne vermek ObjC düzeyinde çöküyor
ve JS'in `try/catch`'i onu yakalayamıyor. Artık gerçek bir boş işlev veriliyor.

Bu satırın gözden kaçmasının sebebi denetimin kapsamıydı: 0.12.1'in denetim
kipi yalnız dosya yazma yolunu koşuyordu, geri bildirim yolunu değil. Yazma
geçiyordu, çöken satıra hiç uğranmıyordu. Şimdi denetim ikisini de koşuyor ve
yayım iş akışı üçüncü bir kapı arıyor (`geri bildirim: ok`) — çökerse gerçek
macOS koşucusunda çöküyor, kullanıcıda değil.

Yanında iki emniyet: geri bildirim hiç gelmezse buton sonsuza kadar beklemiyor
(dosya bildirimden *önce* yazıldığı için zaman aşımında başarı varsayılıyor), ve
İndirilenler klasörü yalnız gerçekten yoksa oluşturuluyor.

**Dışa aktarılan PNG aşırı düşük çözünürlüklüydü.** Çıktı boyutu görüş
kutusunun *harita birimlerine* bağlıydı (`vb.w × 2`), yani yakınlaştıkça kutu
küçüldüğü için çıktı da küçülüyordu: telefonda 387×837 gibi. Artık uzun kenar
piksel olarak hedefleniyor (2800) ve ölçek ondan türetiliyor; tuval sınırı ve
WebView belleği için tavanlar var. Ölçüldü — telefonda dünya görünümü ve 16 kat
yakınlaştırılmış görünüm ikisi de 1375×2800, masaüstünde 2800×1226. Chromium
SVG'yi hedef boyutta yeniden rasterize ettiği için sonuç büyütülmüş bir bitmap
değil, gerçekten keskin; bu da ölçüldü.

## v0.12.2 — 17 Ağustos 2026

**"Bildiğim diller" aynı şeyi iki kez gösteriyordu.** Seçtiğin diller hem
kaldırılabilir rozetler halinde bir satırda, hem de aşağıdaki listede mavi ve
✓'li satırlar olarak duruyordu — iki gösterim, tek durum, boşa giden yer.
Rozet satırı kalktı; listedeki işaretli satır zaten hem gösteriyor hem
dokununca kaldırıyor.

Bunu yaparken seçimlerin ulaşılmaz kalabileceği bir durum vardı: bir dil
arayınca seçtiklerin süzgeçten düşüyordu. Artık seçtiğin diller aramadan
bağımsız olarak listenin en başına sabitleniyor. Aynı çifte gösterim
masaüstündeki "Dillerim" yaprağında da vardı, orada da kaldırıldı.

Yanında iki küçük düzeltme:

- Telefondaki üç rakam kısa biçim kullanıyor. "1,7 milyar" üç kutuluk satıra
  sığmayıp iki satıra sarıyordu; artık "1,7 mlr".
- Arama kutusunda **iki temizleme düğmesi** yan yana duruyordu: biri bizim,
  biri tarayıcının `type="search"` için kendiliğinden çizdiği. Tarayıcınınki
  gizlendi — bizimki dokunma alanı ölçüsünde ve süzgeci de sıfırlıyor.

## v0.12.1 — 17 Ağustos 2026

**macOS uygulamasında PNG ve SVG halen kaydetmiyordu.** 0.12.0'ın köprüsü
kuruluyorsa çalışıyor, kurulmuyorsa hiçbir şey söylemiyordu: kurulum bir
`try/catch` içinde sessizce yutuluyor, sayfa da köprüyü bulamayınca eski
`<a download>` yoluna düşüp — o yol WKWebView'de hiçbir şey yapmadığı hâlde —
"İndirildi" yazıyordu. Yani hata iki kez sessiz kalıyordu.

Üç şey değişti:

- **Sayfa artık yalan söylemiyor.** Bir uygulama kabuğunun içinde olup
  olmadığımıza bakılıyor (WKWebView'de `window.webkit.messageHandlers`,
  WebView2'de `window.chrome.webview`, Android WebView'de kullanıcı
  aracısındaki `; wv)`) ve köprü yoksa buton "Bu sürüm kaydedemiyor" yazıyor.
  Gerçek tarayıcıda hiçbir şey değişmedi.
- **Köprünün hatası yutulmuyor.** Kurulum durumu bir dizge olarak tutuluyor,
  yazma işi de köprüden ayrı bir işleve çıkarıldı.
- **Gerçek bir Mac'te ölçülüyor.** Betiğin denetim kipi — yayım iş akışının
  Hakkında penceresini doğrulamak için macOS koşucusunda zaten çalıştırdığı kip
  — şimdi köprünün kurulduğunu *ve* İndirilenler'e yazma yolunun işlediğini de
  bildiriyor (küçük bir dosya yazıp varlığını doğrulayıp siliyor). İkisinden
  biri tutmazsa sürüm hiç çıkmıyor. Bu köprü Mac olmadan yazıldığı için tek
  doğru yol buydu.

Kurulumdan `protocols` bildirimi de kaldırıldı: WebKit yöntemi doğrudan
çağırıyor, bildirim bir şey eklemiyor ama JXA'da kimi sürümlerde kurulumun
tümünü düşürüyor — köprünün sessizce kurulmamasının en olası sebebi.

## v0.12.0 — 17 Ağustos 2026

**Telefon arayüzü baştan kuruldu.** 0.2 döneminden kalma düzenin üstüne
güncelleme üstüne güncelleme binmişti: katman, renk ölçütü, ayrıntı düzeyi,
tema, dışa aktarma ve arayüz dili tek bir yüzen kartın içinde üst üste
duruyordu, o kartı açan `◧` düğmesi de ne yaptığını söylemiyordu. Neyin nerede
olduğu görünmüyordu.

Yerine **alt sekme çubuğu** geldi — iOS'ta tab bar, Android'de navigation bar.
İkisinin de kuralı aynı: *sekme bir varış noktası, bir kip değil.* Dört varış
noktası, hepsi tek dokunuşla ve hep aynı yerde:

- **Harita** — panelin başlığında haritanın yanıtladığı soru (Ana dil · Yazı ·
  Resmî dil), gövdesinde renk anahtarı. Anahtar ana dil katmanında hiç
  yoktu, çünkü yüzen kartta yer yoktu.
- **Diller** — arama ve 270 dilin dizini. Bir dile dokununca harita süzülüyor
  ve Harita sekmesine dönüyor.
- **Bildiğim** — kendi sekmesi. Üç büyük rakam (kaç dil, kaç kişiye
  ulaşıyorsun, kaç ülkede), seçtiğin diller ve seçim listesi. Sekmenin üstünde
  kaç dil işaretlediğini gösteren bir rozet var.
- **Ayarlar** — renk ölçütü, ayrıntı düzeyi, tema, dışa aktarma, arayüz dili.

Her sekme kendi panel yüksekliğini hatırlıyor: haritada panel alçak durup
haritayı gösteriyor, dil dizininde tam açılıyor. Panel tam açıldığında üst
çubuk çekiliyor. Sekme çubuğu opak: panelin gövdesi arkasından aşağı kayarken
camın ardından liste satırları okunuyordu, iki metin üst üste biniyordu.

**PNG ve SVG indirme hiçbir yere dosya yazmıyordu.** Sayfa "İndirildi" diyor,
dosya ne İndirilenler'de ne galeride oluyordu. Sebep: `<a download>` yalnız
tarayıcıda çalışıyor — ne Android WebView'in, ne WKWebView'in, ne WebView2'nin
indirme işleyicisi var, tıklama sessizce yutuluyordu. Üç kabuğun her birine
kaydetme köprüsü eklendi (Android `JavascriptInterface` + MediaStore, macOS
`WKScriptMessageHandler`, Windows WebView2 `Bind`), dosyalar İndirilenler
klasörüne yazılıyor ve buton yazısı artık gerçekten olanı söylüyor. Android
tarafında yeni izin istenmiyor.

**Tam ekranda "Bildiğim diller" katmanını seçmek çıkmaz sokaktı.** Dil seçimi
yalnız sol paneldeki dizinde duruyordu, tam ekranda o panel yok — katmanı
seçtikten sonra Esc ile çıkıp dil seçmek, sonra geri girmek gerekiyordu.
Masaüstüne haritanın içinde açılan **"Dillerim"** yaprağı eklendi: okuma
biçimi, üç büyük rakam, seçtiğin diller ve kendi arama alanıyla dil listesi.
Katmana geçince, hiç dil seçilmemişse kendiliğinden açılıyor. İki kipte de aynı
yerde, çünkü haritanın kendi içinde.

**Toplam kaç kişiyle konuşabileceğin rakamı bayat kalıyordu.** Altyazıda vardı
ama yalnız süzgeç değişince yazılıyordu; dil ekleyip çıkarınca güncellenmiyor,
altı dil seçiliyken bile "Bildiğiniz dilleri seçin" yazıyordu.

**İsveç'te %95 ile %85 çelişki gibi okunuyordu.** İki sayı iki ayrı şeyi
ölçüyor — kartın üstündeki "bu dili konuşuyor" ana dil ve ikinci dili birlikte
sayıyor, aşağıdaki liste ise evde konuşulan ana dili. Fark 20 ülkede var, en
büyüğü Endonezya (%94 / %20: Endonezce'yi neredeyse herkes konuşuyor ama evde
konuşan beşte bir). Kart artık farkı olan yerlerde ikisini bağdaştıran bir
satır yazıyor.

Yanında iki veri düzeltmesi:

- Dağılım tablolarındaki takma adlar artık `data.json`'a kanonik adıyla
  giriyor. "Filipince (Tagalog)" satırı dil kaydının adı olan "Filipince" ile
  eşleşmiyordu: Filipince bilen biri için Filipinler ve Kuzey Mariana Adaları
  sıfır sayılıyordu. 234 ülkenin hepsinde çoğunluk dili artık dağılımda
  bulunuyor.
- Hırvatistan'da dili konuşanların payı (%95) evde konuşanların payından (%96)
  küçüktü — tanım gereği imkânsız. Düzeltildi ve derlemeye bunu bir daha
  geçirmeyecek bir denetim eklendi.

**Fare ipucu HUD çubuğunun altında kalıyordu.** İmleç "Görünüm · Tablo ·
Paylaş" çubuğunun altına gelen bir ülkenin üzerindeyken ipucu metni çubuğun
ardında kalıyordu; z-sırası düzeltildi.

## v0.11.1 — 17 Ağustos 2026

**Nüfus masaüstünde silik bir dipnottu.** Telefonda üç büyük rakamdan biri
olarak duruyor — pay, kişi, nüfus — ve o kadar farklı görünüyordu ki telefona
özel bir istatistik sanılmıştı. Aynı veri masaüstünde de vardı, ama ölçü
çubuğunun altında küçük gri bir satırda: "Ülke nüfusu ≈ 36,6 milyon."

Masaüstü kartı da artık üç rakamı gösteriyor, kendi tipografisiyle:
mastheaddeki `.stats` kalıbı — serif rakam, altında küçük büyük harfli etiket.
Üçü hep tek satırda duruyor; dar panelde sarınca üçüncüsü tek başına alta
düşüyor ve blok dağılmış gibi görünüyordu. Bölge kartında etiket "bölge
nüfusu" oluyor.

Telefon menüsünde **"Dışa aktar" başlığı çevrilmiyordu**: altı başlıktan yalnız
ilk dördü dile göre yazılıyor, İngilizce arayüzde LAYER / COLOUR BY / DETAIL
LEVEL / THEME'in altında Türkçe DIŞA AKTAR duruyordu.

## v0.11.0 — 16 Ağustos 2026

### Telefonda da aynı sebep, aynı çözüm

Telefondaki kasma masaüstündekiyle aynı kaynaktanmış. Ölçüldü (Pixel 7,
Avrupa, bölge kipi, 1 sn kaydırma): **398 ms raster / 613 iş**; bütün
konturları kapatmak 371 ms, yani orada da kontur değil.

Jest tamponu telefona da taşındı: **398 → 80–88 ms** (613 → ~275 iş), üç
koşuda tutarlı. Tampon payı 0,28; 0,5 / 0,8 / 1,1 de denendi, daha iyisini
vermedi (81 / 88 / 90 ms).

Taşırken bir hata çıktı: mobil sürükleme ölçeğini `svg.getBoundingClientRect()`
üzerinden alıyordu. Tampon SVG'yi görünenden büyük çizdiği için ölçek küçülüyor
ve harita parmaktan yavaş kayıyordu — 180 pikselde 116 piksel, tam olarak
tampon oranı kadar. Ölçü artık `#stage`ten; koddaki yorum da zaten bunu
söylüyordu ama satır öyle yapmıyormuş. Sürükleme sonrası sapma **0,000**.

### "Bildiğim diller" telefona geldi

Yeni kırmızı–yeşil şerit (komşu kutular arası en kötü fark ΔE 9,5) telefonda
da kullanılıyor; eskisi tek tonluydu. Telefonda imleç olmadığı için
masaüstündeki ipucunun işini yer kartı yapıyor: halkın yüzde kaçıyla
anlaşılabileceği, kaç kişi ettiği ve paya en çok katkı veren üç dil.

Bölge birleştirmesi veriden geldiği için telefonda da geçerli: Birleşik
Krallık 4, Fransa 18, İspanya 19, Türkiye 81.

### Masaüstünde iki düzeltme

**Kart metnin bittiği yerde bitiyor.** 0.10.0'da kartı sütunu dolduracak
şekilde ayarlamıştım; içerik kısa olunca cam kutu boş boş devam ediyordu.
Artık içeriği kadar uzun, sığmazsa tavana dayanıp kendi içinde kayıyor
(Belarus 702 px kutu / 700 px içerik; Hindistan 779 px kutu / 1050 px içerik).

**Cam jest boyunca bulanıklığı bırakıyor.** Kaydırırken cam, arkasındakine
uyum sağlaması saniyeler süren bayat bir görüntü gösteriyordu. Sebebi 0.10.0'ın
yan etkisi: harita artık compositor'la kaydırılıyor ve yeniden rasterize
edilmiyor, dolayısıyla `backdrop-filter`ın kaynağı da tazelenmiyor. Jest
boyunca bulanıklık kapanıyor, bitince yerine oturuyor — telefon arayüzü bunu
zaten böyle yapıyordu.

## v0.10.0 — 16 Ağustos 2026

### Kaydırma: 774 ms rasterden 39 ms'ye

Tam ekranda Avrupa'ya yaklaşıp bölge kipinde kaydırmak kasıyordu. Önce yanlış
ölçtüm: kare sayacı kurdum, her koşulda 60 fps çıktı — o ölçüm geçersiz, çünkü
`requestAnimationFrame` raster yetişmese de tıkmaya devam ediyor. Tracing ile
rasterizasyonu ölçünce (1 sn'lik kaydırma):

```
tam ekran, Avrupa, bölge   raster 774 ms / 1465 iş
pencere içi                raster 389 ms /  600 iş
bütün konturlar kapalı     raster 779 ms      ← fark yok
tarama desenleri düz renk  raster 804 ms      ← fark yok
piksel yoğunluğu 1x        raster 794 ms      ← fark yok
```

Kontur değil: 0.4.0'daki kontur işi tuttuğu için maliyet artık karo sayısında.
`viewBox` her karede değişince katmanın tamamı geçersizleşiyor ve her karo
yeniden rasterize ediliyor; alan 2× olunca iş de 2×.

Jest boyunca `viewBox` artık donduruluyor, katman CSS dönüşümüyle kaydırılıyor.
Bu bir kez denenip geri alınmıştı: compositor yalnız çizilmiş pikselleri
taşıyabildiği için kaydırılan yönde boş alan kalıyordu. Fark şu: artık görünenin
her kenarından **%28 fazlası** çiziliyor, pay tükenince tampon bir kez yenileniyor.

```
tam ekran, Avrupa, bölge   774 → 39 ms   (1465 → 56 iş)
pencere içi                389 → 20 ms
```

Doğruluk ayrıca sınandı: paydan uzun bir sürüklemeden sonra `viewBox` sapması
**0,000** harita birimi, gizlenen yol kümesi ve beş noktadaki isabet testi
tamponsuz yolla birebir aynı, jest bittiğinde bütün satır içi biçimler
temizleniyor. Jest ortasında kenarda boşluk yok.

### Veri hangi düzeydeyse sınır orada

Fransa'da bölge verisi var, département verisi yok; ama harita her
département'ın sınırını çiziyordu — elle Manchester seçilebilecekmiş gibi
duruyor, üstüne gelince "İngiltere" yazıyordu. Aynısı İspanya, İtalya ve
Birleşik Krallık'ta.

Sınır ağı artık kenarın iki yanındaki *veri birimlerini* karşılaştırıyor,
kaynak dosyadaki idari birimleri değil: ikisi de aynı birime düşüyorsa o kenar
hiç çizilmiyor. İç sınır ağı **11 883 noktadan 9445'e**, 126 kovadan 99'a indi.

Birleşik Krallık dört ülkeye, Fransa 18 bölgeye, İspanya 19 özerk topluluğa,
İtalya 20 bölgeye iniyor. Türkiye'nin 81 ili, Almanya'nın 16 eyaleti, Rusya'nın
83 öznesi olduğu gibi kalıyor — oralarda veri zaten o düzeyde.

### Tam ekranda ülke kartı

Sabit bir kutuda kaydırmak yerine sütunun dibine kadar uzanıyor; ölçek şeridi
görünürken onun üstünde bitiyor.

## v0.9.4 — 16 Ağustos 2026

**Tam ekranda bir ülkeye tıklayınca hiçbir şey olmuyordu.** Ülke kartı sayfada
haritanın altında duruyor; tam ekran onu görünümün dışında bırakıyordu. Ülke
gerçekten seçiliyordu — sınırı da vurgulanıyordu — ama kart ekranın altında
kalıyordu, yani tıklamak boşa gidiyormuş gibi görünüyordu.

Kart artık tam ekranda haritanın yanında, panel sütununda açılıyor: buzlu cam,
tek sütun, uzunsa kendi içinde kayan. Azınlık listesi de aynı şekilde taşınıyor.
Kip kapanınca ikisi de sayfadaki eski yerlerine, eski sıralarıyla dönüyor
(girip çıkmayı üç tur denedim, düğümler çoğalmıyor ve sıra bozulmuyor).

Kapalı azınlık listesi cam bir boş kutu olarak görünüyordu: `display` kuralı
`[hidden]` özniteliğini eziyordu — ölçek şeridinde de aynı hata olmuştu.

## v0.9.3 — 16 Ağustos 2026

**0.9.0, 0.9.1 ve 0.9.2 sürümleri 0.8.0 ikililerini yayımlamış.** İndirilen
.dmg'nin "Hakkında" penceresi 0.8.0 yazıyordu ve yeni arayüz yoktu; sürüm
numarası, notlar, etiket, hepsi doğruydu — yalnız dosyalar eskiydi.

Sebep: `make desktop` paketleri `desktop/dist/` altına üretiyor (orası
`.gitignore`'da), yayım iş akışı ise depodaki `dist/` klasörünü yüklüyordu.
İkisi arasında kopyalayan bir şey yoktu, yani `dist/` en son elle güncellendiği
güne — 0.8.0'a — çakılı kalmıştı.

İki tarafı da kapatıldı. Derleme artık paketleri `dist/`e taşıyor
(`make publish`), ve yeni bir denetim (`tools/check-dist.py`) paketlerin içine
bakıyor: mac paketinin `Info.plist` sürümü, ikililerdeki sürüm dizgesi ve
APK'nın içindeki sayfanın depodakiyle aynı olması. Yayım iş akışı bunu
yüklemeden önce koşuyor, düşerse sürüm çıkmıyor. Bayat paketler bu denetime
sokulduğunda dördünde de takıldı.

**Tam ekranda üstte ve altta boş şerit kalıyordu.** Harita 2,29:1, ekran ise
genelde 16:10; sarmalayıcı haritanın oranında ölçüldüğü için görünüme
sığdırılıyor ve kalan yer boş duruyordu. Artık görüş kutusunun oranını ekran
belirliyor: harita ekranı dolduruyor, yaklaşmışken kenarlarda daha çok yer
görünüyor. Dünya görünümünde kutu haritadan yüksek kaldığında ortalanıyor,
üstte ve altta okyanus devam ediyor — dikiş belli olmuyor.

## v0.9.2 — 16 Ağustos 2026

**Yayımlanan sürüm ikinci yenilemeye kadar görünmüyordu.** Hizmet çalışanı
sayfayı önce önbellekten veriyor, ağ kopyasını arka planda tazeliyordu; yani
yeni bir sürüm çıktığında ilk açılışta hâlâ eskisi geliyordu. 0.9.0 çıktıktan
sonra tam olarak bu oldu.

Ölçüldü: sahte bir sitede eski sayfa önbelleğe alınıp sunucudaki dosya
değiştirildiğinde yeni sürüm **2. yenilemede** geliyordu. Sayfa istekleri artık
önce ağdan gidiyor, ağ yoksa önbelleğe düşülüyor — aynı ölçümde **1. yenileme**.
Sunucu tamamen kapalıyken sayfa yine açılıyor, yani çevrimdışı çalışma duruyor.
İkon ve manifest gibi sürümle değişmeyen dosyalarda önbellek yine önce.

## v0.9.1 — 16 Ağustos 2026

Tablo açıkken harita alanı gizleniyor; tam ekran düğmesi de o sırada
görünmüyor. Ama macOS menüsündeki **Yalnız Harita (⇧⌘F)** düğmeye doğrudan
basıyor, yani menüden girilince ekranı boş bir okyanus kaplıyordu. Tam ekran
artık her zaman önce tabloyu kapatıyor.

Pencere yeniden boyutlandırılınca harita gereksiz yere yeniden çiziliyor ve
adres çubuğuna yazılıyordu; bu iş yalnız tam ekranda gerekli, orada
sarmalayıcının ölçüsünü biz veriyoruz.

## v0.9.0 — 16 Ağustos 2026

**Masaüstü arayüzü elden geçti.** Denetimler haritanın üstüne taşındı,
tam ekran kipi eklendi, "Bildiğim diller" katmanının rengi ve ipucu
yeniden yapıldı.

### Başlık şeridi on altı düğme taşıyordu

Dört katman, üç boyama, üç ayrıntı düzeyi, süzgeci kaldır, tablo,
bağlantı, PNG, SVG ve üç yakınlaştırma — hepsi tek bir sırada yan yana.
Her yeni harita kipi bunu biraz daha karıştırdı.

Şeritte artık yalnız başlık var. Haritanın sol üstünde üç düğmelik bir cam
çubuk duruyor: **Görünüm**, **Tablo**, **Paylaş** (süzgeç açıkken bir de
"Süzgeci kaldır"). Katman, renk ve ayrıntı seçenekleri Görünüm yaprağında
gruplanmış, her grubun ne işe yaradığını anlatan birer satırla. Dışa
aktarma Paylaş yaprağında. Karşı köşede yakınlaştırma yığını.

### Tam ekran

Harita bazen ekranda küçük kalıyordu. **⛶** düğmesi haritayı görünümün
tamamına açıyor — sayfa, kenar çubuğu, kartlar kalkıyor. Fullscreen API
varsa gerçek tam ekrana geçiliyor (tarayıcı çerçevesi de kalkıyor),
yoksa sabit konumlu bir kaplamaya düşülüyor. Denetimler zaten haritanın
içinde olduğu için iki kipte de aynı yerleşim geçerli. macOS uygulamasında
Görünüm menüsünde **Yalnız Harita (⇧⌘F)** olarak da var.

**Paneller sol ya da sağ kenarda durabiliyor** (⇄), seçim tarayıcıda
saklanıyor.

Yüzen yüzeyler buzlu cam — altındaki harita sızıyor, böylece panelin
nereye denk geldiği görünüyor. `backdrop-filter` desteklenmiyorsa ya da
kullanıcı saydamsızlık istiyorsa düz panel rengine düşüyor: okunurluk
her durumda camdan önce geliyor. Sayfanın geri kalanı eskisi gibi düz ve
keskin.

### "Bildiğim diller": ipucunda yüzde, yeni renk şeridi

Bir ülkenin üstünde dururken artık **halkın yüzde kaçıyla
anlaşabileceğiniz**, kaç kişiye denk geldiği ve bu paya en çok katkı veren
üç dil yazıyor.

Renk şeridi de değişti. Eskisi tek tonun koyudan açığa gitmesiydi; komşu
kutular arasındaki en küçük CIEDE2000 farkı **4,5** idi, yani Çin ile
Afganistan ayırt edilemiyordu. Yenisi kırmızıdan yeşile gidiyor ve en kötü
komşu farkı **9,5** — normal görme ve üç renk körlüğü türünün hepsinde
ölçüldü. Düz kırmızı–yeşil şerit de denendi ama protanopide fark **1,1**'e
düşüyor, uçlar arasında yalnız 3,1 kalıyordu; onun yerine parlaklığı da tek
yönlü artan, OKLCH'te aranmış düzgün bir eğri kullanıldı (uçlar arası
50,7–77,3).

### macOS "Hakkında" penceresi

Telif satırı yoktu ve uygulamanın simgesi yerine genel bir klasör
görüntüsü çıkıyordu. Artık **© 2026 Crude** yazıyor, uygulamanın kendi
simgesi görünüyor ve sürümün yanındaki parantez kalktı — oraya
osascript'in derleme numarası sızıyordu. Yayım iş akışı bu üçünü de
gerçek macOS koşucusunda doğruluyor.

### Yol boyunca çıkan hatalar

- Tablo açılınca harita alanı tümden gizleniyordu; denetimler oraya
  taşınınca tabloyu kapatan düğme de kayboluyordu.
- İpucu kapalıyken yalnız saydamlığı sıfırlanıyordu; kutu yerleşimde
  kalıyor ve pencere daraltılınca sayfayı yana taşırıyordu.
- `hover()` içinde yerel bir değişken dil sözlüğü erişimcisini
  gölgeliyordu.
- Bölge verisi olan ülke sayısı üç yerde hâlâ 12 yazıyordu; 0.7.0'da 18
  olmuştu.

Telefon arayüzü bu sürümde değişmedi.

## v0.8.0 — 16 Ağustos 2026

### 0,94 milyar kişinin dili görünmüyordu

0.7.0'ı yazarken not ettiğim eksik, bakınca sandığımdan çok daha büyük
çıktı. Dağılım tablolarında satırı olan ama dil tablosunda karşılığı
bulunmayan **186 dil** vardı; eşleşmeyen satır sessizce düşüyordu ve
düşenlerin toplamı **0,94 milyar kişiydi**. En büyükleri Cava dili
(90 milyon), Wu Çincesi (85), Bhojpuri (74), Yorubaca (48), Lingala (44),
Oromoca (44), Sunda dili (42), Sindhi (40).

İki ayrı sorun çıktı. Bir kısmı gerçekten kayıtsızdı; bir kısmı ise
**aynı dilin iki yazımıydı** — tablolar yıllar içinde farklı adlarla
yazılmış: "Vu Çincesi" ile "Wu Çincesi", "Yoruba" ile "Yorubaca",
"Tayvanca (Hokkien)" ile "Min Çincesi", "Fulfulde" ve "Pulaar" ile
"Fulaca". Bunlar için bir takma ad tablosu kuruldu.

2 milyondan çok konuşanı olan 63 dilin hepsi kaydedildi; düşen 0,94
milyardan geriye **0,057 milyar** kaldı (89 küçük dil, en büyüğü
2 milyon). Dil sayısı **219'dan 270'e**, aile etiketi 54'ten 55'e çıktı;
ana dili sayılan nüfus 7,19 milyardan **7,98 milyara**.

### Karşılaştırma

Ülke kartındaki **"… ile karşılaştır"** düğmesi bir yeri sabitliyor;
ikinci bir yer seçilince kart iki sütuna dönüyor. Altta **iki yerde de
konuşulan diller** listeleniyor, oranlar iki paydan küçüğü — yani o dille
kaç kişiyle anlaşılabileceğinin alt sınırı. Türkiye ile Almanya'yı
karşılaştırınca ortak liste Türkçe %2, Kürtçe %1,2, Arapça %1,2 çıkıyor.
Ülkeler kadar bölgeler de karşılaştırılabiliyor — Tataristan ile
Çuvaşistan, Québec ile Ontario.

### Bildiğim diller

Dördüncü bir katman: **Bildiğim**. Dil listesinden bildiğiniz dilleri
seçiyorsunuz, harita her ülkeyi o dillerden en az birini konuşan nüfusun
payıyla boyuyor — ana dil ya da ikinci dil olarak. Türkçe + İngilizce
seçince dünyada ≈1,81 milyar kişi çıkıyor. Seçim tarayıcıda saklanıyor ve
bağlantıya giriyor (`#k=know&kn=tr.en`), yani paylaşılabiliyor.

Katmanın iki okuma biçimi var. **Pay** yukarıdaki gibi çalışıyor. **Ana dil**
ise yalnız seçtiğiniz dillerden birinin *evde konuşulan çoğunluk dili* olduğu
ülkeleri yakıyor — her biri kendi dil ailesinin renginde, öbürleri sönük.
Türkçe + İngilizce seçince 38 ülke, ≈538 milyon kişi. "Nerede anlaşırım" ile
"nerede benim dilim konuşulur" ayrı sorular; ikisi ayrı kipte duruyor.

Pay kipinde paylar toplanıp %100'de kırpılıyor: iki dili birden bilenler iki
kez sayıldığı için rakam bir üst sınır. Bu kartta ve göstergede yazıyor.

### PNG ve SVG olarak indirme

Üst çubuğa **PNG** ve **SVG** düğmeleri geldi; o anki görünüm — yakınlık,
katman, süzgeç, seçim — tek dosya olarak iniyor. SVG tek başına duruyor:
sayfanın stil sayfasından yalnız haritayı ilgilendiren kurallar ve
kullanılan renkler içine kopyalanıyor, budanmış yollar hiç yazılmıyor.
Dosya adı görünümden türetiliyor (`dunya-dilleri-off-french.svg`).
Telefonda ikisi de katman menüsünde.

### macOS menü çubuğu

Uygulamanın menü çubuğunda ad olarak **"osascript"** yazıyordu ve
Hakkında, Dosya, Görünüm menüleri hiç yoktu. Sebebi: uygulama menüsünün
başlığı `NSMenuItem`'dan değil çalışan sürecin paket adından geliyor,
pencere de osascript'in içinde açılıyor. Paket sözlüğündeki ad artık
açılışta değiştiriliyor.

Menü de tamamlandı: **Hakkında** (sürüm numarasıyla), Gizle / Diğerlerini
Gizle / Tümünü Göster, **Dosya** (bağlantıyı kopyala, pencereyi kapat),
**Düzen** (geri al, kes, kopyala, yapıştır, tümünü seç), **Görünüm**
(yakınlaş, uzaklaş, sığdır, tabloyu aç/kapat, tam ekran), **Pencere**.
Görünüm menüsü sayfanın kendi düğmelerini tetikliyor, yani menü ile araç
çubuğu aynı işi yapıyor. "Çık" artık kendi seçicisini kullanıyor: eskiden
macOS başlığı "Quit and Keep Windows" diye değiştiriyordu, üstelik
İngilizce.

Mac'e erişimim olmadığı için bunu körlemesine göndermek istemedim:
betiğe menüyü kurup yazdıran bir denetim kipi eklendi ve yayım iş akışı
bunu **macOS koşucusunda çalıştırıp** paket adının ve beş menünün
yerinde olduğunu doğruluyor. Doğrulama düşerse sürüm yayımlanmıyor.

## v0.7.0 — 16 Ağustos 2026

**Bölge verisi 12 ülkeden 18'e, 313 bölgeden 507'ye çıktı.** Haritanın en
büyük boş lekeleri kapandı.

**Rusya · 83 federal özne.** Federasyonda 30'dan fazla dil cumhuriyet
düzeyinde resmî; harita bugüne kadar Rusya'yı tek renk çiziyordu. Artık
Tataristan Tatarca, Çuvaşistan Çuvaşça, Saha Sahaca, Tuva Tuvaca ile Türk
dilleri renginde; Çeçenistan, İnguşetya, Dağıstan ve Kabardey-Balkar kendi
Kafkas dilleriyle ayrı duruyor. Kaynak 2021 sayımı. 32 yeni dil geldi:
Tatarca, Başkurtça, Çuvaşça, Sahaca, Tuvaca, Çeçence, Avarca, Lezgice,
Osetçe, Marice, Udmurtça, Buryatça, Kalmukça, Çukçice ve diğerleri.

**Çin · 31 eyalet.** "Çince" tek bir dil değil: Mandarin, Kantonca, Wu, Min,
Hakka, Xiang ve Gan karşılıklı anlaşılmaz. Harita bunları ilk kez ayırıyor —
Şanghay ve Zhejiang Wu, Fujian ve Hainan Min, Jiangxi Gan, Hunan Xiang,
Guangdong Kantonca. Sincan Uygurca, Tibet Tibetçe, İç Moğolistan Moğolca,
Guangxi'de Zhuangca.

**Nijerya · 37 eyalet.** Ülkenin çoğunluk dili yok; asıl dağılım eyalet
düzeyinde. Kuzey Hausa, güneybatı Yorubaca, güneydoğu İgboca, Nijer Deltası
ise Nijerya Pidgini kuşağı.

**Güney Afrika · 9 il.** 12 resmî dilin hiçbiri ülke genelinde çoğunluk
değil. Census 2022: KwaZulu-Natal'da Zuluca %78, Doğu Cape'te Xhosa %77,
Batı Cape'te Afrikaanca %41, Limpopo'da Sepedi %52.

**Fransa · 18 bölge** (Korsikaca, Bretonca, Oksitanca, denizaşırı kreoller)
ve **Almanya · 16 eyalet** (Zensus 2022 hane dili; Berlin'de Türkçe %5,
doğu eyaletlerinde %1'in altında).

**Brezilya bilerek dışarıda:** 27 eyaletin hepsinde Portekizce ~%98, yani
2389 nokta karşılığında tek renkli bir yüzey. Kırım, Sivastopol ve Paracel
Adaları da alınmadı — Natural Earth bunları Rusya'ya ve Çin'e bağlıyor, bu
depo ise sınırlarda taraf tutmuyor. Bölge kipine geçmek artık hiçbir
yarımadanın hangi ülkeye sayıldığını değiştirmiyor.

**Dil sayısı 155'ten 219'a çıktı**; 64'ü bu turda geldi. Aile etiketi 44'ten
54'e: Nah-Dağıstan, Kuzeybatı Kafkas, Tunguz, Çukçi-Kamçatka, Hmong-Mien,
Nil-Sahra ve Nijer-Kongo'nun dört yeni kolu.

### Ve kasma geri gelmedi — tersine hızlandı

Geometri %83 büyüdü (21.628 → 39.683 nokta). Ölçüm yapılmadan eklenseydi
bölge kipi iki katı pahalıya gelecekti; ilk ölçüm Rusya'ya yakınlaşınca
1956 → 3772 ms gösterdi. Katman katman ölçülünce iki ayrı sebep çıktı.

**Birincisi `stroke-linejoin: round`.** Sınır ağlarında duruyordu ve tek
başına maliyetin **%29**'unu tutuyordu: on beş bin köşenin her birinde
yuvarlak birleşim geometrisi üretiliyor, 1,2 piksellik bir çizgide gözle
ayırt edilemeyen bir fark için. Kaldırıldı. (Aynı turda 0.4.0 planında
şüpheli olarak duran `vector-effect: non-scaling-stroke` da denendi;
ölçüm 6 ms fark gösterdi, yani etkisiz — o madde kapandı.)

**İkincisi budamanın çalışmaması.** Sınır ağı ülke başına *tek* bir yoldu:
Rusya'nın 153 zincirlik dış çeperi, ekranda yüzde onu görünse bile
bütünüyle konturlanıyordu. Zincirler artık kaba bir ızgarada kovalara
dağıtılıyor (40 svg birimlik hücreler, toplam 260 kova) ve ekran dışında
kalan kovalar eleniyor. Bu, yalnız yeni ülkelere değil Kanada'nın 5957
noktalık çeperine de yarıyor.

İkisi birlikte, %83 daha fazla geometriye rağmen:

| durum | 0.6.1 | 0.7.0 |
|---|---|---|
| dünya · ülke kipi | 878 ms | 647 ms |
| dünya · bölge kipi zorlanmış | 1951 ms | **1506 ms** |
| Rusya yakın · bölge zorlanmış | 1845 ms | **1503 ms** |
| Rusya yakın · varsayılan kip | 1608 ms | **1241 ms** |
| Moskova çevresi · varsayılan | 1455 ms | **967 ms** |
| Çin · varsayılan | 1153 ms | 1082 ms |

Yani Rusya'nın 83 öznesi ve Çin'in 31 eyaleti çizilirken bile harita,
bunları hiç çizmeyen 0.6.1'den hızlı. Sayfa 1442 KB'den 1931 KB'ye çıktı
(sıkıştırılmış 585 → 735 KB).

## v0.6.1 — 15 Ağustos 2026

**Ülke kartındaki boşluklar.** 0.6.0'da resmî dil bölümü kartın üç sütunlu
ızgarasına dördüncü öğe olarak girdi; ızgara ikinci satır açtı ve tek rozetlik
bir bölüm koca bir sütun kapladı. Resmî dil zaten ülkenin kimlik bilgisi —
aile ve yazı sistemi satırlarının olduğu ana sütuna, ince bir çizgiyle ayrılmış
olarak taşındı. Kart yeniden üç sütun.

Bunu düzeltirken **0.6.0'dan eski bir boşluk** da kapandı: eylem bağlantıları
("Türkiye'yi bölgelere ayır", "… konuşulan ülkeleri göster") ızgaranın birinci
sütununa sıkışıyor, dolayısıyla en uzun sütunun altını bekliyordu — Türkiye
kartında arada 205 piksel boşluk kalıyordu. Artık son satırda, bütün sütunları
kaplayacak şekilde yan yana duruyorlar. Türkiye kartı 840 pikselden 467'ye indi.

Bir de gereksiz bir kutu kalktı: resmî dili hukuken ilan edilmiş ve evin diliyle
uyuşan ülkelerde artık boş bir rozet satırı çizilmiyor.

## v0.6.0 — 15 Ağustos 2026

**İki yeni harita katmanı.** Harita bugüne kadar tek bir soruyu yanıtlıyordu:
burada evde hangi dil konuşuluyor? Artık üst çubuktaki **Katman** düğmesiyle
aynı ülkelere iki soru daha sorulabiliyor.

**Yazı** — o dil hangi alfabeyle yazılıyor? Aile haritasının söylemediği bir
şey söylüyor: Türkçe, Vietnamca ve Endonezce akraba değil ama üçü de Latin
yazıyor; Sırpça ile Hırvatça karşılıklı anlaşılacak kadar yakın ama biri Kiril
biri Latin. Dokuz gösterge girdisi: Latin (175 ülke), Arap (25), Kiril (10),
Doğu Asya (7), Güneydoğu Asya Brahmi'si (5), diğer alfabeler (5), Güney Asya
Brahmi'si (4), Ge'ez (2), diğer (1).

Yazı verisi elle yazılmadı: dilin kendi dilindeki adının harfleri Unicode
bloklarına göre sayılıyor. 155 dilin hepsi kendiliğinden kapsanıyor, elde
bakım gerektiren bir tablo kalmıyor; yalnız altı istisna elle duruyor.
**İki yazılı 13 dil** ayrıca işaretli — Sırpça, Pencapça, Kazakça, Kürtçe,
Özbekçe, Moğolca… Ülke kartında ikinci yazı ve nedeni yazıyor.

**Resmî dil** — devletin dili ile evin dili aynı mı? Afrika'nın yarısında
değil. Katman açılınca kıta değişiyor: batı ve orta Afrika Fransızcanın
kırmızısına, güney ve doğu İngilizcenin mavisine dönüyor. İngilizce **51**
ülkede resmî ama yalnız 36'sında evin dili; Fransızca 18'de resmî, 13'ünde
evin dili.

**Evin dili resmî dil listesinde hiç olmayan 23 ülke** haritada çapraz
taramayla işaretli: Nijerya (evde Pidgin, resmî İngilizce), Senegal (Volofça /
Fransızca), Sierra Leone (Krio / İngilizce), Güney Sudan (Cuba Arapçası /
İngilizce), Mauritius, Jamaika, Solomon Adaları ve diğerleri. Yeni Zelanda
ters yönde: İngilizce hiç resmî ilan edilmedi, hukuken resmî diller Maorice
(1987) ve Yeni Zelanda İşaret Dili (2006).

Resmî dil tablosu 234 ülkenin tamamını kapsıyor ve **yasal önceliğe** göre
sıralı — günlük kullanıma göre değil. İrlanda'da Anayasa İrlandacayı birinci
resmî dil sayar, günlük dil İngilizcedir; ikisi de listede, sıra anayasanınki.
Hukuken resmî dil ilan etmemiş 16 ülke ayrıca işaretli. 38 ülkede katmanın
anlattığı ayrıntı bir notla açıklanıyor.

**Dil sayısı 142'den 155'e çıktı.** Yalnız resmî dil olarak geçen 13 dil
tabloya eklendi: Peştuca, Afrikaanca, Belarusça, İrlandaca, Maorice,
Tamazight, Fiji Hintçesi, Çamorroca, Xhosa, Ndebele, Romanşça, Hiri Motu,
Latince. Bunların çoğu zaten `lang_mix.py` içinde bir satırdı ama dil
tablosunda karşılığı olmadığı için sessizce düşüyordu — artık konuşan
sayıları da hesaplanıyor. Peştuca tek başına ~90 milyon kişi.

**Görünüm ve bağlantı.** Katman seçimi bağlantıya giriyor (`#k=scr`,
`#k=off`), yani paylaşılan görünüm hangi katmandaysa öyle açılıyor. Ülke
kartında yazı sistemi ve resmî dil satırları her katmanda görünüyor; resmî
dil rozetine basınca o dilin resmî olduğu ülkeler süzülüyor. Telefonda
katman menüsü renk anahtarını da gösteriyor.

Ana dil katmanı **piksel piksel** 0.5.3 ile aynı; yeni katmanlar mevcut
renklerin üstüne biniyor, ikinci bir palet aramasına gerek kalmadı.

## v0.5.3 — 15 Ağustos 2026

**DMG artık gerçek bir Mac'te üretiliyor.** Arka plan resmini iki sürüm
boyunca yerleştiremedim: 0.5.1'de alias kaydını elle kurdum, olmadı; 0.5.2'de
kaydı `mac_alias`'ın Mac'te ürettiği biçime getirip resmi de düz PNG yaptım,
yine olmadı. İkisinde de pencere ölçüsü ve ikon yerleri tutuyordu — yani
`.DS_Store` okunuyordu — ama arka plan gelmiyordu.

Sebebi artık açık: Finder'ın arka planı bulmak için kullandığı alias kaydı
dosyanın gerçek CNID'sini ve birimin gerçek oluşturma tarihini taşıyor. İkisi
de ancak imaj bağlıyken, macOS'un kendi çağrılarıyla üretilebiliyor; Linux'ta
ikisi de uydurma oluyor ve Finder kaydı çözemiyor. Elle daha fazla denemenin
anlamı yok.

Bu yüzden yayımlanan disk imajı artık GitHub'ın **macos koşucusunda**
`dmgbuild` ile üretiliyor: pencereyi, ikon yerlerini ve arka planı macOS'un
kendi kodu yazıyor. İki kazanç daha var:

- İmaj ISO9660 değil **HFS+**. Böylece `bless --openfolder` işe yarıyor:
  imaj takılınca penceresi **kendiliğinden açılıyor**. Bu, ISO9660'ta
  yapılamayan tek şeydi.
- Retina temsili `tiffutil` ile ekleniyor — arka plan hem 1x hem 2x, ve
  bunu üreten Apple'ın kendi aracı.

Depodaki `make desktop` hâlâ Linux'ta çalışıyor ve bir DMG üretiyor; o imaj
süssüz (düz ISO9660). Yayımlanan sürüm Mac'te üretilen.

## v0.5.2 — 15 Ağustos 2026

**Arka plan resmi gerçek Mac'te gelmemişti.** 0.5.1'i denediğimizde pencere
ölçüsü ve ikon yerleri tuttu — yani `.DS_Store` okunuyordu — ama arka plan
siyah kaldı. Sorun, Finder'ın resmi bulmak için kullandığı alias kaydındaydı.
`mac_alias`'ın gerçek bir Mac'te ne yazdığına satır satır bakıp aynısını
kurdum: posix yolu birimin köküne göre ve **başında bölü işaretiyle**
(`/.background/bg.png` — önceki denemede bölü yoktu), carbon yolu kütüphanenin
kendi birleştirme biçiminde. Yanına bir de `pBBk` yer imi yazılıyor: modern
Finder arka planı oradan da okuyabiliyor, hangisi tutarsa.

İkinci şüpheliyi de ortadan kaldırdım: arka plan artık çok temsilli, JPEG
sıkıştırmalı TIFF değil, **düz PNG**. Retina'da bir tık yumuşak duruyor ama
çözülemeyecek bir yanı kalmadı. Netliği, resmin geldiği doğrulandıktan sonra
geri getirmek kolay.

**OKU-BENI.txt DMG'den çıktı.** Pencerede üçüncü bir simge olarak sırıtıyordu
(ve "3 items" diye sayılıyordu). Metin uygulamanın içine taşındı:
`Dunya Dilleri Atlasi.app/Contents/Resources/OKU-BENI.txt`. Kurulum ve ilk
açılış notları ayrıca Releases sayfasında ve README'de duruyor.

**Disk imajı istemeyenler için .zip.** Uygulama zaten `.zip` olarak da
paketleniyordu ama yayımlanmıyordu; artık Releases'te. Açıp uygulamayı
Applications'a sürüklemek yeterli — hiç bağlama adımı yok. İmaj takılınca
penceresinin kendiliğinden açılmasını sağlayamıyorum (o bayrak HFS+ birim
başlığında, bizim imaj ISO9660 ve Linux'ta HFS+ üretecek araç yok; tek aday
olan `machfs` yalnızca Catalina'nın artık bağlamadığı eski HFS'i yazıyor),
bu yüzden bağlama adımından rahatsız olana verilecek gerçek cevap bu.

## v0.5.1 — 15 Ağustos 2026

**DMG artık düzgün bir kurulum penceresi açıyor.** Şimdiye kadar disk imajı
süssüz açılıyordu: ne arka plan vardı, ne ikonların bir yeri. Kullanıcı .app'i
kendisi bulup Applications klasörüne sürüklemek zorundaydı.

macOS'ta bir disk imajının nasıl göründüğü kökteki `.DS_Store` dosyasında
yazılı: pencerenin boyu, görünüm kipi, arka plan resmi ve her ikonun
koordinatı. Normalde bu dosya bir Mac'te Finder'a yazdırılır; Mac olmadığı için
`desktop/dmg_window.py` doğrudan üretiyor. Pencere 768×512, kenar çubuğu ve
araç çubuğu kapalı, uygulama solda, Applications sağda — ikisi de arka plandaki
kesikli çerçevelerin tam ortasında.

Arka plan resmi 1x ve 2x olarak tek TIFF'te; Retina ekranda bulanık görünmesin
diye. JPEG sıkıştırmayla 6,3 MB yerine 1,7 MB.

Bağlanan birim `.VolumeIcon.icns` ile uygulamanın simgesini taşıyor: Finder
kenar çubuğunda ve masaüstünde aranacak bir şey olmaktan çıkıyor.

**Uygulama simgesinde iki hata.** `make_icon.py` `.icns` yazarken parça
uzunluğuna 8 baytlık başlığı katmıyordu; dosya ikinci parçadan sonra
ayrıştırılamıyordu (sekiz boyuttan yalnızca ilki okunabiliyordu). Ayrıca simge
hâlâ 0.3.0 öncesinin soluk paletiyle çiziliyordu — uygulamanın kendi renklerine
geçirildi.

**Yapamadığım şey:** imaj takıldığında penceresinin kendiliğinden açılması.
O ayar HFS+ birim başlığında duruyor, bizim imaj ise ISO9660 ve Linux'ta HFS+
üretecek araç yok. Finder .dmg'ye çift tıklandığında birimi genelde kendisi
açıyor; açmadığı durumda zorlanamıyor.

## v0.5.0 — 15 Ağustos 2026

**Her görünümün artık bir bağlantısı var.** Şimdiye kadar haritada kurduğunuz
hiçbir şey paylaşılamıyordu: bir dili süzüp Anadolu'ya yaklaşsanız bile
karşınızdakine "sen de aynısını yap" demekten başka yol yoktu. Artık ne
gösterildiği adres çubuğunda duruyor —

```
#l=en&p=pct&d=on&f=l.tr&v=489,208,422
```

— arayüz dili, boyama ölçütü (aile / yoğunluk / kişi), ayrıntı düzeyi (ülke /
bölge), süzgeç, seçili ülke ya da il, tablo görünümü ve görüş kutusu. Araç
çubuğuna **Bağlantı** düğmesi eklendi: mevcut görünümün adresini panoya
kopyalıyor. Biçim iki arayüzde de aynı, yani masaüstünde üretilen bir bağlantı
telefon sürümünde de açılıyor.

İki karar bilinçli:

- **Tema bağlantıda yok.** Açık/koyu okuyanın kendi tercihi; linkle
  dayatılmamalı. Dil ise içeriğin bir parçası olduğu için taşınıyor ve kayıtlı
  tercihi eziyor.
- **Yazma geciktiriliyor.** Kaydırırken her karede `history.replaceState`
  çağırmak hem pahalı hem de Safari'nin oran sınırına takılıp hata veriyor;
  hareket durduktan 400 ms sonra bir kez yazılıyor.

Bozuk ya da uydurma bir bağlantı sayfayı kırmıyor: tanınmayan her alan sessizce
yok sayılıyor ve varsayılan görünüm açılıyor.

**Tarayıcı sürümü kurulabilir ve çevrimdışı hâle geldi.** `docs/` kopyalarına
manifest, hizmet çalışanı ve ikon eklendi; Chrome'da "Yükle", iOS'ta "Ana
ekrana ekle" dediğinizde adres çubuğu olmayan bir uygulama gibi açılıyor ve ağ
tamamen kapalıyken de çalışıyor (ölçtüm: sunucu kapalıyken sayfa açılıyor ve
tek istek gitmiyor). Masaüstü ve telefon arayüzleri ayrı manifest kullanıyor,
yoksa telefondan kurulan uygulama masaüstü sayfasını açardı.

Bu yalnızca yayımlanan siteyi ilgilendiriyor: paketlenen sürümler
(`dunya-dilleri.html`, masaüstü uygulaması, APK) dokunulmadan kalıyor — onlar
zaten çevrimdışı ve `file://` üzerinden hizmet çalışanı kaydı anlamsız.

**Sürekli tümleştirme eklendi.** Her itmede ve her PR'da: veri ve sayfalar
sıfırdan derleniyor, **yayımlanan kopyanın şablonlarla uyumlu olduğu**
doğrulanıyor ve iki arayüz Playwright'la denetleniyor. Bu oturumda elle
yakaladığım regresyonların çoğunu son adım yakalardı.

**`build_subs.py` artık kaynak dosyayı gerçekten indiriyor.** README uzun
süredir "ilk çalıştırmada 40 MB'lık Natural Earth dosyasını indirir" diyordu
ama kodda indirme yoktu; dosya elle indirilmişti ve temiz bir kopyada `make`
çalışmıyordu. İndirme sessizce yarıda kesilebildiği için (ilk denemede 40 MB
yerine 35 MB gelip JSON ortasından koptu) hem uzunluk hem de ayrıştırma
doğrulanıyor, tutmazsa yeniden deneniyor.

## v0.4.0 — 10 Ağustos 2026

**Kaydırırken kasma: sebebi bulundu ve ölçüldü.** Bu sorun turlardır tahminle
kovalanıyordu — compositor dönüşümü denendi (yanlıştı, kenarda boşluk
bırakıyordu), canvas düşünüldü (ölçüldü, daha yavaş çıktı), görüş alanı budaması
eklendi (doğruydu ama tek başına yetmedi). Bu kez tahmin edilmedi: Chrome'un iz
kayıtlarından, sabit bir 2 saniyelik kaydırma boyunca harcanan `RasterTask`
süresi ölçüldü. Her tekrar sayfayı baştan yükleyip aynı görüş kutusuna geliyor,
yoksa kaydırmanın bıraktığı yer bir sonraki ölçümü %25 kaydırıyor.

Sonuç net: **zamanın %70–80'i kontur çizmekte.** Dolgular, kreollerin tarama
desenleri, süslemeler ve paralel/meridyen ağı ölçülebilir bir yük getirmiyor —
hepsini düz renge çevirmek hiçbir şeyi değiştirmedi. Konturların hepsini
kapatmak ise dünya görünümünde 2 535 ms'yi 451 ms'ye indiriyor.

Konturun maliyeti iki şeye bağlı çıktı: boyadığı piksel sayısı (kalınlığı
1,2'den 0,5'e düşürmek maliyeti üçte ikisine indiriyor) ve nokta sayısı (20 547
noktayı 7 715'e indirmek %58 kazandırıyor). Buradan üç düzeltme çıktı:

- **Uzakta kaba geometri.** Dünya görünümünde bir harita birimi 0,74 piksel;
  ülke sınırlarının noktalarının çoğu piksel altı ayrıntı. Yakınlık 1,0
  piksel/birimin altındayken sadeleştirilmiş yol (20 547 → 10 417 nokta),
  üstündeyken tam yol kullanılıyor; arada histerezis var. Kaba sürüm açılıştan
  hemen sonra tarayıcıda bir kez hesaplanıyor — **veri dosyasına bir bayt bile
  eklemiyor.**
- **Jest sırasında kenar yumuşatma kapalı.** Telefon arayüzünde zaten vardı,
  masaüstünde yoktu. Hareket hâlindeki haritada fark görünmüyor; ölçümde tek
  başına %20–29 kazandırıyor.
- **Aynı çizgi bir kez konturlanıyor.** Bölge kipinde ülkenin dış çeperi
  eskiden şöyle elde ediliyordu: *tüm* il yolları konturlanıyor, sonra üstleri
  il dolgularıyla örtülüyordu. Yani her iç sınır iki kez çizilip saklanıyordu —
  21 628 noktalık kontur, yalnızca kenarda görünen ince bir çizgi için.
  `build_subs.py` zaten kenarları sayıyordu; artık bir kez geçen kenarları da
  ayrı bir ağ olarak veriyor (`outer`, 12 173 nokta) ve zemin yalnızca dolgu.
  Ayrıca bölge kipinde alt bölgeli ülkelerin ülke konturu çizilmiyor: aynı
  sınırı yeni ağ zaten çiziyor.

Ölçülen sonuç (1440×900, 2 sn kaydırma, rasterizasyon süresi):

| görünüm | eski | yeni |
|---|---|---|
| dünya (ülke kipi) | 2 535 ms | **1 234 ms** (−51%) |
| bölge kipi, 3,6 px/birim | 2 252 ms | **1 539 ms** (−32%) |
| bölge kipi, 8 px/birim | 1 404 ms | **1 212 ms** (−14%) |

**Denenip elenenler de var.** TopoJSON yayları zaten paylaşımlı olduğu için
ülke sınırlarını tekilleştirmek cazip görünüyordu; sayınca kazancın yalnızca
%20 geometri olduğu çıktı (yayların 1 841'inin 1 482'si tek ülkede geçiyor,
yani kıyı — zaten bir kez çiziliyor) ve ölçünce fark %2'de kaldı. Konturu
dolgulu yoldan ayırıp dolgusuz bir ağa taşımak da hiçbir şey kazandırmadı.
İkisi de yapılmadı.

**Yan kazanç: uluslararası sınır artık il sınırından ayırt ediliyor.** 0.3.1'de
bunun düzeltildiği yazılmıştı ama iş yarım kalmıştı — ABD–Kanada sınırı hâlâ
eyalet çizgisiyle aynı görünüyordu. Yeni dış çeper ağı bunu gerçekten çözüyor.

**Budama listesi hatası.** Görüş alanı dışındaki yolları eleyen liste, geometri
düzeyi değişince yeniden kuruluyor. `getBBox` gizli bir öğe için 0×0 döndüğü
için, o sırada ekran dışında olan yollar listeden düşüp bir daha geri
gelmiyordu (dünya görünümüne dönünce 234 ülkenin 19'u kayıp). Liste kurulmadan
önce gizlemeler kaldırılıyor artık.

**Harita klavyeyle geziliyor.** `#map` odaklanabilir oldu; ok tuşları
kaydırıyor (Shift ile büyük adım), `+`/`−` yakınlaştırıyor, `0` dünyaya
döndürüyor. Fare olmadan haritada yakınlaşmanın yolu yoktu.

Telefon arayüzünde küçük ülkelerin görünmez dokunma hedefleri de budama
listesine eklendi.

## v0.3.3 — 7 Ağustos 2026

**Fare tekerleği yakınlaştırmıyordu.** Tekerlek olayı `deltaMode === 0` ile
geliyor ve o dal doğrudan kaydırmaya gidiyordu — yakınlaştırma yalnızca satır
kipinde (Firefox/Windows) çalışıyormuş. Artık jest başına bir kez karar
veriliyor: seyrek, büyük ve tam sayı delta + yatay bileşen yok ise fare
tekerleği (yakınlaştırır), aksi hâlde dokunmatik yüzey (kaydırır). Karar jest
boyunca korunuyor, momentum evresindeki büyük deltalar kipi ortada değiştirmesin
diye. Kıstırma (ctrl + tekerlek) eskisi gibi.

**Görüş alanı dışındaki yollar artık çizilmiyor.** Sınırlayıcı kutular bir kez
hesaplanıyor, her karede yalnızca kutu kesişimi bakılıyor. Ölçtüm: 4 kat
yakınlıkta 616 yolun **582'si** (%94) çizim dışı kalıyor, 17 katta neredeyse
hepsi. Masaüstünde fps'i değiştirmiyor (zaten 60'a dayalı), kazanç dolgu hızına
takılan cihazlarda.

**Yayımlanan sayfanın `<head>`'i eksikti.** `docs/index.html`'e ham şablon
çıktısı kopyalanıyordu: `<!doctype>`, `<meta charset>`, `lang` ve viewport
meta'sı yoktu. GitHub Pages charset'i HTTP başlığında gönderdiği için sorun
görünmüyordu, ama charset göndermeyen bir sunucudan servis edilince Türkçe
karakterler bozulup sayfa çöküyordu (bunu ölçüm yaparken yakaladım) ve telefon
tarayıcısında viewport meta'sı olmadığı için ölçeklenmiyordu. Üç çıktı da artık
aynı tam belge.

## v0.3.2 — 7 Ağustos 2026

**Bir yere tıklayınca çıkan kalın çizgi düzeltildi.** 0.3.1'de iki hata birden
yaptım:

- İl sınırlarını ayrı bir katmana taşırken `.sub` kuralını `stroke: none` ile
  değiştirdim ve **`vector-effect: non-scaling-stroke`'u da düşürdüm**. Bu özellik
  olmadan seçim çizgisinin kalınlığı CSS pikseliyle değil harita birimiyle
  ölçülüyor: yakınlaşınca 2 birimlik çizgi ekranda onlarca piksele çıkıp seçili
  bölgeyi beyaz bir lekeye çeviriyordu. Özellik geri kondu; ölçtüm, çizgi artık
  her yakınlıkta 2 piksel.
- Seçim çizgisini kimse istemeden kalınlaştırmıştım (mobilde 2 → 2,6; masaüstünde
  1,6 → 2,4 ve imleç vurgusunda 1,2 → 1,8). Hepsi eski değerine döndü.

Sınır hiyerarşisinde bir değişiklik yok: ülke sınırı düz koyu, il sınırı koyu
kılıf üstünde beyaz çekirdek.

## v0.3.1 — 7 Ağustos 2026

**Sınır çizgileri okunur hâle geldi.** İl/eyalet sınırı %34 saydam beyaz bir
kıl çizgiydi; parlak dolguların üstünde görünmüyordu. Daha kötüsü, ülke sınırı
ile il sınırı ayırt edilemiyordu: Belçika'nın kuzeyi Hollanda'ya, güneyi
Fransa'ya bağlıymış gibi duruyordu.

Kökeninde bir katman hatası vardı. Ülke konturu diye çizilen şey, illerin
yollarının arka arkaya eklenmiş hâlinin konturuydu — yani ülke sınırını değil
**her il sınırını** çiziyordu, üstelik iller onun üstüne çizildiği için
ABD–Kanada sınırı da eyalet çizgisinden farksız kalıyordu. Kıyılar da bu yüzden
beyaz çerçeveli görünüyordu.

`build_subs.py` artık gerçek iç sınırları ayıklıyor: iki ilde birden geçen
kenarlar iç sınır, bir kez geçenler ülkenin çeperi. Noktalar zaten ızgaraya
oturtulduğu için kenarlar birebir eşleşiyor. Sonuçta:

- **ülke sınırı** — düz koyu çizgi,
- **il/eyalet sınırı** — aynı koyu kılıfın üstünde beyaz çekirdek,
- **kıyı** — temiz, çerçevesiz.

Anlam iki temada da sabit: koyu çizgi her zaman ülke. Ayrıca masaüstünde elle
koyu tema seçildiğinde `--sub-line` tanımsız kalıyordu, açık temanın koyu çizgi
değeri kullanılıyordu; o da düzeldi.

## v0.3.0 — 7 Ağustos 2026

**Renkler canlandı.** Palet aramasında kromayı 0,20'de sınırlamıştım; bu benim
"editoryal görünüm" tercihimdi, ayrım ölçütünün gereği değildi — tersine
doygunluk ayrımı artırıyor. İki şey değişti:

- Arama artık **iki kademeli**: önce ayrım eşiği tutsun, tutuyorsa doygunluğu
  maksimize etsin. Eskiden yalnızca en kötü çift büyütülüyordu, eşiği çoktan
  geçmiş renkler gereksiz yere soluk kalıyordu. Ortalama kroma 0,15 → 0,20.
- **Aydınlık bandı** genişletildi. Asıl darboğaz kroma değil bandmış: L ≤ 0,665
  içinde sRGB gamut'u canlı turuncu ve yeşil vermiyor, kahve ve zeytin veriyor.
  Koyu temada band 0,56–0,76'ya çıktı.

Sonuç ölçülebilir olarak da daha iyi: koyu temada en kötü çift ΔE 8,2 → **9,0**
(renk körlüğü), 15,3 → **17,4** (normal görüş), ve yüzeye karşı kontrast artık
uyarı vermeden geçiyor. Açık temada 11,2 → **9,1** / 20,6 → **17,3**; ikisi de
eşiğin üstünde.

> Not: koyu temada aydınlık bandı, dataviz kılavuzunun ince işaretler için
> önerdiği 0,48–0,67 aralığının üstüne çıkıyor. Bilinçli bir sapma: burada ince
> çizgiler değil, neredeyse siyah bir okyanus üstünde büyük dolgu alanları var;
> dar bantta sekiz canlı renk ayrım eşiğini tutturamıyordu (0,915). Güvenlikle
> ilgili denetimler — renk körlüğü ayrımı, normal görüş tabanı, kontrast —
> hepsi geçiyor.

## v0.2.3 — 7 Ağustos 2026

**Otomatik ülke/bölge geçişi düzeltildi.** Eşik "haritanın kaçta kaçını
görüyorsun" diye yazılmıştı (`W/1.5`), ama bu ekran oranını hesaba katmıyor.
Telefonda en geniş görünüm zaten haritanın çok küçük bir kesri olduğu için
eşiğin altına hiç çıkamıyordu: Android'de **en uzakta bile bölgeler açıktı**,
ilk sürümden beri. Masaüstünde ise 1,5 katlık bir yakınlıkta açılıyordu, yani
çok erken.

Ölçüt artık ekranın kesri değil, **bir harita biriminin kaç piksel ettiği**:
2,5 px/birim'de bölgeler açılıyor, 2,0'ın altına inince kapanıyor (histerezis,
eşiğin başında titremesin diye). Bu ölçü cihazdan bağımsız olduğu için telefonda
ve masaüstünde bölgeler artık aynı *görünür* ölçekte beliriyor — kabaca
Türkiye'nin ekranda ~170 piksel geldiği yakınlık. Masaüstünde eski eşiğin iki
katından fazla geç. Elle **Ülke / Bölge** seçimi her zaman bunu ezer.

## v0.2.2 — 7 Ağustos 2026

**Katman menüsü yarım açılıyordu.** Menü araç sütununun üstüne konumlanıyor,
araç sütunu da panele bağlıydı; panel yukarıdayken menü ekranın 169 piksel
üstünden taşıyor ve yalnızca alt yarısı görünüyordu. Artık menü açılınca panel
en alt durağa iniyor, menü de tam sığacağı yerde kendi animasyonuyla açılıyor.
Sığmayan ekranlarda yüksekliği görünür alana göre kısılıyor.

**Araç sütunu ekrandan kırpılıyordu.** Aynı sebep: panel tam açıkken sütun üst
çubuğun altına giriyordu. Artık üst çubuğun altına inmiyor, panelle birlikte
yumuşak kayıyor (sürüklerken de anlık takip ediyor) ve yer kalmadığında
görünmez oluyor.

**Buzlu cam panele geri döndü.** 0.2.0'da tamamen kaldırmıştım; doğrusu ikisi
arasında bir yerdeydi. Panel haritanın üstünde yüzerken (en alt durak) cam,
yukarı çekilince — metin yoğunlaştığı ve okunurluk öne geçtiği için — opak.
Pahalı olan durum "geniş bulanık alan + hareket eden harita"ydı, o hiç oluşmuyor;
değişim de harita sürüklenirken değil, paneli çekerken ve onun animasyonuyla
birlikte oluyor. 0.2.0 öncesindeki ani opaklık sıçraması geri gelmiyor.

## v0.2.1 — 7 Ağustos 2026

**Haritayı sürüklerken kayma düzeltildi.** 0.2.0'da jest boyunca `viewBox`
yazmayı bırakıp katmanı CSS dönüşümüyle kaydırmaya başlamıştım. Hızlıydı ama
yanlıştı: compositor yalnızca zaten çizilmiş pikselleri taşıyabildiği için
masaüstünde harita kartının dışına taşıyor (ölçtüm: 219 piksel), kaydırılan
yönde de içerik olmayan boş alan kalıyordu; parmak/fare kalkınca yerine
oturuyordu. Mobilde de aynısı vardı, kenarda 140 piksel boşluk bırakıyordu.

Bu numara kaydırma için doğru değil, kaldırıldı. Artık her karede gerçek
`viewBox` yazılıyor — ama `requestAnimationFrame` ile kareye bir kez, yani fare
bir karede kaç kez kıpırdarsa kıpırdasın tek çizim yapılıyor (masaüstünde bu
eskiden yoktu). 0.2.0'ın akıcılık kazancının büyük kısmı zaten panelin ve
menünün camdan opak yüzeye geçmesinden geliyordu, o duruyor.

## v0.2.0 — 7 Ağustos 2026

**Dokuz renkli lejant.** Gri "diğer aileler" yığını 47 dilden 11'e indi: Türk
dilleri ve Doğu-Güney Asya dilleri kendi renklerini aldı. Palet elle seçilmedi —
sekiz ton OKLCH uzayında arandı ve renk körlüğü benzetimiyle (Machado 2009)
doğrulandı; yalnızca komşular değil bütün çiftler ayrılıyor. Kreol diller kendi
rengi yerine kaynak dilin renginde, çapraz taramayla çiziliyor.

**Etiketler artık ülkenin üstünde.** Ad konumu merkez noktası yerine erişilmezlik
kutbundan hesaplanıyor; köşe ortalaması içbükey kıyılarda denize düşüyordu
(Norveç'in adı denizde, Hırvatistan'ınki Bosna'da). 234 çapanın 228'i kesin
olarak ülke içinde. Etiket ve nokta boyutları da CSS pikseline sabitlendi —
telefonda 3 piksellik yazılar bu yüzden çıkıyordu.

**Akıcılık.** Jest sırasında her karede `viewBox` yazmak 550 yolu yeniden
rasterize ettiriyordu. Artık hazır katman CSS dönüşümüyle kaydırılıp
ölçekleniyor, gerçek `viewBox` parmak kalkınca bir kez yazılıyor. Mobil panel ve
menü de cam olmaktan çıkıp opak yüzeye geçti: hem hareket sırasında opaklık
sıçraması bitti hem de en pahalı iş ortadan kalktı.

**Kıstırma düzeldi.** İki parmak değince harita bir "tık" sıçrayıp sonra
yakınlaşıyordu; görüş kutusu jestin başındaki orta noktaya ortalanıyordu. Artık
parmakların altındaki nokta yerinde kalıyor, iki parmakla kaydırma da çalışıyor.
Aynı hata masaüstünde de vardı, o da düzeldi.

**Yakınlaşma 22x'ten 160x'e.** Ayrıca küçük ülkelere 22 piksellik görünmez
dokunma hedefi eklendi — Singapur, Malta, Bahreyn artık ilk denemede seçiliyor.
Seçilen yer üst çubuğun altında kalmıyor.

**Açık tema Android'de tamamen açık.** Sayfa `color-scheme: light` bildirdiği
için WebView kendi algoritmik karartmasını uyguluyor, panel ve harita çevresi
koyu kalıyordu. `light dark` bildirildi.

**Masaüstü başlığı.** İstatistik satırı `<dt>/<dd>` üretiyordu ama CSS başka bir
yapı arıyordu; sayılar ve etiketler kayıyordu. Başlık da sağ sütunla aynı
hizadan başlıyor.

**Depo iki dilde.** Varsayılan README İngilizce, Türkçesi `README.tr.md`;
veri belgesi de öyle.

**Paket sürümleri artık etiketle aynı.** `.app`, `.exe` ve APK'nın içindeki
numara 1.0'da kalmıştı; üçü de artık depo kökündeki `VERSION` dosyasından
besleniyor.

> Bu sürüm kısa süre `v0.1.4` etiketiyle yayımlandı; değişikliğin kapsamı
> yama numarasına sığmadığı için `v0.2.0` olarak yeniden yayımlandı.

## v0.1.3 — 6 Ağustos 2026

**İngilizce arayüz.** Başlıktaki (mobilde görünüm menüsündeki) düğmeyle Türkçe ve
İngilizce arasında geçiş yapılır. Yalnızca menüler değil; 142 dilin adı, 44 dil
ailesi etiketi, dağılım satırlarındaki 352 dil adı, 137 ülke notu, kıta adları ve
sayı biçimi de çevrilir (1,2 milyar ↔ 1.2 billion). Seçim tarayıcıda saklanır,
ilk açılışta sistem diline bakılır.

**Tema seçici.** Otomatik (sistemi izler) davranışın üstüne elle **Açık** ve
**Koyu** seçenekleri eklendi. Üç durum da kalıcı.

**Mobil panel iyileştirmeleri.** Alttan çekilen panelin tutamağı büyütüldü:
dokunma alanı 44 px yüksekliğe çıktı, çizgi 44×6 px oldu ve sürüklerken 52 px'e
genişleyip soluklaşıyor — Apple'ın kendi uygulamalarındaki geri bildirimin aynısı.
Panel içeriği kaydırıldığında başlığın altında ince bir ayraç beliriyor.

Paketler: APK 433 KB · DMG 6,8 MB · EXE 4,1 MB.

## v0.1.2 — 6 Ağustos 2026

İlk yayımlanan sürüm.

- 234 ülke ve bağımlı bölge, 142 dil, 1.100'den fazla ülke × dil satırı.
- Dile göre süzme: çoğunluk olduğu ülkeler koyu, azınlık olarak konuşulduğu
  ülkeler soluk. Türkçe 26 ülkede görünüyor.
- Konuşan sayıları; ana dil ve ikinci dil ayrı ayrı.
- Yoğunluk (ısı haritası) modu: nüfustaki paya veya kişi sayısına göre renk.
- 12 ülkede eyalet / il / kanton düzeyi — 313 bölge. Uzaktayken ülke, yaklaşınca
  bölge sınırları (Paradox oyunlarındaki gibi), ya da elle sabitlenebilir.
- Masaüstü uygulamaları işletim sisteminin tarayıcı motoruyla kendi penceresinde
  açılır: macOS'ta WKWebView, Windows'ta WebView2.
- Telefon için ayrı yazılmış arayüz: tam ekran harita, cam katmanlar, üç duraklı
  alt panel, dokunmatik jestler.
- Tamamen çevrimdışı; ağ isteği ve izin yok.
