#!/usr/bin/env python3
"""Ülke -> çoğunluk dili veri seti; map_paths.json ile birleştirip data.json üretir."""
import json, sys, unicodedata
from collections import Counter
from lang_mix import MIX, L2
from population import POP
from diaspora import DIASPORA
from layers import (SCRIPTS, SCRIPT_GROUPS, SCRIPT_FIX, SCRIPT2,
                    OFFICIAL_ONLY, OFFICIAL, DE_FACTO, OFF_NOTE)
import i18n
import pathlib
# Kaynaklar src/ altında, üretilen ara dosyalar ve çıktılar depo kökünde.
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent

# ---------------------------------------------------------------- diller
# slug: (Türkçe ad, kendi dilindeki ad, kol/aile etiketi, renk grubu)
R, G, I, A, N, U, O = "rom", "ger", "ine", "afa", "nkg", "aus", "oth"
# 2026-08: gri "diğer" yığını 47 dilden 11'e indi. Türk dilleri ve Doğu-Güney
# Asya kendi renklerini aldı; kreoller kaynak dilin rengini tarama dokusuyla
# taşıyor (dokuz. renk koyu modda ayrım eşiğini geçmiyordu — palfit.mjs).
T, S = "trk", "asi"
# Kreoller kendi rengini almıyor: kaynak (sözcük dağarcığını verdiği) dilin
# rengiyle çiziliyor, üstüne tarama dokusu geliyor. Böylece palet sekiz
# doğrulanmış renkte kalıyor ve renk "hangi dilden türemiş"i de söylüyor.
LEXIFIER = {
    "Kreol · İngilizce temelli": G,
    "Kreol · Fransızca temelli": R,
    "Kreol · Portekizce temelli": R,
    "Kreol · İber temelli": R,
    "Hint-Aryan temelli kreol": I,
}

