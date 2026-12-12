"""Göçmen ve azınlık toplulukları — ana MIX tablosunun altındaki ince kuyruk.

MIX tablosu ülkelerin baskın dillerini verir ve pratikte ~%1'in altındaki
toplulukları dışarıda bırakır. Oysa Belçika'daki ya da İsveç'teki Türkçe gibi
pek çok topluluk tam da o eşiğin altında kalır. Bu tablo onları ekler.

Değerler: dili evde konuşan kişilerin ülke nüfusuna oranı (yüzde). Köken/soy
sayısı değil — ikinci kuşakta dil kaybı olduğu için ikisi farklıdır. Kaynak:
ulusal nüfus sayımlarının dil soruları (Kanada, Avustralya, ABD ACS, İsviçre,
Yeni Zelanda), Eurostat göç istatistikleri ve ülke bazlı topluluk tahminleri.
MIX'te zaten bulunan bir dil buradan tekrar eklenmez.
"""

DIASPORA = {
    # ------------------------------------------------- Güneydoğu / Doğu Asya
    # Tayland tabloda hiç yoktu: Burmalı göçmen işçiler ülkedeki en büyük
    # yabancı topluluk (belgeli ~2,3 milyon, tahminler 3–4 milyona çıkıyor).
    # 71,7 milyonluk nüfusta alt uçtan %3,2. Kamboçya ve Laos'tan gelenler de
    # yüz binlerle ölçülüyor.
    "764": [  # Tayland
        ("Birmanca", 3.2), ("Khmerce", 0.8), ("Laoca", 0.4),
    ],
    # Malezya da yoktu. Yabancı işgücü 2–3 milyon; en büyük grup Endonezyalılar,
    # ardından Bangladeşliler ve Nepalliler. Malayca ve Mandarin zaten MIX'te.
    "458": [  # Malezya
        ("Endonezce", 4.5), ("Nepalce", 1.4), ("Bengalce", 1.2), ("Birmanca", 0.5),
    ],
    # ------------------------------------------------------------ Güney Amerika
    # Şili'ye 2017 sonrası Haiti göçü: ~180 bin kişi, 19,8 milyonluk nüfusta
    # %0,9. Venezuelalılar daha kalabalık ama onlar da İspanyolca konuşuyor,
    # yani haritada bir fark yaratmıyor.
    "152": [  # Şili
        ("Haiti Kreolcesi", 0.9),
    ],
    # ---------------------------------------------------------- Batı Avrupa
    # Mikrozensus 2024, tablo 12211-40: evde vorwiegend konuşulan dil, özel
    # hanelerde 82,8 milyon kişi; %0,05 üstündeki ayrı satırlar. Farsça satırı
    # Darice'yi de kapsıyor; Afganistan doğumluların 239 bini Darice, kalan
    # 203 bin Farsça sayıldı. "Chinesisch" Mandarin'e yazıldı (151 binin 134
    # bini Çin doğumlu). Eski kaynaksız satırlardan Filipince ve toplu
    # Sırp-Hırvatça düştü; tablo Sırpça, Hırvatça, Boşnakça'yı ayrı veriyor.
    "276": [  # Almanya
        ("Arapça", 1.72), ("İngilizce", 1.26), ("Romence", 0.92), ("Ukraynaca", 0.86),
        ("Arnavutça", 0.76), ("Kürtçe", 0.71), ("İtalyanca", 0.58), ("Hırvatça", 0.46),
        ("İspanyolca", 0.42), ("Yunanca", 0.37), ("Sırpça", 0.33), ("Boşnakça", 0.3),
        ("Bulgarca", 0.29), ("Darice", 0.29), ("Farsça", 0.25), ("Macarca", 0.24),
        ("Fransızca", 0.23), ("Portekizce", 0.22), ("Vietnamca", 0.19),
        ("Mandarin Çincesi", 0.18), ("Urduca", 0.13), ("Hintçe", 0.1),
        ("Makedonca", 0.1), ("Felemenkçe", 0.1), ("Peştuca", 0.07),
    ],
    "250": [  # Fransa
        # Kürtçe Almanya'dan sonraki en büyük topluluk (150–240 bin) olmasına
        # rağmen tabloda hiç yoktu; Fransa'ya bakan biri haritada sıfır
        # görüyordu. 150 bin alt uçtan alındı.
        ("Berberice", 1.5), ("Almanca", 0.6), ("İspanyolca", 0.6),
        ("Kürtçe", 0.2),
        ("Türkçe", 0.6), ("İtalyanca", 0.5), ("Mandarin Çincesi", 0.4),
        ("Romence", 0.3), ("Vietnamca", 0.3), ("Ermenice", 0.3), ("İngilizce", 0.3),
        ("Lehçe", 0.2), ("Rusça", 0.2), ("Tamilce", 0.2), ("Volofça", 0.2),
        ("Lingala", 0.2), ("Haiti Kreolcesi", 0.2),
    ],
    "056": [  # Belçika
        ("Arapça", 4), ("İtalyanca", 1.5), ("Berberice", 1.5),
        ("Türkçe", 1.3), ("Lehçe", 0.7), ("Romence", 0.6), ("İngilizce", 0.5),
        ("İspanyolca", 0.5), ("Portekizce", 0.3), ("Lingala", 0.3),
        ("Rusça", 0.3), ("Kürtçe", 0.3), ("Yunanca", 0.2),
    ],
    "528": [  # Hollanda
        ("Arapça", 1.5), ("Berberice", 1.2), ("İngilizce", 1),
        ("Lehçe", 0.7), ("Ukraynaca", 0.5), ("Sranan Tongo", 0.5),
        ("Almanca", 0.4), ("Papiamentu", 0.3), ("Mandarin Çincesi", 0.2),
        ("Kürtçe", 0.4), ("Endonezce", 0.2), ("Somalice", 0.1),
    ],
    "756": [  # İsviçre
        ("İngilizce", 5.4), ("Portekizce", 3.5), ("Arnavutça", 3.1),
        ("Sırp-Hırvatça", 2.5), ("İspanyolca", 2.4), ("Türkçe", 0.9),
        ("Tamilce", 0.5), ("Arapça", 0.4), ("Rusça", 0.3), ("Kürtçe", 0.2),
    ],
    "040": [  # Avusturya
        ("Romence", 1.2), ("Macarca", 1), ("Ukraynaca", 0.9), ("Lehçe", 0.7),
        ("Arapça", 0.6), ("İngilizce", 0.5), ("Slovakça", 0.5), ("Bulgarca", 0.4),
        ("Farsça", 0.3), ("Kürtçe", 0.3), ("Slovence", 0.2), ("Çekçe", 0.2),
    ],
    # İngiltere ve Galler 2021 sayımı, TS024 ana dil (3 yaş üstü 57,7 milyon,
    # Birleşik Krallık nüfusunun %89'u; İskoçya ve Kuzey İrlanda bu tabloda
    # yok). %0,05 üstündeki tek-dil satırları. "Diğer Çince" (%0,2) Mandarin
    # mi Kantonca mı belli olmadığı için eklenmedi.
    "826": [  # Birleşik Krallık
        ("Romence", 0.82), ("Pencapça", 0.5), ("Urduca", 0.47), ("Portekizce", 0.39),
        ("İspanyolca", 0.37), ("Arapça", 0.35), ("Bengalce", 0.35),
        ("Gucaratça", 0.33), ("İtalyanca", 0.28), ("Tamilce", 0.22),
        ("Fransızca", 0.21), ("Litvanca", 0.21), ("Türkçe", 0.2), ("Bulgarca", 0.19),
        ("Rusça", 0.16), ("Farsça", 0.15), ("Macarca", 0.15), ("Yunanca", 0.13),
        ("Nepalce", 0.13), ("Kürtçe", 0.12), ("Malayalam", 0.11), ("Somalice", 0.11),
        ("Filipince", 0.11), ("Kantonca", 0.1), ("Arnavutça", 0.09), ("Hintçe", 0.09),
        ("Slovakça", 0.09), ("Peştuca", 0.08), ("Almanca", 0.08), ("Letonca", 0.07),
        ("Telugu", 0.05), ("Mandarin Çincesi", 0.05), ("Çekçe", 0.05),
    ],
    "372": [  # İrlanda
        ("Ukraynaca", 1.3), ("Romence", 0.9), ("Litvanca", 0.6),
        ("Portekizce", 0.5), ("İspanyolca", 0.5), ("Letonca", 0.4),
        ("Fransızca", 0.4), ("Hintçe", 0.3), ("Arapça", 0.3),
        ("Mandarin Çincesi", 0.2), ("İtalyanca", 0.2),
    ],
    "442": [  # Lüksemburg
        ("İngilizce", 8), ("İtalyanca", 3), ("Sırp-Hırvatça", 1.5),
        ("İspanyolca", 1), ("Romence", 1), ("Lehçe", 0.8),
    ],
    # ---------------------------------------------------------- Kuzey Avrupa
    "752": [  # İsveç
        ("Sırp-Hırvatça", 1), ("Kürtçe", 0.9), ("Türkçe", 0.9), ("Lehçe", 0.9),
        ("Farsça", 0.8), ("Somalice", 0.7), ("Süryanice", 0.6),
        ("İspanyolca", 0.6), ("İngilizce", 0.5), ("Tigrinya", 0.4),
        ("Ukraynaca", 0.4), ("Romence", 0.3), ("Darice", 0.3), ("Arnavutça", 0.3),
    ],
    "208": [  # Danimarka
        ("Lehçe", 0.9), ("Romence", 0.7), ("İngilizce", 0.6), ("Ukraynaca", 0.5),
        ("Almanca", 0.4), ("Somalice", 0.3), ("Farsça", 0.3),
        ("Sırp-Hırvatça", 0.3), ("Litvanca", 0.2), ("Urduca", 0.2),
    
        ("Kürtçe", 0.2),
    ],
    "578": [  # Norveç
        ("Ukraynaca", 1.2), ("İngilizce", 0.9), ("Litvanca", 0.8), ("Arapça", 0.8),
        ("İsveççe", 0.7), ("Somalice", 0.5), ("Farsça", 0.4), ("Tigrinya", 0.4),
        ("Urduca", 0.4), ("Rusça", 0.3), ("Vietnamca", 0.3), ("Türkçe", 0.2),
    ],
    "246": [  # Finlandiya
        ("Estonca", 0.9), ("Ukraynaca", 0.7), ("İngilizce", 0.5),
        ("Somalice", 0.5), ("Kürtçe", 0.3), ("Farsça", 0.3),
        ("Mandarin Çincesi", 0.2), ("Vietnamca", 0.2), ("Türkçe", 0.1),
    ],
    "352": [("Lehçe", 5.5), ("Litvanca", 0.8), ("İngilizce", 2), ("Filipince", 0.5)],  # İzlanda
    # ---------------------------------------------------------- Güney Avrupa
    "380": [  # İtalya
        ("Arnavutça", 0.7), ("Almanca", 0.6), ("Ukraynaca", 0.4),
        ("Mandarin Çincesi", 0.4), ("İspanyolca", 0.4), ("Bengalce", 0.3),
        ("Filipince", 0.3), ("Sırp-Hırvatça", 0.2), ("Fransızca", 0.2),
        ("Rusça", 0.2), ("Pencapça", 0.2), ("Türkçe", 0.05),
    ],
    "724": [  # İspanya
        ("Arapça", 1.8), ("Romence", 1.2), ("İngilizce", 0.8), ("Berberice", 0.5),
        ("Fransızca", 0.5), ("İtalyanca", 0.5), ("Ukraynaca", 0.5),
        ("Mandarin Çincesi", 0.4), ("Almanca", 0.3), ("Portekizce", 0.3),
        ("Bulgarca", 0.3), ("Rusça", 0.3),
    ],
    "620": [  # Portekiz
        ("Ukraynaca", 0.6), ("İngilizce", 0.5), ("Fransızca", 0.3),
        ("Romence", 0.3), ("Nepalce", 0.3), ("Hintçe", 0.2), ("Bengalce", 0.2),
        ("Mandarin Çincesi", 0.2), ("Cabo Verde Kreolcesi", 0.4),
    ],
    "300": [  # Yunanistan
        ("Romanca", 1.5), ("Türkçe", 1), ("Rusça", 0.4), ("Romence", 0.4),
        ("Bulgarca", 0.3), ("Gürcüce", 0.3), ("Urduca", 0.3), ("Arapça", 0.3),
        ("Makedonca", 0.2), ("İngilizce", 0.3),
    ],
    "196": [("İngilizce", 5), ("Romence", 3), ("Rusça", 3), ("Filipince", 1.5), ("Bulgarca", 1.5)],  # Kıbrıs
    "470": [("İngilizce", 60), ("İtalyanca", 20), ("Arapça", 1), ("Filipince", 0.6)],  # Malta
    # ---------------------------------------------------------- Orta/Doğu Avrupa
    "203": [  # Çekya
        ("Vietnamca", 0.7), ("Rusça", 0.5), ("Lehçe", 0.4), ("Romence", 0.3),
        ("Bulgarca", 0.3), ("Almanca", 0.2), ("Moğolca", 0.1),
    ],
    "616": [("Belarusça", 0.3), ("Rusça", 0.3), ("Almanca", 0.3), ("Kaşubca", 0.3)],  # Polonya
    "348": [("Romence", 1.3), ("Almanca", 1), ("Romanca", 2), ("Slovakça", 0.3)],  # Macaristan
    "703": [("Macarca", 8), ("Romanca", 2), ("Çekçe", 0.6), ("Ukraynaca", 0.5)],  # Slovakya
    "642": [("Macarca", 6), ("Romanca", 3), ("Almanca", 0.2), ("Türkçe", 0.1)],  # Romanya
    "100": [("Romanca", 5), ("Rusça", 0.3), ("Ukraynaca", 0.3)],  # Bulgaristan
    # ---------------------------------------------------------- Kuzey Amerika
    "840": [  # ABD
        ("Hintçe", 0.35), ("Vietnamca", 0.5), ("Arapça", 0.4), ("Fransızca", 0.4),
        ("Korece", 0.35), ("Rusça", 0.35), ("Portekizce", 0.3), ("Almanca", 0.3),
        ("Urduca", 0.25), ("İtalyanca", 0.2), ("Lehçe", 0.15), ("Japonca", 0.15),
        ("Farsça", 0.15), ("Kantonca", 0.3), ("Amharca", 0.1), ("Ermenice", 0.1),
        ("Yunanca", 0.1), ("Bengalce", 0.1), ("Pencapça", 0.1), ("Ukraynaca", 0.1),
        ("Türkçe", 0.06), ("Somalice", 0.06), ("Navaho", 0.05),
        # ACS 2019–2023 5 yıllık, tablo B16001 (evde konuşulan dil, 5 yaş üstü
        # 313,4 milyon): %0,05 eşiğinin üstünde olup listede olmayan tek-dil
        # satırları. Haiti Kreolcesi 911 bin, Telugu 473 bin, Gucaratça 453 bin,
        # Tamilce 328 bin, Sırp-Hırvatça 250 bin, Hmong 236 bin, İbranice 222
        # bin, Khmerce 195 bin. "Yoruba, Twi, İgbo…" gibi gruplanmış satırlar
        # bu tabloda bölünemiyor, eklenmedi.
        ("Haiti Kreolcesi", 0.29), ("Telugu", 0.15), ("Gucaratça", 0.14),
        ("Tamilce", 0.1), ("Sırp-Hırvatça", 0.08), ("Miao dilleri", 0.07),
        ("İbranice", 0.07), ("Khmerce", 0.06),
    ],
    # 2021 sayımı, evde en sık konuşulan dil, tek yanıtlar (StatCan
    # 98-10-0200, 36,6 milyon); %0,05 üstündeki diller. Farsça satırı İran
    # Farsçası ile belirtilmemiş Farsçanın toplamı; Süryanice satırı Asur ve
    # Keldani Yeni Aramicesi. Sırp-Hırvatça sayımda dillerine bölünmüş:
    # Sırpça %0,08 eklendi, Hırvatça (%0,04) eşiğin altında kaldı.
    "124": [  # Kanada
        ("Kantonca", 1.07), ("İspanyolca", 0.87), ("Arapça", 0.78),
        ("Filipince", 0.75), ("Urduca", 0.43), ("Farsça", 0.39), ("Rusça", 0.34),
        ("Korece", 0.34), ("Portekizce", 0.32), ("Vietnamca", 0.32), ("Tamilce", 0.31),
        ("Gucaratça", 0.25), ("Hintçe", 0.25), ("İtalyanca", 0.25), ("Almanca", 0.24),
        ("Lehçe", 0.18), ("Bengalce", 0.15), ("Romence", 0.13), ("Malayalam", 0.1),
        ("Darice", 0.1), ("Yunanca", 0.1), ("Sırpça", 0.08), ("Ukraynaca", 0.08),
        ("Türkçe", 0.08), ("Somalice", 0.07), ("İnuktitut", 0.07), ("Tigrinya", 0.06),
        ("Haiti Kreolcesi", 0.06), ("Süryanice", 0.06), ("Ermenice", 0.06),
        ("Ilocano", 0.05), ("Telugu", 0.05), ("Nepalce", 0.05), ("Japonca", 0.05),
    ],
    # ---------------------------------------------------------- Okyanusya
    # 2021 sayımı, G13 evde kullanılan dil (ABS, 25,4 milyon; %5,7 yanıtsız).
    # Filipince = Tagalog + Filipino satırları. Avustralya yerli dilleri
    # (%0,31) tabloda tek satır, dile bölünemediği için eklenmedi.
    "036": [  # Avustralya
        ("Pencapça", 0.94), ("Yunanca", 0.9), ("İtalyanca", 0.9), ("Filipince", 0.87),
        ("Hintçe", 0.78), ("İspanyolca", 0.67), ("Nepalce", 0.52), ("Korece", 0.45),
        ("Urduca", 0.44), ("Tamilce", 0.38), ("Sinhalca", 0.34), ("Gucaratça", 0.32),
        ("Malayalam", 0.31), ("Endonezce", 0.29), ("Farsça", 0.29),
        ("Fransızca", 0.28), ("Almanca", 0.28), ("Bengalce", 0.28),
        ("Portekizce", 0.26), ("Tayca", 0.26), ("Makedonca", 0.26), ("Türkçe", 0.26),
        ("Japonca", 0.23), ("Sırpça", 0.23), ("Rusça", 0.22), ("Hırvatça", 0.21),
        ("Afrikaanca", 0.19), ("Samoaca", 0.19), ("Lehçe", 0.18), ("Khmerce", 0.16),
    ],
    "554": [  # Yeni Zelanda
        ("Hintçe", 1.7), ("Fransızca", 1.2), ("Filipince", 1.1), ("Tongaca", 0.7),
        ("Afrikaanca", 0.7), ("Pencapça", 0.7), ("Almanca", 0.7), ("Korece", 0.6),
        ("İspanyolca", 0.5), ("Japonca", 0.5), ("Kantonca", 0.5), ("Arapça", 0.2),
    ],
    # ---------------------------------------------------------- Körfez ve Ortadoğu
    "784": [  # BAE
        ("Bengalce", 7), ("İngilizce", 5), ("Telugu", 2), ("Tamilce", 2),
        ("Farsça", 1.5), ("Nepalce", 1), ("Peştuca", 1), ("Sinhalca", 1),
        ("Mandarin Çincesi", 0.5),
    ],
    "634": [("Bengalce", 8), ("Malayalam", 5), ("İngilizce", 4), ("Tamilce", 2), ("Sinhalca", 1)],  # Katar
    "414": [("Malayalam", 5), ("İngilizce", 3), ("Tamilce", 2), ("Farsça", 1), ("Nepalce", 1), ("Sinhalca", 1)],  # Kuveyt
    "048": [("Bengalce", 5), ("Malayalam", 3), ("İngilizce", 3), ("Tamilce", 2), ("Nepalce", 1)],  # Bahreyn
    "512": [("Bengalce", 5), ("Malayalam", 3), ("İngilizce", 3), ("Hintçe", 2), ("Filipince", 1)],  # Umman
    "682": [("Bengalce", 4), ("Hintçe", 3), ("İngilizce", 3), ("Malayalam", 2), ("Endonezce", 1), ("Amharca", 1), ("Nepalce", 1)],  # Suudi Arabistan
    "376": [("Fransızca", 2), ("İngilizce", 2), ("Amharca", 1.3), ("İspanyolca", 1), ("Romence", 0.5), ("Ukraynaca", 0.5), ("Gürcüce", 0.5), ("Türkçe", 0.1)],  # İsrail
    "792": [  # Türkiye — Suriyeliler MIX'teki Arapça payında; aşağısı diğer topluluklar
        ("Zazaca", 1), ("Çerkesçe", 0.5), ("Boşnakça", 0.3), ("Farsça", 0.3),
        ("Rusça", 0.25), ("Darice", 0.25), ("Gürcüce", 0.2), ("Lazca", 0.2),
        ("Ukraynaca", 0.15), ("Azerbaycanca", 0.15), ("Türkmence", 0.1),
        ("Özbekçe", 0.1), ("Ermenice", 0.1), ("Peştuca", 0.05), ("Rumca", 0.02),
    ],
    # 2022 sonrası Rus/Ukrayna göçünün belirgin olduğu ülkeler
    "268": [("Rusça", 2.5), ("Ukraynaca", 0.3), ("Osetçe", 0.3), ("Abhazca", 0.2)],  # Gürcistan
    "688": [("Arnavutça", 1), ("Rusça", 0.7), ("Slovakça", 0.7), ("Hırvatça", 0.5), ("Romence", 0.4)],  # Sırbistan
    "499": [("Rusça", 1.5), ("Ukraynaca", 0.5), ("Romanca", 1)],  # Karadağ
    "191": [("Ukraynaca", 0.3), ("Romanca", 0.4), ("Boşnakça", 0.5)],  # Hırvatistan
    "233": [("Ukraynaca", 2.5), ("İngilizce", 1), ("Fince", 0.5)],  # Estonya
    "428": [("Ukraynaca", 2), ("Belarusça", 1.5), ("Lehçe", 1.5)],  # Letonya
    "440": [("Ukraynaca", 2.5), ("Belarusça", 1.5), ("İngilizce", 0.6)],  # Litvanya
    "498": [("Romanca", 1), ("Bulgarca", 1.5), ("İngilizce", 0.4)],  # Moldova
    "051": [("Yezidice", 1), ("Ukraynaca", 0.2), ("Farsça", 0.1)],  # Ermenistan
    # ---------------------------------------------------------- Avrasya / Asya
    "643": [  # Rusya
        ("Ukraynaca", 1), ("Çuvaşça", 0.7), ("Özbekçe", 0.7), ("Tacikçe", 0.6),
        ("Avarca", 0.5), ("Ermenice", 0.5), ("Azerbaycanca", 0.5), ("Yakutça", 0.3),
        ("Kırgızca", 0.3), ("Almanca", 0.1), ("Korece", 0.05), ("Türkçe", 0.05),
    ],
    "398": [("Ukraynaca", 0.7), ("Uygurca", 0.7), ("Korece", 0.5), ("Tatarca", 0.5), ("Azerbaycanca", 0.5), ("Almanca", 0.4), ("Türkçe", 0.1)],  # Kazakistan
    "392": [("Vietnamca", 0.4), ("İngilizce", 0.2), ("Portekizce", 0.2), ("Filipince", 0.2), ("Nepalce", 0.1), ("Endonezce", 0.1)],  # Japonya
    "410": [("Mandarin Çincesi", 1), ("Vietnamca", 0.5), ("Tayca", 0.3), ("İngilizce", 0.3), ("Özbekçe", 0.1), ("Filipince", 0.1)],  # Güney Kore
    "702": [("Hintçe", 1), ("Filipince", 3), ("Bengalce", 3), ("Endonezce", 1), ("Japonca", 0.6), ("Korece", 0.4)],  # Singapur
    "344": [("İngilizce", 4), ("Filipince", 2), ("Endonezce", 2), ("Nepalce", 0.3)],  # Hong Kong
    # ---------------------------------------------------------- Afrika
    "710": [("Sesotho", 8), ("Sitsonga", 4), ("Sivenda", 2), ("Portekizce", 0.6), ("Şonaca", 1.5), ("Fransızca", 0.2)],  # Güney Afrika
    "504": [("Berberice", 26), ("Fransızca", 1), ("İspanyolca", 0.3)],  # Fas
    "012": [("Berberice", 15), ("Fransızca", 1)],  # Cezayir
}