# Hiçbir ülkede çoğunluk olmayan, ama bir eyalet/il/bölgede çoğunluk olan
# diller. Ülke haritasında yer almazlar; bölge katmanında ve süzgeçte varlar.
REGIONAL = {
    # --- 0.24.0'da eklendi: denetim, 20 milyondan büyük 45 ülkede beş ya da
    # daha az dil kayıtlı olduğunu gösterdi. Bu diller "eksik" değildi,
    # hiç girilmemişti; girilmeyince de nüfusun bir bölümü hiçbir dile
    # atanmadan kalıyordu (toplam 377 milyon kişi).
    # Endonezya — BPS 2010 nüfus sayımı, evde günlük konuşulan dil
    "min":  ("Minangkabau", "Baso Minangkabau", "Avustronezya · Malayo-Polinezya", U),
    "bug":  ("Bugis", "Basa Ugi", "Avustronezya · Malayo-Polinezya", U),
    "bjn":  ("Banjar", "Bahasa Banjar", "Avustronezya · Malayo-Polinezya", U),
    "ban":  ("Bali dili", "Basa Bali", "Avustronezya · Malayo-Polinezya", U),
    "bew":  ("Betawi", "Bahasa Betawi", "Avustronezya · Malayo-Polinezya", U),
    "ace":  ("Açece", "Bahsa Acèh", "Avustronezya · Malayo-Polinezya", U),
    "sas":  ("Sasak", "Base Sasak", "Avustronezya · Malayo-Polinezya", U),
    "btk":  ("Batak dilleri", "Hata Batak", "Avustronezya · Malayo-Polinezya", U),
    "mak":  ("Makassar", "Basa Mangkasara", "Avustronezya · Malayo-Polinezya", U),
    # Filipinler — PSA 2020 nüfus ve konut sayımı, evde konuşulan dil
    "bik":  ("Bikol", "Bikol", "Avustronezya · Malayo-Polinezya", U),
    "war":  ("Waray", "Winaray", "Avustronezya · Malayo-Polinezya", U),
    "pam":  ("Kapampangan", "Kapampangan", "Avustronezya · Malayo-Polinezya", U),
    "pag":  ("Pangasinan", "Salitan Pangasinan", "Avustronezya · Malayo-Polinezya", U),
    "mdh":  ("Maguindanao", "Basa Magindanawn", "Avustronezya · Malayo-Polinezya", U),
    "mrw":  ("Maranao", "Basa Mëranaw", "Avustronezya · Malayo-Polinezya", U),
    "tsg":  ("Tausug", "Bahasa Sug", "Avustronezya · Malayo-Polinezya", U),
    # Etiyopya — 2007 nüfus sayımı, ana dil
    "sid":  ("Sidamo", "Sidaamu Afoo", "Afro-Asyatik · Kuşi", A),
    "wal":  ("Wolaytta", "Wolaittatto", "Afro-Asyatik · Omo", A),
    "gru":  ("Gurage", "ጉራጌ", "Afro-Asyatik · Sami", A),
    "aa":   ("Afarca", "Qafár af", "Afro-Asyatik · Kuşi", A),
    "hdy":  ("Hadiyya", "Hadiyyisa", "Afro-Asyatik · Kuşi", A),
    "gmv":  ("Gamo", "Gamo", "Afro-Asyatik · Omo", A),
    # İran — 1991 sayımı ve sonraki tahminler
    "glk":  ("Gilekçe", "گیلکی", "Hint-Avrupa · Hint-İran", I),
    "mzn":  ("Mazenderanca", "مازرونی", "Hint-Avrupa · Hint-İran", I),
    "bal":  ("Beluçça", "بلوچی", "Hint-Avrupa · Hint-İran", I),
    "qxq":  ("Kaşkayca", "قاشقایی", "Türk dilleri", T),
    # Uganda — 2014 sayımı ve bölgesel tahminler
    "ach":  ("Açoli", "Leb Acoli", "Nil-Sahra dilleri", O),
    "lgg":  ("Lugbara", "Lugbarati", "Nil-Sahra dilleri", O),
    "nyo":  ("Nyoro", "Runyoro", "Nijer-Kongo · Bantu", N),
    "xog":  ("Soga", "Lusoga", "Nijer-Kongo · Bantu", N),
    "cgg":  ("Kiga", "Rukiga", "Nijer-Kongo · Bantu", N),
    "myx":  ("Masaba", "Lumasaba", "Nijer-Kongo · Bantu", N),
    # Çin
    "cjy":  ("Jin Çincesi", "晉語", "Çin-Tibet dilleri", S),
    "ii":   ("Yi", "ꆈꌠꉙ", "Çin-Tibet dilleri", S),
    "ku":   ("Kürtçe", "Kurdî", "Hint-Avrupa · Hint-İran", I),
    "ta":   ("Tamilce", "தமிழ்", "Dravit dilleri", S),
    "te":   ("Telugu", "తెలుగు", "Dravit dilleri", S),
    "kn":   ("Kannada", "ಕನ್ನಡ", "Dravit dilleri", S),
    "ml":   ("Malayalam", "മലയാളം", "Dravit dilleri", S),
    "mr":   ("Marathi", "मराठी", "Hint-Avrupa · Hint-Aryan", I),
    "gu":   ("Gucaratça", "ગુજરાતી", "Hint-Avrupa · Hint-Aryan", I),
    "pa":   ("Pencapça", "ਪੰਜਾਬੀ", "Hint-Avrupa · Hint-Aryan", I),
    "or":   ("Oriya", "ଓଡ଼ିଆ", "Hint-Avrupa · Hint-Aryan", I),
    "as":   ("Assamca", "অসমীয়া", "Hint-Avrupa · Hint-Aryan", I),
    "ks":   ("Keşmirce", "کٲشُر", "Hint-Avrupa · Dard", I),
    "kok":  ("Konkani", "कोंकणी", "Hint-Avrupa · Hint-Aryan", I),
    "mni":  ("Meitei", "ꯃꯤꯇꯩꯂꯣꯟ", "Çin-Tibet dilleri", S),
    "lus":  ("Mizo", "Mizo ṭawng", "Çin-Tibet dilleri", S),
    "kha":  ("Kasi", "Khasi", "Avustroasyatik diller", S),
    "nag":  ("Nagamese", "Nagamese", "Hint-Aryan temelli kreol", I),
    "iu":   ("İnuktitut", "ᐃᓄᒃᑎᑐᑦ", "Eskimo-Aleut dilleri", O),
    "eu":   ("Baskça", "Euskara", "İzole dil", O),
    "gl":   ("Galiçyaca", "Galego", "Hint-Avrupa · Roman", R),
    "qu":   ("Keçuva", "Runa Simi", "Keçuva dilleri", O),
    "ay":   ("Aymara", "Aymar aru", "Aymara dilleri", O),
    # --- 0.7.0: Rusya'nın cumhuriyet dilleri
    "tt":   ("Tatarca", "Татар теле", "Türk dilleri", T),
    "ba":   ("Başkurtça", "Башҡорт теле", "Türk dilleri", T),
    "cv":   ("Çuvaşça", "Чӑвашла", "Türk dilleri", T),
    "sah":  ("Sahaca", "Саха тыла", "Türk dilleri", T),
    "tyv":  ("Tuvaca", "Тыва дыл", "Türk dilleri", T),
    "alt":  ("Altayca", "Алтай тил", "Türk dilleri", T),
    "kjh":  ("Hakasça", "Хакас тілі", "Türk dilleri", T),
    "kum":  ("Kumukça", "Къумукъ тил", "Türk dilleri", T),
    "krc":  ("Karaçay-Balkarca", "Къарачай-малкъар тил", "Türk dilleri", T),
    "nog":  ("Nogayca", "Ногай тили", "Türk dilleri", T),
    "ce":   ("Çeçence", "Нохчийн мотт", "Nah-Dağıstan dilleri", O),
    "inh":  ("İnguşça", "ГӀалгӀай мотт", "Nah-Dağıstan dilleri", O),
    "av":   ("Avarca", "Магӏарул мацӏ", "Nah-Dağıstan dilleri", O),
    "dar":  ("Dargice", "Дарган мез", "Nah-Dağıstan dilleri", O),
    "lez":  ("Lezgice", "Лезги чӏал", "Nah-Dağıstan dilleri", O),
    "lbe":  ("Lakça", "Лакку маз", "Nah-Dağıstan dilleri", O),
    "tab":  ("Tabasaranca", "Табасаран чӏал", "Nah-Dağıstan dilleri", O),
    "os":   ("Osetçe", "Ирон æвзаг", "Hint-Avrupa · Hint-İran", I),
    "kbd":  ("Kabardeyce", "Адыгэбзэ", "Kuzeybatı Kafkas dilleri", O),
    "ady":  ("Adigece", "Адыгабзэ", "Kuzeybatı Kafkas dilleri", O),
    "abq":  ("Abazaca", "Абаза бызшва", "Kuzeybatı Kafkas dilleri", O),
    "chm":  ("Marice", "Марий йылме", "Ural", O),
    "mdf":  ("Mordvaca", "Мокшень кяль", "Ural", O),
    "udm":  ("Udmurtça", "Удмурт кыл", "Ural", O),
    "kv":   ("Komice", "Коми кыв", "Ural", O),
    "krl":  ("Karelce", "Karjalan kieli", "Ural", O),
    "yrk":  ("Nenetsçe", "Ненэцяʼ вада", "Ural", O),
    "kca":  ("Hantıca", "Ханты ясаң", "Ural", O),
    "bua":  ("Buryatça", "Буряад хэлэн", "Moğol dilleri", O),
    "xal":  ("Kalmukça", "Хальмг келн", "Moğol dilleri", O),
    "ckt":  ("Çukçice", "Ԓыгъоравэтԓьэн", "Çukçi-Kamçatka dilleri", O),
    "evn":  ("Evenkice", "Эвэды турэн", "Tunguz dilleri", O),
    # --- 0.7.0: Güney Afrika
    "nso":  ("Sepedi", "Sepedi", "Nijer-Kongo · Bantu", N),
    "ts":   ("Tsonga", "Xitsonga", "Nijer-Kongo · Bantu", N),
    "ve":   ("Venda", "Tshivenḓa", "Nijer-Kongo · Bantu", N),
    # --- 0.7.0: Nijerya
    "yo":   ("Yorubaca", "Èdè Yorùbá", "Nijer-Kongo · Volta-Nijer", N),
    "ig":   ("İgboca", "Asụsụ Igbo", "Nijer-Kongo · Volta-Nijer", N),
    "kr":   ("Kanuri", "Kanuri", "Nil-Sahra dilleri", O),
    "tiv":  ("Tiv", "Tiv", "Nijer-Kongo · Bantoid", N),
    "ibb":  ("İbibioca", "Ibibio", "Nijer-Kongo · Cross River", N),
    "ijo":  ("İjo dilleri", "Ịjọ", "Nijer-Kongo · İjo", N),
    "bin":  ("Edo", "Ẹ̀dó", "Nijer-Kongo · Volta-Nijer", N),
    "nup":  ("Nupe", "Nupe", "Nijer-Kongo · Volta-Nijer", N),
    "urh":  ("Urhobo", "Urhobo", "Nijer-Kongo · Volta-Nijer", N),
    "efi":  ("Efikçe", "Efịk", "Nijer-Kongo · Cross River", N),
    # --- 0.7.0: Çin. Mandarin, Kantonca, Wu, Min, Hakka, Xiang ve Gan
    # karşılıklı anlaşılmaz; "Çince" tek bir dil değil.
    "ug":   ("Uygurca", "ئۇيغۇرچە", "Türk dilleri", T),
    "bo":   ("Tibetçe", "བོད་སྐད་", "Çin-Tibet dilleri", S),
    "wuu":  ("Wu Çincesi", "吳語", "Çin-Tibet dilleri", S),
    "nan":  ("Min Çincesi", "閩南語", "Çin-Tibet dilleri", S),
    "hak":  ("Hakka", "客家話", "Çin-Tibet dilleri", S),
    "hsn":  ("Xiang Çincesi", "湘語", "Çin-Tibet dilleri", S),
    "gan":  ("Gan Çincesi", "贛語", "Çin-Tibet dilleri", S),
    "ii":   ("Yice", "ꆈꌠꉙ", "Çin-Tibet dilleri", S),
    "za":   ("Zhuangca", "Vahcuengh", "Tai-Kadai", S),
    "pcc":  ("Buyice", "Haausqyaix", "Tai-Kadai", S),
    "hmn":  ("Miao dilleri", "Hmoob", "Hmong-Mien dilleri", S),
    # --- 0.7.0: Fransa'nın bölgesel dilleri ve denizaşırı kreolleri
    "co":   ("Korsikaca", "Corsu", "Hint-Avrupa · Roman", R),
    "br":   ("Bretonca", "Brezhoneg", "Hint-Avrupa · Kelt", I),
    "oc":   ("Oksitanca", "Occitan", "Hint-Avrupa · Roman", R),
    "gcf":  ("Antil Kreolcesi", "Kréyòl", "Kreol · Fransızca temelli", R),
    "gcr":  ("Guyana Kreolcesi", "Kriyòl gwiyannen", "Kreol · Fransızca temelli", R),
    "rcf":  ("Réunion Kreolcesi", "Kréol rénioné", "Kreol · Fransızca temelli", R),
    "buc":  ("Kibushi", "Kibushi", "Avustronezya · Malayo-Polinezya", U),
    # --- 0.7.0: Almanya
    "wen":  ("Sorbca", "Serbšćina", "Hint-Avrupa · Slav", I),
    # --- 0.8.0: dağılım tablolarında satırı olduğu hâlde dil tablosunda
    # karşılığı olmadığı için sessizce düşen diller. Bunlar 0,88 milyar
    # kişinin ana diliydi; en büyükleri Cava dili, Bhojpuri ve Lingala.
    "jv":   ("Cava dili", "Basa Jawa", "Avustronezya · Malayo-Polinezya", U),
    "su":   ("Sunda dili", "Basa Sunda", "Avustronezya · Malayo-Polinezya", U),
    "mad":  ("Madura dili", "Basa Madhurâ", "Avustronezya · Malayo-Polinezya", U),
    "ceb":  ("Cebuano", "Binisaya", "Avustronezya · Malayo-Polinezya", U),
    "ilo":  ("Ilocano", "Ilokano", "Avustronezya · Malayo-Polinezya", U),
    "hil":  ("Hiligaynon", "Ilonggo", "Avustronezya · Malayo-Polinezya", U),
    "bho":  ("Bhojpuri", "भोजपुरी", "Hint-Avrupa · Hint-Aryan", I),
    "mai":  ("Maithili", "मैथिली", "Hint-Avrupa · Hint-Aryan", I),
    "doi":  ("Dogri", "डोगरी", "Hint-Avrupa · Hint-Aryan", I),
    "sd":   ("Sindhi", "سنڌي", "Hint-Avrupa · Hint-Aryan", I),
    "skr":  ("Saraiki", "سرائیکی", "Hint-Avrupa · Hint-Aryan", I),
    # slug "rom" renk grubu sabiti olarak kullanılıyor, çakışmasın
    "rmy":  ("Romanca", "Romani ćhib", "Hint-Avrupa · Hint-Aryan", I),
    "lrc":  ("Lurca", "لۊری", "Hint-Avrupa · Hint-İran", I),
    "sat":  ("Santali", "ᱥᱟᱱᱛᱟᱲᱤ", "Avustroasyatik diller", S),
    "tts":  ("Isan", "ภาษาอีสาน", "Tai-Kadai", S),
    "shn":  ("Şanca", "လိၵ်ႈတႆး", "Tai-Kadai", S),
    "kar":  ("Karence", "ကညီကျိာ်", "Çin-Tibet dilleri", S),
    "rki":  ("Rakhine", "ရခိုင်ဘာသာ", "Çin-Tibet dilleri", S),
    "ln":   ("Lingala", "Lingála", "Nijer-Kongo · Bantu", N),
    "kg":   ("Kikongo", "Kikóngo", "Nijer-Kongo · Bantu", N),
    "lua":  ("Tshiluba", "Tshiluba", "Nijer-Kongo · Bantu", N),
    "ki":   ("Kikuyu", "Gĩkũyũ", "Nijer-Kongo · Bantu", N),
    "vmw":  ("Makhuwa", "Emakhuwa", "Nijer-Kongo · Bantu", N),
    "umb":  ("Umbundu", "Úmbúndú", "Nijer-Kongo · Bantu", N),
    "kmb":  ("Kimbundu", "Kimbundu", "Nijer-Kongo · Bantu", N),
    "luy":  ("Luhya", "Luluhya", "Nijer-Kongo · Bantu", N),
    "suk":  ("Sukuma", "Kisukuma", "Nijer-Kongo · Bantu", N),
    "nyn":  ("Runyankole", "Runyankole", "Nijer-Kongo · Bantu", N),
    "seh":  ("Sena", "Cisena", "Nijer-Kongo · Bantu", N),
    "tso":  ("Changana", "Xichangana", "Nijer-Kongo · Bantu", N),
    "toi":  ("Tonga", "Chitonga", "Nijer-Kongo · Bantu", N),
    "yao":  ("Yao", "Chiyao", "Nijer-Kongo · Bantu", N),
    "chag": ("Chagga", "Kichagga", "Nijer-Kongo · Bantu", N),
    "dyu":  ("Diyula", "Julakan", "Nijer-Kongo · Mande", N),
    "emk":  ("Maninka", "Maninkakan", "Nijer-Kongo · Mande", N),
    "men":  ("Mende", "Mɛnde yia", "Nijer-Kongo · Mande", N),
    "tem":  ("Temne", "KʌThemnɛ", "Nijer-Kongo · Atlantik", N),
    "bci":  ("Baule", "Baoulé", "Nijer-Kongo · Kva", N),
    # Gana sayımı Ga ile Dangme'yi tek grupta sayıyor; giriş ikisini kapsıyor.
    "gaa":  ("Ga-Dangme", "Gã-Dangme", "Nijer-Kongo · Kva", N),
    "sef":  ("Senufo", "Senufo", "Nijer-Kongo · Gur", N),
    "kbp":  ("Kabiye", "Kabɩyɛ", "Nijer-Kongo · Gur", N),
    "om":   ("Oromoca", "Afaan Oromoo", "Afro-Asyatik · Kuşi", A),
    "bej":  ("Beja", "بداويت", "Afro-Asyatik · Kuşi", A),
    "luo":  ("Luo", "Dholuo", "Nil-Sahra dilleri", O),
    "kln":  ("Kalenjin", "Kalenjin", "Nil-Sahra dilleri", O),
    "teo":  ("Ateso", "Ateso", "Nil-Sahra dilleri", O),
    "laj":  ("Lango", "Leb Lango", "Nil-Sahra dilleri", O),
    "din":  ("Dinka", "Thuɔŋjäŋ", "Nil-Sahra dilleri", O),
    "nub":  ("Nuba dilleri", "Nuba", "Nil-Sahra dilleri", O),
    "dje":  ("Zarma", "Zarmaciine", "Nil-Sahra dilleri", O),
    "nah":  ("Nahuatl", "Nāhuatl", "Uto-Aztek dilleri", O),
    # İtalya'nın bölge verisi ülke listesine katılınca 2 milyonu aşan iki dil
    # dizinde görünmüyordu (2 milyon üstü her dil tabloda olmalı, bkz. DATA.md).
    "nap":   ("Napolice", "Napulitano", "Hint-Avrupa · Roman", R),
    "scn":   ("Sicilyaca", "Sicilianu", "Hint-Avrupa · Roman", R),
    # Pakistan 2023 ve Kenya 2019 sayımlarıyla gelen, 2 milyonu aşan diller.
    "hno":   ("Hindko", "ہندکو", "Hint-Avrupa · Hint-Aryan", I),
    "brh":   ("Brohice", "براہوئی", "Dravit dilleri", S),
    "kam":   ("Kamba", "Kikamba", "Nijer-Kongo · Bantu", N),
    "guz":   ("Gusii", "Ekegusii", "Nijer-Kongo · Bantu", N),
    "mij":   ("Mijikenda", "Mijikenda", "Nijer-Kongo · Bantu", N),
}

# Aynı dilin iki yazımı. Dağılım tabloları yıllar içinde farklı adlarla
# yazılmış; eşleşmeyen satır sessizce düşüyordu. Wu Çincesi 85 milyon,
# Yorubaca 47 milyon kişiyle bu yüzden görünmüyordu.
ALIAS = {
    "Vu Çincesi": "Wu Çincesi",
    "Yoruba": "Yorubaca",
    "Filipince (Tagalog)": "Filipince",
    "Berberice": "Berberi (Tamazight)",
    "Tayvanca (Hokkien)": "Min Çincesi",
    "Çince": "Mandarin Çincesi",
    "Fulfulde": "Fulaca",
    "Pulaar": "Fulaca",
    "Nyanja": "Çeva",
    "Sitsonga": "Tsonga",
    "Sivenda": "Venda",
    "Hintçe-Urduca": "Hintçe",
    "Yakutça": "Sahaca",
    "İnuitçe": "İnuktitut",
    "Hmong": "Miao dilleri",
    # tools/check-cldr.py buldu: Çin'in listesinde "Yi" yazıyordu, dil tablosunda
    # "Yice"; 8,5 milyon kişi haritada ve dizinde görünmüyordu.
    "Yi": "Yice",
    "Belucice": "Beluçça",
}

L = {
    # Hint-Avrupa · Roman
    "es":    ("İspanyolca", "Español", "Hint-Avrupa · Roman", R),
    "pt":    ("Portekizce", "Português", "Hint-Avrupa · Roman", R),
    "fr":    ("Fransızca", "Français", "Hint-Avrupa · Roman", R),
    "it":    ("İtalyanca", "Italiano", "Hint-Avrupa · Roman", R),
    "ro":    ("Romence", "Română", "Hint-Avrupa · Roman", R),
    "ca":    ("Katalanca", "Català", "Hint-Avrupa · Roman", R),
    # Hint-Avrupa · Cermen
    "en":    ("İngilizce", "English", "Hint-Avrupa · Cermen", G),
    "de":    ("Almanca", "Deutsch", "Hint-Avrupa · Cermen", G),
    "nl":    ("Felemenkçe", "Nederlands", "Hint-Avrupa · Cermen", G),
    "sv":    ("İsveççe", "Svenska", "Hint-Avrupa · Cermen", G),
    "da":    ("Danca", "Dansk", "Hint-Avrupa · Cermen", G),
    "no":    ("Norveççe", "Norsk", "Hint-Avrupa · Cermen", G),
    "is":    ("İzlandaca", "Íslenska", "Hint-Avrupa · Cermen", G),
    "fo":    ("Faroece", "Føroyskt", "Hint-Avrupa · Cermen", G),
    "lb":    ("Lüksemburgca", "Lëtzebuergesch", "Hint-Avrupa · Cermen", G),
    # Hint-Avrupa · diğer kollar
    "ru":    ("Rusça", "Русский", "Hint-Avrupa · Slav", I),
    "uk":    ("Ukraynaca", "Українська", "Hint-Avrupa · Slav", I),
    "pl":    ("Lehçe", "Polski", "Hint-Avrupa · Slav", I),
    "cs":    ("Çekçe", "Čeština", "Hint-Avrupa · Slav", I),
    "sk":    ("Slovakça", "Slovenčina", "Hint-Avrupa · Slav", I),
    "sl":    ("Slovence", "Slovenščina", "Hint-Avrupa · Slav", I),
    "hr":    ("Hırvatça", "Hrvatski", "Hint-Avrupa · Slav", I),
    "sr":    ("Sırpça", "Српски", "Hint-Avrupa · Slav", I),
    "bs":    ("Boşnakça", "Bosanski", "Hint-Avrupa · Slav", I),
    "cnr":   ("Karadağca", "Crnogorski", "Hint-Avrupa · Slav", I),
    "mk":    ("Makedonca", "Македонски", "Hint-Avrupa · Slav", I),
    "bg":    ("Bulgarca", "Български", "Hint-Avrupa · Slav", I),
    "el":    ("Yunanca", "Ελληνικά", "Hint-Avrupa · Helen", I),
    "sq":    ("Arnavutça", "Shqip", "Hint-Avrupa · Arnavut", I),
    "hy":    ("Ermenice", "Հայերեն", "Hint-Avrupa · Ermeni", I),
    "lv":    ("Letonca", "Latviešu", "Hint-Avrupa · Balt", I),
    "lt":    ("Litvanca", "Lietuvių", "Hint-Avrupa · Balt", I),
    "hi":    ("Hintçe", "हिन्दी", "Hint-Avrupa · Hint-İran", I),
    "ur":    ("Urduca", "اردو", "Hint-Avrupa · Hint-İran", I),
    "bn":    ("Bengalce", "বাংলা", "Hint-Avrupa · Hint-İran", I),
    "ne":    ("Nepalce", "नेपाली", "Hint-Avrupa · Hint-İran", I),
    "si":    ("Sinhalca", "සිංහල", "Hint-Avrupa · Hint-İran", I),
    "dv":    ("Divehi", "ދިވެހި", "Hint-Avrupa · Hint-İran", I),
    "fa":    ("Farsça", "فارسی", "Hint-Avrupa · Hint-İran", I),
    "prs":   ("Darice", "دری", "Hint-Avrupa · Hint-İran", I),
    "tg":    ("Tacikçe", "Тоҷикӣ", "Hint-Avrupa · Hint-İran", I),
    # Afro-Asyatik
    "ar":    ("Arapça", "العربية", "Afro-Asyatik · Sami", A),
    "ar_jb": ("Cuba Arapçası", "عربي جوبا", "Afro-Asyatik · Sami", A),
    "mt":    ("Maltaca", "Malti", "Afro-Asyatik · Sami", A),
    "he":    ("İbranice", "עברית", "Afro-Asyatik · Sami", A),
    "am":    ("Amharca", "አማርኛ", "Afro-Asyatik · Sami", A),
    "ti":    ("Tigrinya", "ትግርኛ", "Afro-Asyatik · Sami", A),
    "so":    ("Somalice", "Soomaali", "Afro-Asyatik · Kuşi", A),
    "ha":    ("Hausa", "Harshen Hausa", "Afro-Asyatik · Çad", A),
    # Nijer-Kongo
    "sw":    ("Svahili", "Kiswahili", "Nijer-Kongo · Bantu", N),
    "zu":    ("Zuluca", "isiZulu", "Nijer-Kongo · Bantu", N),
    "sn":    ("Şonaca", "chiShona", "Nijer-Kongo · Bantu", N),
    "rw":    ("Kinyarwanda", "Ikinyarwanda", "Nijer-Kongo · Bantu", N),
    "rn":    ("Kirundi", "Ikirundi", "Nijer-Kongo · Bantu", N),
    "st":    ("Sesotho", "Sesotho", "Nijer-Kongo · Bantu", N),
    "tn":    ("Setsvana", "Setswana", "Nijer-Kongo · Bantu", N),
    "ss":    ("Sisvati", "siSwati", "Nijer-Kongo · Bantu", N),
    "ny":    ("Çeva", "Chichewa", "Nijer-Kongo · Bantu", N),
    "kj":    ("Oşivambo", "Oshiwambo", "Nijer-Kongo · Bantu", N),
    "lg":    ("Ganda", "Luganda", "Nijer-Kongo · Bantu", N),
    "bem":   ("Bemba", "Ichibemba", "Nijer-Kongo · Bantu", N),
    "zdj":   ("Komorca", "Shikomori", "Nijer-Kongo · Bantu", N),
    "sg":    ("Sango", "Sängö", "Nijer-Kongo · Ubangi", N),
    "wo":    ("Volofça", "Wolof", "Nijer-Kongo · Atlantik", N),
    "ff":    ("Fulaca", "Pulaar / Fulfulde", "Nijer-Kongo · Atlantik", N),
    "bm":    ("Bambara", "Bamanankan", "Nijer-Kongo · Mande", N),
    "mnk":   ("Mandinka", "Mandinka", "Nijer-Kongo · Mande", N),
    "mos":   ("Moore", "Mòoré", "Nijer-Kongo · Gur", N),
    "ak":    ("Akanca", "Akan (Twi)", "Nijer-Kongo · Kva", N),
    "ee":    ("Eve", "Eʋegbe", "Nijer-Kongo · Kva", N),
    "fon":   ("Fon", "Fɔngbe", "Nijer-Kongo · Kva", N),
    # Avustronezya
    "id":    ("Endonezce", "Bahasa Indonesia", "Avustronezya · Malayo-Polinezya", U),
    "ms":    ("Malayca", "Bahasa Melayu", "Avustronezya · Malayo-Polinezya", U),
    "fil":   ("Filipince", "Filipino", "Avustronezya · Malayo-Polinezya", U),
    "mg":    ("Malgaşça", "Malagasy", "Avustronezya · Malayo-Polinezya", U),
    "tet":   ("Tetumca", "Tetun", "Avustronezya · Malayo-Polinezya", U),
    "fj":    ("Fiji dili", "Na Vosa Vakaviti", "Avustronezya · Okyanusya", U),
    "sm":    ("Samoaca", "Gagana Sāmoa", "Avustronezya · Okyanusya", U),
    "to":    ("Tongaca", "Lea faka-Tonga", "Avustronezya · Okyanusya", U),
    "gil":   ("Gilbertçe", "Taetae ni Kiribati", "Avustronezya · Okyanusya", U),
    "mh":    ("Marshallca", "Kajin M̧ajeļ", "Avustronezya · Okyanusya", U),
    "pau":   ("Palauca", "Tekoi er a Belau", "Avustronezya · Okyanusya", U),
    "chk":   ("Çuukça", "Chuuk", "Avustronezya · Okyanusya", U),
    "na":    ("Nauruca", "Dorerin Naoero", "Avustronezya · Okyanusya", U),
    "niu":   ("Niueca", "Vagahau Niuē", "Avustronezya · Okyanusya", U),
    "rar":   ("Cook Adaları Maoricesi", "Māori Kūki 'Āirani", "Avustronezya · Okyanusya", U),
    # Türk dilleri
    "tr":    ("Türkçe", "Türkçe", "Türk dilleri", T),
    "az":    ("Azerbaycanca", "Azərbaycan dili", "Türk dilleri", T),
    "kk":    ("Kazakça", "Қазақ тілі", "Türk dilleri", T),
    "ky":    ("Kırgızca", "Кыргызча", "Türk dilleri", T),
    "uz":    ("Özbekçe", "Oʻzbekcha", "Türk dilleri", T),
    "tk":    ("Türkmence", "Türkmençe", "Türk dilleri", T),
    # Doğu ve Güneydoğu Asya
    "zh":    ("Mandarin Çincesi", "普通话", "Çin-Tibet dilleri", S),
    "yue":   ("Kantonca", "廣東話", "Çin-Tibet dilleri", S),
    "my":    ("Birmanca", "မြန်မာဘာသာ", "Çin-Tibet dilleri", S),
    "dz":    ("Dzongkha", "རྫོང་ཁ", "Çin-Tibet dilleri", S),
    "ja":    ("Japonca", "日本語", "Japon dilleri", S),
    "ko":    ("Korece", "한국어", "Kore dilleri", S),
    "vi":    ("Vietnamca", "Tiếng Việt", "Avustroasyatik diller", S),
    "km":    ("Khmerce", "ភាសាខ្មែរ", "Avustroasyatik diller", S),
    "th":    ("Tayca", "ภาษาไทย", "Tai-Kadai", S),
    "lo":    ("Laoca", "ພາສາລາວ", "Tai-Kadai", S),
    "mn":    ("Moğolca", "Монгол хэл", "Moğol dilleri", O),
    # Diğer aileler
    "fi":    ("Fince", "Suomi", "Ural", O),
    "et":    ("Estonca", "Eesti keel", "Ural", O),
    "hu":    ("Macarca", "Magyar", "Ural", O),
    "ka":    ("Gürcüce", "ქართული", "Kartvel dilleri", O),
    "kl":    ("Grönlandca", "Kalaallisut", "Eskimo-Aleut dilleri", O),
    "gn":    ("Guaraní", "Avañe'ẽ", "Tupi-Guaraní", O),
    # Kreol diller
    "ht":    ("Haiti Kreolcesi", "Kreyòl ayisyen", "Kreol · Fransızca temelli", R),
    "crs":   ("Seyşel Kreolcesi", "Seselwa", "Kreol · Fransızca temelli", R),
    "mfe":   ("Mauritius Kreolcesi", "Kreol Morisien", "Kreol · Fransızca temelli", R),
    "jam":   ("Jamaika Patoisı", "Patwa", "Kreol · İngilizce temelli", G),
    "tpi":   ("Tok Pisin", "Tok Pisin", "Kreol · İngilizce temelli", G),
    "bi":    ("Bislama", "Bislama", "Kreol · İngilizce temelli", G),
    "pis":   ("Solomon Pijini", "Pijin", "Kreol · İngilizce temelli", G),
    "kri":   ("Krio", "Krio", "Kreol · İngilizce temelli", G),
    "pcm":   ("Nijerya Pidgini", "Naijá", "Kreol · İngilizce temelli", G),
    "kea":   ("Cabo Verde Kreolcesi", "Kriolu", "Kreol · Portekizce temelli", R),
    "pov":   ("Gine-Bissau Kreolcesi", "Kriol", "Kreol · Portekizce temelli", R),
    "pap":   ("Papiamentu", "Papiamentu", "Kreol · İber temelli", R),
}
L.update(REGIONAL)
# Yalnız resmî dil olarak geçenler de tabloya girer. Çoğu zaten MIX'te bir
# satırdı ama L'de karşılığı olmadığı için sessizce düşüyordu; şimdi konuşan
# sayıları da hesaba katılıyor (Peştuca, Afrikaanca, Fiji Hintçesi…).
L.update(OFFICIAL_ONLY)

GROUPS = {
    R: ("Roman dilleri", "İspanyolca, Portekizce, Fransızca, İtalyanca, Romence"),
    G: ("Cermen dilleri", "İngilizce, Almanca, Felemenkçe, İskandinav dilleri"),
    I: ("Hint-Avrupa · diğer kollar", "Slav, Hint-İran, Helen, Balt, Ermeni, Arnavut kolları"),
    T: ("Türk dilleri", "Türkçe, Azerice, Kazakça, Özbekçe, Kırgızca, Türkmence"),
    A: ("Afro-Asyatik diller", "Arapça, İbranice, Amharca, Somalice, Hausa, Maltaca"),
    N: ("Nijer-Kongo dilleri", "Svahili, Zuluca, Kinyarwanda, Volofça, Akanca"),
    S: ("Doğu ve Güney Asya dilleri", "Çince, Japonca, Korece, Tamilce, Vietnamca, Tayca"),
    U: ("Avustronezya dilleri", "Endonezce, Malayca, Filipince, Malgaşça, Okyanusya dilleri"),
    O: ("Diğer aileler", "Ural, Moğol, Kartvel, Eskimo-Aleut, And dilleri, izole diller"),
}

# ---------------------------------------------------------------- ülkeler
# id: (Türkçe ad, dil, ~%, çoğunluk mu (1/0), not, bölge, bağımlı toprak mı)
AV, AS, AF, KA, GA, OK = "Avrupa", "Asya", "Afrika", "Kuzey Amerika", "Güney Amerika", "Okyanusya"
C = {
 # --- Avrupa
 "008": ("Arnavutluk", "sq", 98, 1, "", AV, 0),
 "020": ("Andorra", "ca", 44, 0, "Resmî dil Katalanca; İspanyolca da çok yaygın konuşulur.", AV, 0),
 "040": ("Avusturya", "de", 93, 1, "", AV, 0),
 "056": ("Belçika", "nl", 60, 1, "Güneyde Fransızca (~%40), doğuda küçük bir Almanca bölgesi var.", AV, 0),
 "070": ("Bosna-Hersek", "bs", 53, 1, "Sırpça ve Hırvatça ile karşılıklı anlaşılır; üçü de resmî.", AV, 0),
 "100": ("Bulgaristan", "bg", 85, 1, "", AV, 0),
 "112": ("Belarus", "ru", 71, 1, "Belarusça resmî ve ulusal dil; günlük hayatta Rusça baskın.", AV, 0),
 "191": ("Hırvatistan", "hr", 96, 1, "", AV, 0),
 "196": ("Kıbrıs", "el", 79, 1, "Ada genelinde Türkçe de resmî dil.", AV, 0),
 "203": ("Çekya", "cs", 96, 1, "", AV, 0),
 "208": ("Danimarka", "da", 96, 1, "", AV, 0),
 "233": ("Estonya", "et", 68, 1, "Rusça konuşan azınlık nüfusun yaklaşık dörtte biri.", AV, 0),
 "234": ("Faroe Adaları", "fo", 95, 1, "", AV, 1),
 "246": ("Finlandiya", "fi", 86, 1, "İsveççe ikinci resmî dil (~%5).", AV, 0),
 "248": ("Åland", "sv", 98, 1, "", AV, 1),
 "250": ("Fransa", "fr", 97, 1, "", AV, 0),
 "268": ("Gürcistan", "ka", 88, 1, "", AS, 0),
 "276": ("Almanya", "de", 95, 1, "", AV, 0),
 "300": ("Yunanistan", "el", 99, 1, "", AV, 0),
 "304": ("Grönland", "kl", 88, 1, "Danca ikinci dil olarak yaygın.", KA, 1),
 "336": ("Vatikan", "it", 100, 1, "Resmî yazışma dili Latince.", AV, 0),
 "348": ("Macaristan", "hu", 99, 1, "", AV, 0),
 "352": ("İzlanda", "is", 97, 1, "", AV, 0),
 "372": ("İrlanda", "en", 98, 1, "İrlandaca ilk resmî dil; günlük kullanımı sınırlı.", AV, 0),
 "376": ("İsrail", "he", 76, 1, "Arapça özel statülü dil (~%20).", AS, 0),
 "380": ("İtalya", "it", 97, 1, "", AV, 0),
 "428": ("Letonya", "lv", 62, 1, "Rusça nüfusun yaklaşık üçte biri için ana dil.", AV, 0),
 "438": ("Liechtenstein", "de", 94, 1, "", AV, 0),
 "440": ("Litvanya", "lt", 82, 1, "", AV, 0),
 "442": ("Lüksemburg", "lb", 55, 1, "Fransızca ve Almanca da resmî; nüfusun yarısına yakını yabancı.", AV, 0),
 "470": ("Malta", "mt", 97, 1, "Maltaca, Latin alfabesiyle yazılan tek Sami dilidir.", AV, 0),
 "492": ("Monako", "fr", 97, 1, "", AV, 0),
 "498": ("Moldova", "ro", 80, 1, "Ülkede dilin adı resmen Romence.", AV, 0),
 "499": ("Karadağ", "cnr", 37, 0, "Nüfusun %43'ü dili Sırpça olarak adlandırıyor; ikisi karşılıklı anlaşılır.", AV, 0),
 "500": ("Montserrat", "en", 95, 1, "", KA, 1),
 "528": ("Hollanda", "nl", 96, 1, "Kuzeyde Frizce ikinci resmî dil.", AV, 0),
 "578": ("Norveç", "no", 95, 1, "", AV, 0),
 "616": ("Polonya", "pl", 97, 1, "", AV, 0),
 "620": ("Portekiz", "pt", 99, 1, "", AV, 0),
 "642": ("Romanya", "ro", 90, 1, "Macarca en büyük azınlık dili (~%6).", AV, 0),
 "643": ("Rusya", "ru", 98, 1, "Federasyon genelinde 30'dan fazla dil resmî statülü.", AV, 0),
 "674": ("San Marino", "it", 100, 1, "", AV, 0),
 "688": ("Sırbistan", "sr", 88, 1, "", AV, 0),
 "703": ("Slovakya", "sk", 84, 1, "", AV, 0),
 "705": ("Slovenya", "sl", 88, 1, "", AV, 0),
 "724": ("İspanya", "es", 99, 1, "Katalanca, Galiçyaca ve Baskça bölgesel resmî diller.", AV, 0),
 "752": ("İsveç", "sv", 95, 1, "", AV, 0),
 "756": ("İsviçre", "de", 62, 1, "Fransızca ~%23, İtalyanca ~%8, Romanşça ~%0,5.", AV, 0),
 "792": ("Türkiye", "tr", 88, 1, "Kürtçe en büyük ikinci dil (~%12).", AS, 0),
 "804": ("Ukrayna", "uk", 68, 1, "Rusça hâlâ geniş bir kesim için günlük dil.", AV, 0),
 "807": ("Kuzey Makedonya", "mk", 67, 1, "Arnavutça ikinci resmî dil (~%25).", AV, 0),
 "826": ("Birleşik Krallık", "en", 98, 1, "Galce, İskoçça ve Gaelce bölgesel diller.", AV, 0),
 "831": ("Guernsey", "en", 97, 1, "", AV, 1),
 "832": ("Jersey", "en", 97, 1, "", AV, 1),
 "833": ("Man Adası", "en", 99, 1, "", AV, 1),
 "900": ("Kosova", "sq", 92, 1, "Sırpça ikinci resmî dil.", AV, 0),
 "901": ("Kuzey Kıbrıs", "tr", 99, 1, "", AS, 0),
 # --- Asya
 "004": ("Afganistan", "prs", 77, 1, "Peştuca nüfusun ~%48'inin dili; ikisi de resmî.", AS, 0),
 "031": ("Azerbaycan", "az", 92, 1, "", AS, 0),
 "048": ("Bahreyn", "ar", 89, 1, "", AS, 0),
 "050": ("Bangladeş", "bn", 98, 1, "", AS, 0),
 "051": ("Ermenistan", "hy", 98, 1, "", AS, 0),
 "064": ("Butan", "dz", 24, 0, "Çoğunluk dili yok; Dzongkha resmî dil, doğuda Tshangla yaygın.", AS, 0),
 "096": ("Brunei", "ms", 82, 1, "", AS, 0),
 "104": ("Myanmar", "my", 68, 1, "100'den fazla azınlık dili konuşuluyor.", AS, 0),
 "116": ("Kamboçya", "km", 96, 1, "", AS, 0),
 "144": ("Sri Lanka", "si", 75, 1, "Tamilce ikinci resmî dil (~%25).", AS, 0),
 "156": ("Çin", "zh", 80, 1, "Kantonca, Vu, Min gibi diğer Çin dilleri onlarca milyon kişinin ana dili.", AS, 0),
 "158": ("Tayvan", "zh", 83, 1, "Tayvanca (Hokkien) evde yaygın olarak konuşuluyor.", AS, 0),
 "275": ("Filistin", "ar", 98, 1, "", AS, 0),
 "344": ("Hong Kong", "yue", 88, 1, "İngilizce ve Mandarin de resmî.", AS, 1),
 "356": ("Hindistan", "hi", 44, 0, "Çoğunluk dili yok; 22 resmî dil var, Hintçe en yaygın olanı.", AS, 0),
 "360": ("Endonezya", "jv", 31.8, 0, "Çoğunluk dili yok; en büyük ev dili Cava dili. Endonezce ulusal ve ortak dil: nüfusun ~%94'ü konuşuyor, %20'si evde; ikinci dil olarak sayılıyor.", AS, 0),
 "364": ("İran", "fa", 79, 1, "Azerice, Kürtçe ve Lurca büyük azınlık dilleri.", AS, 0),
 "368": ("Irak", "ar", 79, 1, "Kürtçe ikinci resmî dil (~%18).", AS, 0),
 "392": ("Japonya", "ja", 99, 1, "", AS, 0),
 "398": ("Kazakistan", "kk", 74, 1, "Rusça hâlâ çok yaygın bir ortak dil.", AS, 0),
 "400": ("Ürdün", "ar", 98, 1, "", AS, 0),
 "408": ("Kuzey Kore", "ko", 100, 1, "", AS, 0),
 "410": ("Güney Kore", "ko", 99, 1, "", AS, 0),
 "414": ("Kuveyt", "ar", 68, 1, "Nüfusun büyük bölümü yabancı işçilerden oluşuyor.", AS, 0),
 "417": ("Kırgızistan", "ky", 78, 1, "Rusça resmî statülü ortak dil.", AS, 0),
 "418": ("Laos", "lo", 82, 1, "", AS, 0),
 "422": ("Lübnan", "ar", 93, 1, "Fransızca ve İngilizce eğitimde çok yaygın.", AS, 0),
 "446": ("Makao", "yue", 85, 1, "Portekizce de resmî dil.", AS, 1),
 "458": ("Malezya", "ms", 80, 1, "Çince ve Tamilce büyük topluluk dilleri.", AS, 0),
 "462": ("Maldivler", "dv", 98, 1, "", AS, 0),
 "496": ("Moğolistan", "mn", 95, 1, "", AS, 0),
 "512": ("Umman", "ar", 76, 1, "", AS, 0),
 "524": ("Nepal", "ne", 65, 1, "Ana dil olarak ~%45; 120'den fazla dil konuşuluyor.", AS, 0),
 "586": ("Pakistan", "pa", 37, 0, "Çoğunluk dili yok; en büyük ana dil Pencapça. Urduca ulusal ve ortak dil: nüfusun ~%77'si konuşuyor, %9'u ana dili olarak; ikinci dil olarak sayılıyor.", AS, 0),
 "608": ("Filipinler", "fil", 82, 1, "Ana dil olarak ~%28; ortak dil olarak yaygın. 170'ten fazla dil var.", AS, 0),
 "626": ("Doğu Timor", "tet", 60, 1, "Portekizce de resmî dil.", AS, 0),
 "634": ("Katar", "ar", 56, 1, "Nüfusun büyük çoğunluğu yabancı; İngilizce iş dili.", AS, 0),
 "682": ("Suudi Arabistan", "ar", 90, 1, "", AS, 0),
 "702": ("Singapur", "en", 48, 0, "Evde en çok konuşulan dil; Mandarin ~%30. Dört resmî dil var.", AS, 0),
 "704": ("Vietnam", "vi", 86, 1, "", AS, 0),
 "760": ("Suriye", "ar", 90, 1, "Kürtçe en büyük azınlık dili.", AS, 0),
 "762": ("Tacikistan", "tg", 84, 1, "Farsçanın bir kolu.", AS, 0),
 "764": ("Tayland", "th", 88, 1, "", AS, 0),
 "784": ("Birleşik Arap Emirlikleri", "ar", 42, 0, "Nüfusun ~%88'i yabancı; Arapça resmî dil, İngilizce fiilî ortak dil.", AS, 0),
 "795": ("Türkmenistan", "tk", 77, 1, "", AS, 0),
 "860": ("Özbekistan", "uz", 85, 1, "", AS, 0),
 "887": ("Yemen", "ar", 99, 1, "", AS, 0),
 "086": ("Britanya Hint Okyanusu Toprakları", "en", 100, 1, "", AF, 1),
 # --- Afrika
 "012": ("Cezayir", "ar", 81, 1, "Berberi dilleri (Tamazight) resmî ve yaygın (~%27).", AF, 0),
 "024": ("Angola", "pt", 71, 1, "Umbundu ve Kimbundu büyük ana diller.", AF, 0),
 "072": ("Botsvana", "tn", 78, 1, "İngilizce resmî dil.", AF, 0),
 "108": ("Burundi", "rn", 98, 1, "", AF, 0),
 "120": ("Kamerun", "fr", 70, 1, "İngilizce de resmî; 250'den fazla yerel dil var.", AF, 0),
 "132": ("Cabo Verde", "kea", 95, 1, "Portekizce resmî dil.", AF, 0),
 "140": ("Orta Afrika Cumhuriyeti", "sg", 92, 1, "Fransızca da resmî dil.", AF, 0),
 "148": ("Çad", "ar", 60, 1, "Çad Arapçası ortak dil; Fransızca da resmî. 120'den fazla dil var.", AF, 0),
 "174": ("Komorlar", "zdj", 97, 1, "Arapça ve Fransızca da resmî.", AF, 0),
 "178": ("Kongo Cumhuriyeti", "fr", 78, 1, "Lingala ve Kituba ulusal ortak diller.", AF, 0),
 "180": ("Demokratik Kongo Cumhuriyeti", "fr", 51, 0, "Çoğunluk dili yok; Lingala, Svahili, Kikongo ve Tshiluba ulusal diller.", AF, 0),
 "204": ("Benin", "fon", 17.64, 0, "Çoğunluk dili yok; Fransızca resmî ve ortak dil.", AF, 0),
 "226": ("Ekvator Ginesi", "es", 88, 1, "Fransızca ve Portekizce de resmî.", AF, 0),
 "231": ("Etiyopya", "om", 33.8, 0, "Çoğunluk dili yok; en büyük ana dil Oromoca. Amharca federal çalışma dili ve ortak dil: nüfusun ~%62'si konuşuyor, %29'u ana dili olarak; ikinci dil olarak sayılıyor.", AF, 0),
 "232": ("Eritre", "ti", 57, 1, "Dokuz ulusal dil var; Arapça ve İngilizce çalışma dilleri.", AF, 0),
 "262": ("Cibuti", "so", 60, 1, "Afarca ikinci büyük dil; Arapça ve Fransızca resmî.", AF, 0),
 "266": ("Gabon", "fr", 80, 1, "", AF, 0),
 "270": ("Gambiya", "mnk", 38, 0, "Çoğunluk dili yok; Volofça başkentte ortak dil, İngilizce resmî.", AF, 0),
 "288": ("Gana", "ak", 58, 1, "İngilizce resmî dil; 80'den fazla dil konuşuluyor.", AF, 0),
 "324": ("Gine", "ff", 32, 0, "Çoğunluk dili yok; Maninka ve Susu de büyük diller.", AF, 0),
 "384": ("Fildişi Sahili", "fr", 70, 1, "Diyula ticaret dili olarak yaygın.", AF, 0),
 # Svahili ortak dil sayılıyor (ikinci dil, %75); ev dillerinin hiçbiri çoğunluk değil.
 "404": ("Kenya", "ki", 17, 0, "Çoğunluk dili yok; en büyük ev dili Kikuyu. Svahili ortak dil, İngilizceyle birlikte resmî; ikisi de ikinci dil olarak sayılıyor.", AF, 0),
 "426": ("Lesotho", "st", 98, 1, "", AF, 0),
 "430": ("Liberya", "en", 85, 1, "Günlük dil büyük ölçüde Liberya İngilizcesi ve Kpelle gibi yerel diller.", AF, 0),
 "434": ("Libya", "ar", 95, 1, "", AF, 0),
 "450": ("Madagaskar", "mg", 98, 1, "Fransızca da resmî.", AF, 0),
 "454": ("Malavi", "ny", 70, 1, "İngilizce resmî dil.", AF, 0),
 "466": ("Mali", "bm", 80, 1, "Ana dil olarak %49,9 (2022); ortak dil olarak daha yaygın.", AF, 0),
 "478": ("Moritanya", "ar", 80, 1, "Hassaniye Arapçası; Pulaar, Soninke ve Volofça ulusal diller.", AF, 0),
 "480": ("Mauritius", "mfe", 86, 1, "İngilizce ve Fransızca yönetim ve eğitim dilleri.", AF, 0),
 "504": ("Fas", "ar", 92, 1, "Berberi dilleri (Tamazight) resmî ve yaygın (~%26).", AF, 0),
 "508": ("Mozambik", "vmw", 26.3, 0, "Çoğunluk dili yok; en büyük ev dili Makhuwa. Portekizce resmî ve ortak dil: nüfusun %47'si konuşuyor, %17'si evde; ikinci dil olarak sayılıyor.", AF, 0),
 "516": ("Namibya", "kj", 49, 0, "Çoğunluk dili yok; İngilizce resmî, Afrikaanca yaygın ortak dil.", AF, 0),
 "562": ("Nijer", "ha", 60, 1, "Zarma ikinci büyük dil; Fransızca resmî.", AF, 0),
 "566": ("Nijerya", "pcm", 60, 0, "Çoğunluk dili yok; Hausa, Yorubaca ve İgboca en büyük ana diller, İngilizce resmî.", AF, 0),
 "624": ("Gine-Bissau", "pov", 90, 1, "Portekizce resmî dil.", AF, 0),
 "646": ("Ruanda", "rw", 99, 1, "", AF, 0),
 "654": ("Saint Helena", "en", 100, 1, "", AF, 1),
 "678": ("São Tomé ve Príncipe", "pt", 98, 1, "", AF, 0),
 "686": ("Senegal", "wo", 80, 1, "Ana dil olarak ~%40; ortak dil olarak daha yaygın. Fransızca resmî.", AF, 0),
 "690": ("Seyşeller", "crs", 95, 1, "İngilizce ve Fransızca da resmî.", AF, 0),
 "694": ("Sierra Leone", "kri", 90, 1, "Ortak dil olarak yaygın; Mende ve Temne büyük ana diller.", AF, 0),
 "706": ("Somali", "so", 95, 1, "Arapça da resmî.", AF, 0),
 "710": ("Güney Afrika", "zu", 25, 0, "Çoğunluk dili yok; 12 resmî dil var, İngilizce ortak dil.", AF, 0),
 "716": ("Zimbabve", "sn", 70, 1, "16 resmî dil; Ndebele ikinci büyük dil.", AF, 0),
 "728": ("Güney Sudan", "ar_jb", 50, 0, "Çoğunluk dili yok; Dinka en büyük ana dil, İngilizce resmî.", AF, 0),
 "729": ("Sudan", "ar", 70, 1, "", AF, 0),
 "732": ("Batı Sahra", "ar", 90, 1, "Hassaniye Arapçası.", AF, 0),
 "748": ("Esvatini", "ss", 90, 1, "İngilizce de resmî.", AF, 0),
 "768": ("Togo", "ee", 40, 0, "Çoğunluk dili yok; kuzeyde Kabiye yaygın, Fransızca resmî.", AF, 0),
 "788": ("Tunus", "ar", 98, 1, "Fransızca ikinci dil olarak yaygın.", AF, 0),
 "800": ("Uganda", "lg", 40, 0, "Çoğunluk dili yok; İngilizce ve Svahili resmî diller.", AF, 0),
 "818": ("Mısır", "ar", 99, 1, "", AF, 0),
 # Svahili ortak dil sayılıyor (ikinci dil). Sayım dil ve etnik köken sormuyor;
 # ev dillerinin çoğunun payı bilinmiyor, nüfusun büyük kısmı atanmamış kalıyor.
 "834": ("Tanzanya", "suk", 8, 0, "Çoğunluk dili yok; sayım dil ve etnik köken sormadığı için ev dillerinin çoğunun payı bilinmiyor. Svahili ortak dil, İngilizceyle birlikte resmî; ikisi de ikinci dil olarak sayılıyor.", AF, 0),
 "854": ("Burkina Faso", "mos", 52.9, 1, "Fransızca resmî; 60'tan fazla dil var.", AF, 0),
 "894": ("Zambiya", "bem", 35, 0, "Çoğunluk dili yok; Nyanja ve İngilizce de yaygın.", AF, 0),
 "902": ("Somaliland", "so", 95, 1, "", AF, 0),
 # --- Amerika
 "028": ("Antigua ve Barbuda", "en", 95, 1, "", KA, 0),
 "032": ("Arjantin", "es", 98, 1, "", GA, 0),
 "044": ("Bahamalar", "en", 95, 1, "Bahama Kreolcesi günlük konuşma dili.", KA, 0),
 "052": ("Barbados", "en", 95, 1, "Bajan Kreolcesi günlük konuşma dili.", KA, 0),
 "060": ("Bermuda", "en", 98, 1, "", KA, 1),
 "068": ("Bolivya", "es", 87, 1, "Keçuva ve Aymara resmî ve yaygın.", GA, 0),
 "076": ("Brezilya", "pt", 99, 1, "", GA, 0),
 "084": ("Belize", "en", 63, 1, "İspanyolca ve Belize Kriolcesi de çok yaygın.", KA, 0),
 "092": ("Britanya Virjin Adaları", "en", 95, 1, "", KA, 1),
 "124": ("Kanada", "en", 87, 1, "Fransızca ikinci resmî dil; Quebec'te baskın (~%22 ana dil).", KA, 0),
 "136": ("Cayman Adaları", "en", 95, 1, "", KA, 1),
 "152": ("Şili", "es", 99, 1, "", GA, 0),
 "170": ("Kolombiya", "es", 99, 1, "", GA, 0),
 "188": ("Kosta Rika", "es", 97, 1, "", KA, 0),
 "192": ("Küba", "es", 100, 1, "", KA, 0),
 "212": ("Dominika", "en", 95, 1, "Fransız temelli Kwéyòl de konuşuluyor.", KA, 0),
 "214": ("Dominik Cumhuriyeti", "es", 98, 1, "", KA, 0),
 "218": ("Ekvador", "es", 95, 1, "Keçuva resmî statülü.", GA, 0),
 "222": ("El Salvador", "es", 99, 1, "", KA, 0),
 "238": ("Falkland Adaları", "en", 100, 1, "", GA, 1),
 "308": ("Grenada", "en", 95, 1, "", KA, 0),
 "320": ("Guatemala", "es", 78, 1, "20'den fazla Maya dili konuşuluyor (~%40).", KA, 0),
 "328": ("Guyana", "en", 90, 1, "Guyana Kreolcesi günlük konuşma dili.", GA, 0),
 "332": ("Haiti", "ht", 95, 1, "Fransızca da resmî; nüfusun küçük bir bölümü akıcı konuşuyor.", KA, 0),
 "340": ("Honduras", "es", 98, 1, "", KA, 0),
 "388": ("Jamaika", "jam", 90, 1, "İngilizce resmî dil; günlük konuşma dili Patois.", KA, 0),
 "484": ("Meksika", "es", 98, 1, "68 yerli dil ulusal dil statüsünde.", KA, 0),
 "531": ("Curaçao", "pap", 80, 1, "Felemenkçe ve İngilizce de resmî.", KA, 1),
 "533": ("Aruba", "pap", 70, 1, "Felemenkçe de resmî.", KA, 1),
 "534": ("Sint Maarten", "en", 85, 1, "Felemenkçe de resmî.", KA, 1),
 "558": ("Nikaragua", "es", 97, 1, "", KA, 0),
 "591": ("Panama", "es", 93, 1, "", KA, 0),
 "600": ("Paraguay", "gn", 77, 1, "İspanyolca da resmî; nüfusun büyük bölümü iki dilli.", GA, 0),
 "604": ("Peru", "es", 83, 1, "Keçuva ve Aymara resmî statülü.", GA, 0),
 "630": ("Porto Riko", "es", 95, 1, "İngilizce de resmî.", KA, 1),
 "652": ("Saint-Barthélemy", "fr", 95, 1, "", KA, 1),
 "659": ("Saint Kitts ve Nevis", "en", 95, 1, "", KA, 0),
 "660": ("Anguilla", "en", 95, 1, "", KA, 1),
 "662": ("Saint Lucia", "en", 90, 1, "Fransız temelli Kwéyòl yaygın.", KA, 0),
 "663": ("Saint-Martin", "fr", 90, 1, "", KA, 1),
 "666": ("Saint-Pierre ve Miquelon", "fr", 100, 1, "", KA, 1),
 "670": ("Saint Vincent ve Grenadinler", "en", 95, 1, "", KA, 0),
 "740": ("Surinam", "nl", 60, 1, "Sranan Tongo ülke genelinde ortak dil.", GA, 0),
 "780": ("Trinidad ve Tobago", "en", 95, 1, "", KA, 0),
 "796": ("Turks ve Caicos Adaları", "en", 95, 1, "", KA, 1),
 "840": ("Amerika Birleşik Devletleri", "en", 91, 1, "İspanyolca ana dil olarak ~%13.", KA, 0),
 "850": ("ABD Virjin Adaları", "en", 90, 1, "", KA, 1),
 "858": ("Uruguay", "es", 98, 1, "", GA, 0),
 "862": ("Venezuela", "es", 97, 1, "", GA, 0),
 # --- Okyanusya
 "016": ("Amerikan Samoası", "sm", 88, 1, "İngilizce de resmî.", OK, 1),
 "036": ("Avustralya", "en", 92, 1, "Evde 300'den fazla dil konuşuluyor.", OK, 0),
 "090": ("Solomon Adaları", "pis", 85, 1, "İngilizce resmî; 70'ten fazla yerel dil var.", OK, 0),
 "184": ("Cook Adaları", "rar", 70, 1, "İngilizce de resmî.", OK, 1),
 "242": ("Fiji", "fj", 54, 1, "Fiji Hintçesi ve İngilizce de resmî.", OK, 0),
 "258": ("Fransız Polinezyası", "fr", 95, 1, "Tahiti dili yaygın olarak konuşuluyor.", OK, 1),
 "296": ("Kiribati", "gil", 97, 1, "", OK, 0),
 "316": ("Guam", "en", 70, 1, "Çamorroca resmî dil; konuşan sayısı azalıyor.", OK, 1),
 "520": ("Nauru", "na", 95, 1, "", OK, 0),
 "540": ("Yeni Kaledonya", "fr", 97, 1, "30'dan fazla Kanak dili var.", OK, 1),
 "548": ("Vanuatu", "bi", 80, 1, "110'dan fazla yerel dil; İngilizce ve Fransızca da resmî.", OK, 0),
 "554": ("Yeni Zelanda", "en", 95, 1, "Maorice ve NZ işaret dili de resmî.", OK, 0),
 "570": ("Niue", "niu", 70, 1, "İngilizce de resmî.", OK, 1),
 "574": ("Norfolk Adası", "en", 95, 1, "Norfuk dili de resmî.", OK, 1),
 "580": ("Kuzey Mariana Adaları", "fil", 35, 0, "Çoğunluk dili yok; Çamorroca ve İngilizce de resmî.", OK, 1),
 "583": ("Mikronezya", "chk", 45, 0, "Çoğunluk dili yok; İngilizce ortak dil.", OK, 0),
 "584": ("Marshall Adaları", "mh", 98, 1, "", OK, 0),
 "585": ("Palau", "pau", 65, 1, "İngilizce de resmî.", OK, 0),
 "598": ("Papua Yeni Gine", "tpi", 70, 1, "840'tan fazla dille dünyanın en çok dilli ülkesi.", OK, 0),
 "612": ("Pitcairn Adaları", "en", 100, 1, "", OK, 1),
 "776": ("Tonga", "to", 98, 1, "", OK, 0),
 "882": ("Samoa", "sm", 99, 1, "", OK, 0),
 "876": ("Wallis ve Futuna", "fr", 80, 1, "Wallis ve Futuna dilleri günlük hayatta baskın.", OK, 1),
}

# ---------------------------------------------------------------- birleştir
mp = json.load(open(ROOT / "map_paths.json"))
feat = mp["f"]

missing = sorted(set(feat) - set(C))
extra = sorted(set(C) - set(feat))
if missing:
    print("HARİTADA VAR, VERİDE YOK:", [(k, feat[k]["n"]) for k in missing])
if extra:
    print("VERİDE VAR, HARİTADA YOK:", [(k, C[k][0]) for k in extra])
bad = sorted({c[1] for c in C.values()} - set(L))
if bad:
    print("TANIMSIZ DİL:", bad)
if missing or extra or bad:
    sys.exit(1)

bad_ids = sorted((set(MIX) | set(L2)) - set(C))
if bad_ids:
    print("MIX/L2'DE TANIMSIZ ÜLKE:", bad_ids)
    sys.exit(1)

# diaspora katmanını MIX'e karıştır: MIX'te olan dil dokunulmaz, kalanlar eklenir
added = 0
for cid, rows in DIASPORA.items():
    if cid not in C:
        print("DIASPORA'DA TANIMSIZ ÜLKE:", cid)
        sys.exit(1)
    cur = list(MIX.get(cid, []))
    have = {n for n, _ in cur}
    for name, pct in rows:
        if name not in have:
            cur.append((name, pct))
            have.add(name)
            added += 1
    MIX[cid] = sorted(cur, key=lambda r: -r[1])

# Takma adları veri çıkmadan önce kanonik ada çevir. Şimdiye kadar ALIAS
# yalnız konuşan sayılarını toplarken kullanılıyordu; data.json'a ham ad
# gidiyordu. Sonuç: sayfadaki "Filipince (Tagalog)" satırı dil kaydının adı
# olan "Filipince" ile eşleşmiyor, "Bildiğim diller" katmanı Filipinler'i ve
# Kuzey Mariana Adaları'nı sıfır sayıyordu. Aynı ada düşen iki satır olursa
# büyük pay kalır.
for table in (MIX, L2):
    for _cid, _rows in list(table.items()):
        merged = {}
        for name, pct in _rows:
            k = ALIAS.get(name, name)
            merged[k] = max(merged.get(k, 0), pct)
        table[_cid] = sorted(merged.items(), key=lambda r: -r[1])

# Bölge verisi -> ülke listesi. Bölgelere ayrılmış ülkelerde il/eyalet tabloları
# ülke listesinden zengindi: Nijerya'nın eyaletlerinde Fulaca %4,5, Kanuri
# %2,5, Tiv %1,8 vardı, ülke listesinde yalnız dört dil; Rusya'nın
# cumhuriyetlerindeki Kafkas ve Volga dilleri de ülke kartında görünmüyordu
# (tools/check-cldr.py buldu). Ülke listesinde olmayan dil, bölgelerin
# nüfusuyla ağırlıklandırılmış payıyla eklenir (%0,1 ve üzeri). Ülke
# listesinde zaten olan dile dokunulmaz: o rakam kendi kaynağından geliyor.
# İtalya ve Fransa'nın bölgesel dilleri de dâhil (Napolice, Oksitanca…):
# bölge katmanı onları zaten ev dili sayıyor, ülke düzeyi bununla tutarlı.
from subdiv import SUB, SUBPOP, US_FALLBACK
from_subs = []
for _cid in sorted({s.split("-", 1)[0] for s in SUB}):
    _sids = [s for s in SUBPOP if s.startswith(_cid + "-")]
    _total = sum(SUBPOP[s] for s in _sids)
    if not _total:
        continue
    _agg = {}
    for s in _sids:
        for name, pct in SUB.get(s) or (US_FALLBACK if _cid == "840" else MIX.get(_cid, [])):
            k = ALIAS.get(name, name)
            _agg[k] = _agg.get(k, 0) + SUBPOP[s] * pct / 100
    _cur = list(MIX.get(_cid, []))
    _have = {n for n, _ in _cur}
    for name, ppl in sorted(_agg.items(), key=lambda r: -r[1]):
        share = ppl / _total * 100
        if name in _have or share < 0.1:
            continue
        _cur.append((name, round(share, 1) if share >= 1 else round(share, 2)))
        from_subs.append((_cid, name, _cur[-1][1]))
    MIX[_cid] = sorted(_cur, key=lambda r: -r[1])

# Tutarlılık: bir dili konuşanların payı, o dili evde konuşanların payından
# küçük olamaz. İsveç'teki 95/85 çifti iki ayrı ölçü (konuşan / evde konuşan)
# ama Hırvatistan'da sıra tersine dönmüştü ve bu tanım gereği imkânsız.
bad_share = []
for _cid, (_tr, _lang, _pct, *_rest) in C.items():
    _nm = L[_lang][0] if _lang in L else None
    _m = dict(MIX.get(_cid, ()))
    if _nm and _nm in _m and _pct < _m[_nm] - 1e-9:
        bad_share.append((_cid, _tr, _pct, _m[_nm]))
if bad_share:
    print("KONUŞAN PAYI EVDEKİ PAYDAN KÜÇÜK:", bad_share)
    sys.exit(1)

no_pop = sorted(set(C) - set(POP))
if no_pop:
    print("NÜFUSU EKSİK ÜLKE:", [(i, C[i][0]) for i in no_pop])
    sys.exit(1)

countries = {}
for cid, (tr, lang, pct, maj, note, region, terr) in C.items():
    f = feat[cid]
    countries[cid] = {"n": tr, "en": f["n"], "l": lang, "p": pct, "m": maj,
                      "r": region, "t": terr, "pop": POP[cid],
                      "d": f["d"], "c": f["c"], "a": f["a"]}
    countries[cid]["re"] = i18n.REGION_EN.get(region, region)
    if note:
        countries[cid]["note"] = note
        if cid in i18n.NOTE_EN:
            countries[cid]["note_en"] = i18n.NOTE_EN[cid]
    if cid in MIX:
        countries[cid]["mix"] = [[n, p] for n, p in MIX[cid]]
    if cid in L2:
        countries[cid]["l2"] = [[n, p] for n, p in L2[cid]]
    # --- resmî dil katmanı
    # "o" hukuken resmî diller, yasal öncelik sırasıyla; yoksa fiilî dil
    # gelir ve "oj" düşer. "om" evin dilinin resmî listede hiç olmadığını
    # işaretler — haritanın asıl gösterdiği şey bu 23 ülke.
    off = OFFICIAL[cid] or DE_FACTO.get(cid, ())
    countries[cid]["o"] = list(off)
    countries[cid]["oj"] = 1 if OFFICIAL[cid] else 0
    if OFFICIAL[cid] and cid in DE_FACTO:      # resmî dilin yanında fiilî dil
        countries[cid]["od"] = list(DE_FACTO[cid])
    if off and lang not in off:
        countries[cid]["om"] = 1
    if cid in OFF_NOTE:
        countries[cid]["on"] = OFF_NOTE[cid]
        if cid in i18n.OFF_NOTE_EN:
            countries[cid]["on_en"] = i18n.OFF_NOTE_EN[cid]

# --- konuşan sayıları: ülke nüfusu × dil payı (bin kişi)
#     MIX ana dil paylarını, L2 ikinci dil paylarını verir. Diller MIX içinde
#     Türkçe adlarıyla geçtiği için eşleştirme ada göre yapılır.
by_name = {}
for slug, (tr, *_rest) in L.items():
    by_name.setdefault(tr, slug)
# Takma adlar da aynı dile bağlansın
for alt, canon in ALIAS.items():
    if canon not in by_name:
        sys.exit(f"ALIAS hedefi tanımsız: {alt} -> {canon}")
    by_name.setdefault(alt, by_name[canon])

speakers = {s: 0.0 for s in L}        # ana dil olarak
second = {s: 0.0 for s in L}          # ikinci dil olarak
where = {s: [] for s in L}            # [(cid, pay), …] — azınlık olduğu yerler dâhil

for cid, rows in MIX.items():
    pop = POP[cid]
    for name, pct in rows:
        slug = by_name.get(name)
        if slug is None:
            continue                   # 121 dilin dışında kalan yerel diller
        speakers[slug] += pop * pct / 100.0
        where[slug].append((cid, pct))
for cid, rows in L2.items():
    pop = POP[cid]
    for name, pct in rows:
        slug = by_name.get(name)
        if slug is not None:
            second[slug] += pop * pct / 100.0

# çoğunluk dili MIX satırında geçmiyorsa ülke indekste kaybolmasın
for cid, c in C.items():
    slug = c[1]
    if not any(i == cid for i, _ in where[slug]):
        where[slug].append((cid, c[2]))
        speakers[slug] += POP[cid] * c[2] / 100.0

# --- yazı sistemi: dilin kendi adındaki harflerden çıkarılıyor
# Elle 142 satır yazmak yerine endonimin Unicode blokları sayılıyor: veri
# zaten depoda duruyordu. Aşağıdaki eşleme Unicode blok adını yazı
# anahtarına çeviriyor; tutmayan birkaç durum SCRIPT_FIX'ten geliyor.
BLOCK = {"LATIN": "latn", "CYRILLIC": "cyrl", "ARABIC": "arab",
         "DEVANAGARI": "deva", "BENGALI": "beng", "GUJARATI": "gujr",
         "GURMUKHI": "guru", "ORIYA": "orya", "TAMIL": "taml",
         "TELUGU": "telu", "KANNADA": "knda", "MALAYALAM": "mlym",
         "SINHALA": "sinh", "MEETEI": "mtei", "THAI": "thai", "LAO": "laoo",
         "KHMER": "khmr", "MYANMAR": "mymr", "TIBETAN": "tibt",
         "CJK": "hani", "HIRAGANA": "jpan", "KATAKANA": "jpan",
         "HANGUL": "hang", "GREEK": "grek", "ARMENIAN": "armn",
         "GEORGIAN": "geor", "HEBREW": "hebr", "ETHIOPIC": "ethi",
         "THAANA": "thaa", "CANADIAN": "cans", "TIFINAGH": "tfng",
         "YI": "yiii", "OL": "olck"}


def script_of(slug, endonym):
    if slug in SCRIPT_FIX:
        return SCRIPT_FIX[slug]
    seen = Counter()
    for ch in endonym:
        if not ch.isalpha():
            continue
        try:
            first = unicodedata.name(ch).split()[0]
        except ValueError:
            continue
        if first in BLOCK:
            seen[BLOCK[first]] += 1
    if not seen:
        sys.exit(f"{slug} ({endonym}): yazı sistemi çıkarılamadı")
    return seen.most_common(1)[0][0]


langs = {}
for slug, (tr, endo, fam, grp) in L.items():
    ids = [cid for cid, c in C.items() if c[1] == slug]
    # Hiçbir ülkede çoğunluk olmayan ama ülke listelerinde geçen dil de kalır
    # (Svahili, Kenya ve Tanzanya'da ortak dil sayılınca böyle oldu).
    if not ids and slug not in REGIONAL and slug not in OFFICIAL_ONLY and not where[slug]:
        print("KULLANILMAYAN DİL:", slug, tr)
        continue
    rows = sorted(where[slug], key=lambda r: -POP[r[0]] * r[1])
    sc = script_of(slug, endo)
    langs[slug] = {"n": tr, "e": endo, "f": fam, "g": grp,
                   **({"x": 1} if fam in LEXIFIER else {}),
                   **({"oo": 1} if slug in OFFICIAL_ONLY else {}),
                   "sc": sc, "sg": SCRIPTS[sc][1],
                   **({"sc2": SCRIPT2[slug][0], "s2n": SCRIPT2[slug][1],
                       "s2e": i18n.SCRIPT2_EN.get(slug, SCRIPT2[slug][1])}
                      if slug in SCRIPT2 else {}),
                   "ne": i18n.LANG_EN.get(slug, tr),
                   "fe": i18n.FAM_EN.get(fam, fam),
                   "c": sum(1 for i in ids if not C[i][6]),
                   "t": sum(1 for i in ids if C[i][6]),
                   "s": round(speakers[slug]),
                   "s2": round(second[slug]),
                   "in": [[cid, pct] for cid, pct in rows]}

# ---------------------------------------------------------------- alt bölgeler
subs = {}
inner = {}
outer = {}
try:
    _sub = json.load(open(ROOT / "sub_paths.json"))
    sp = _sub["s"]
    inner = _sub.get("inner", {})      # ülke içi il sınırları (ayrı katman)
    outer = _sub.get("outer", {})      # bölgelerden türeyen ülke dış çeperi
except FileNotFoundError:
    sp = {}
    print("UYARI: sub_paths.json yok, alt bölge katmanı atlandı")
try:
    # bölgenin en kalabalık şehirleri (build_cities.py): [[ad, nüfus bin, İngilizce ad?], ...]
    cities = json.load(open(ROOT / "sub_cities.json"))
except FileNotFoundError:
    cities = {}
    if sp:
        print("UYARI: sub_cities.json yok, bölgelerde şehir listesi olmayacak")

if sp:
    from subdiv import SUB, NAME, SUBPOP, US_FALLBACK
    unknown = sorted(set(SUB) - set(sp))
    if unknown:
        print("SUBDIV'DE TANIMSIZ BÖLGE:", unknown[:12], f"({len(unknown)} adet)")
        sys.exit(1)
    for sid, g in sp.items():
        cid = g["p"]
        rows = SUB.get(sid)
        if rows is None:
            rows = US_FALLBACK if cid == "840" else MIX.get(cid, [])
        mix = sorted(rows, key=lambda r: -r[1])
        # bölgenin baskın dili: 121 dil listesinde karşılığı olan ilk satır
        top = next((by_name[n] for n, _ in mix if n in by_name), C[cid][1])
        tr_name = NAME.get(sid, g["n"])
        subs[sid] = {"n": tr_name, "ne": i18n.SUB_EN.get(f"{cid}-{tr_name}", tr_name),
                     "p": cid, "l": top, "d": g["d"],
                     "c": g["c"], "a": g["a"],
                     "mix": [[n, p] for n, p in mix]}
        if sid in SUBPOP:
            subs[sid]["pop"] = SUBPOP[sid]
        if cities.get(sid):
            subs[sid]["k"] = cities[sid]

    # dil -> alt bölge indeksi (süzgeçte bölgeleri de vurgulamak için)
    for slug, tr in ((s, v[0]) for s, v in L.items()):
        hits = [[sid, p] for sid, s in subs.items()
                for n, p in s["mix"] if n == tr]
        if hits and slug in langs:
            langs[slug]["sub"] = sorted(hits, key=lambda r: -r[1])

# --- ton basamakları ---------------------------------------------------------
# Aynı aile aynı renk demek, ama aynı renk aynı dil değil: bugün Brezilya ile
# Arjantin ayırt edilemiyor. Aile rengi korunup her dile bir açıklık basamağı
# veriliyor. Kaç basamak gerektiği ülke komşuluk grafiği aile içinde boyanarak
# bulunuyor: kara sınırı olan iki ülke aynı ailede asla aynı basamağa düşmüyor.
# Dokuz ailenin hiçbirinde dörtten fazlası gerekmiyor (en kalabalığı 26 dilli
# "Hint-Avrupa diğer" ve o da 4).
import collections as _co
import kinship

def tone_index(countries, langs):
    topo = json.load(open(HERE / "countries-50m.json"))
    arcs_of = {}
    for g in topo["objects"]["countries"]["geometries"]:
        cid = g.get("id")
        if not cid:
            continue
        st = arcs_of.setdefault(str(cid).zfill(3), set())
        polys = g["arcs"] if g["type"] == "MultiPolygon" else [g["arcs"]]
        for poly in polys:
            for ring in poly:
                for i in ring:
                    st.add(i if i >= 0 else ~i)
    owner = _co.defaultdict(set)
    for cid, st in arcs_of.items():
        for a in st:
            owner[a].add(cid)
    nb = _co.defaultdict(set)
    for cs in owner.values():
        if len(cs) >= 2:                      # paylaşılan yay = kara sınırı
            for x in cs:
                nb[x] |= (cs - {x})
    lang_of = {cid: c["l"] for cid, c in countries.items() if c.get("l") in langs}
    fam = {sl: langs[sl]["g"] for sl in langs}
    edges = _co.defaultdict(set)
    for a, ns in nb.items():
        la = lang_of.get(a)
        if not la:
            continue
        for b in ns:
            lb = lang_of.get(b)
            if lb and lb != la and fam[la] == fam[lb]:
                edges[la].add(lb)
                edges[lb].add(la)
    cnt = _co.Counter(lang_of.values())
    byfam = _co.defaultdict(list)
    for sl in langs:
        byfam[fam[sl]].append(sl)
    tones, worst = {}, 0
    for ls in byfam.values():
        order = sorted(ls, key=lambda x: (-cnt[x], -len(edges[x]), x))
        # Ailenin en çok ülkeye yayılan dört diline sabit ve ayrı basamak:
        # böylece İspanyolca, Fransızca, Portekizce ve İtalyanca dünyanın her
        # yerinde birbirinden ayrı okunuyor. Salt komşuluk boyaması bunu
        # garanti etmiyordu — İtalyanca ile İspanyolca komşu olmadığı için
        # aynı basamağa düşebiliyordu.
        for i, sl in enumerate(order[:4]):
            tones[sl] = i
        # Kalanlar komşuluk kısıtına göre: aynı ailede kara sınırı olan iki
        # ülke asla aynı basamağa düşmesin.
        for sl in order[4:]:
            taken = {tones[n] for n in edges[sl] if n in tones}
            k = 0
            while k in taken:
                k += 1
            tones[sl] = k
        worst = max(worst, max(tones[sl] for sl in ls) + 1)
    return tones, worst

_tones, _worst = tone_index(countries, langs)
for _sl, _k in _tones.items():
    langs[_sl]["ti"] = _k

out = {"w": mp["w"], "h": mp["h"], "grat": mp["grat"], "eq": mp["eq"], "frame": mp["frame"],
       "countries": countries, "langs": langs, "subs": subs,
       # Karşılıklı anlaşılırlık ağı: "kimlerle anlaşabilirsin" sorusu
       # dilin adı birebir eşleşiyor mu diye cevaplanamaz.
       "kin": kinship.build(),
       "inner": inner, "outer": outer,
       "groups": {k: {"n": v[0], "d": v[1],
                      "ne": i18n.GROUP_EN[k][0], "de": i18n.GROUP_EN[k][1]}
                  for k, v in GROUPS.items()},
       "scripts": {k: {"n": v[0], "g": v[1], "ne": i18n.SCRIPT_EN.get(k, v[0])}
                   for k, v in SCRIPTS.items()},
       "sgroups": {k: {"n": v[0], "d": v[1],
                       "ne": i18n.SGROUP_EN[k][0], "de": i18n.SGROUP_EN[k][1]}
                   for k, v in SCRIPT_GROUPS.items()},
       "tx": i18n.name_map({v[0]: i18n.LANG_EN.get(k, v[0]) for k, v in L.items()})}
json.dump(out, open(ROOT / "data.json", "w"), separators=(",", ":"), ensure_ascii=False)

print(f"  ton basamağı: en çok {_worst} · boyanan dil {len(_tones)}")
print(f"ülke/bölge: {len(countries)}  dil: {len(langs)}  "
      f"boyut: {len(json.dumps(out, ensure_ascii=False))/1024:.0f} KB")
cnt = Counter(L[c[1]][3] for c in C.values())
for g, (name, _) in GROUPS.items():
    print(f"  {g} {name}: {cnt[g]}")
top = sorted(langs.items(), key=lambda kv: -(kv[1]["c"] + kv[1]["t"]))[:12]
print("  en yaygın:", ", ".join(f"{v['n']} {v['c']}+{v['t']}" for _, v in top))
tops = sorted(langs.items(), key=lambda kv: -kv[1]["s"])[:12]
print("  en çok konuşan:", ", ".join(f"{v['n']} {v['s']/1000:.0f}mn" for _, v in tops))
print(f"  toplam nüfus: {sum(POP.values())/1e6:.2f} milyar  ·  "
      f"ana dili sayılan: {sum(v['s'] for v in langs.values())/1e6:.2f} milyar")
print("  çoğunluk dili olmayan:", sum(1 for c in C.values() if not c[3]))
print(f"  dil dağılımı olan: {len(MIX)}/{len(C)}  ·  ikinci dil verisi olan: {len(L2)}/{len(C)}")
print(f"  diaspora katmanı: {len(DIASPORA)} ülkeye {added} satır eklendi  ·  "
      f"toplam MIX satırı: {sum(len(v) for v in MIX.values())}")
print(f"  bölge verisinden ülke listelerine: {len(from_subs)} satır, "
      f"{len({c for c, _, _ in from_subs})} ülke")
tr_in = langs["tr"]["in"]
print("  Türkçe:", ", ".join(f"{countries[i]['n']} %{p}" for i, p in tr_in))
eksik = sorted(set(C) - set(MIX))
if eksik:
    print("  dağılımı olmayan:", ", ".join(C[i][0] for i in eksik))

# --- yeni katmanlar
sc_cnt = Counter(SCRIPTS[langs[c[1]]["sc"]][1] for c in C.values())
print("  yazı sistemi:", ", ".join(
    f"{SCRIPT_GROUPS[g][0]} {sc_cnt[g]}" for g, _ in
    sorted(SCRIPT_GROUPS.items(), key=lambda kv: -sc_cnt[kv[0]])))
print(f"  iki yazılı dil: {len(SCRIPT2)}  ·  ayrı yazı: {len(set(langs[s]['sc'] for s in langs))}")
off_cnt = Counter(countries[i]["o"][0] for i in countries if countries[i]["o"])
print(f"  hukuken resmî dili olmayan: {sum(1 for i in countries if not countries[i]['oj'])}"
      f"  ·  evin dili resmî olmayan: {sum(1 for i in countries if countries[i].get('om'))}")
print("  en çok resmî olan:", ", ".join(
    f"{langs[s]['n']} {n}" for s, n in off_cnt.most_common(8)))
