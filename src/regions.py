#!/usr/bin/env python3
"""Hangi ülkelerin hangi alt bölgelere bölündüğü ve bölge kimliklerinin kuralı.

build_subs.py sınırları, build_cities.py şehirleri bu kurala göre bölgelere
bağlıyor. İkisi aynı kimliği üretmezse şehirler yanlış bölgeye düşer; bu yüzden
kural tek yerde duruyor.
"""

WANT = {
    "CAN": ("124", "self"), "USA": ("840", "self"), "CHE": ("756", "self"),
    "BEL": ("056", "self"), "ESP": ("724", "region"), "GBR": ("826", "nation"),
    "IND": ("356", "self"), "ITA": ("380", "region"), "TUR": ("792", "self"),
    "UKR": ("804", "self"), "FIN": ("246", "self"), "BOL": ("068", "self"),
    # 0.7.0'da eklendi. Brezilya bilerek dışarıda: 27 eyaletin hepsinde
    # Portekizce ~%98, yani 2389 nokta karşılığında tek renkli bir yüzey.
    "RUS": ("643", "self"), "CHN": ("156", "self"), "NGA": ("566", "self"),
    "ZAF": ("710", "self"), "FRA": ("250", "region"), "DEU": ("276", "self"),
}

# Natural Earth admin-1'de Kırım ve Sivastopol Rusya'ya bağlı görünüyor.
# Bu depo sınırlarda taraf tutmuyor (bkz. README): ülke katmanı Natural
# Earth 1:50m'i olduğu gibi çiziyor, alt bölge katmanı da bu iki birimi
# hiç almıyor. Böylece bölge kipine geçmek yarımadanın hangi ülkeye ait
# sayıldığını değiştirmiyor — 0.6.1'deki davranış birebir korunuyor.
# Paracel (Xisha) Adaları da aynı sebeple dışarıda: Çin, Vietnam ve Tayvan
# talep ediyor, üzerinde yerleşik nüfus yok.
SKIP = {("RUS", "Crimea"), ("RUS", "Sevastopol"), ("CHN", "Paracel Islands")}

GBR_NATION = {
    "Northern Ireland": "Kuzey İrlanda",
    "West Wales and the Valleys": "Galler", "East Wales": "Galler",
    "Eastern": "İskoçya", "North Eastern": "İskoçya",
    "South Western": "İskoçya", "Highlands and Islands": "İskoçya",
}


def region_key(p):
    """Natural Earth admin-1 özellikleri -> (ülke kodu, bölge adı), ya da None.

    Bölge kimliği f"{ülke kodu}-{bölge adı}". İspanya, İtalya ve Fransa'da
    iller tek tek değil "region" alanına göre birleştiriliyor; Birleşik
    Krallık'ta dört ülkesine.
    """
    iso3 = p.get("adm0_a3")
    if iso3 not in WANT:
        return None
    cid, mode = WANT[iso3]
    name = p.get("name") or p.get("name_en") or ""
    if (iso3, name) in SKIP:
        return None
    if mode == "region":
        key = p.get("region")
    elif mode == "nation":
        key = GBR_NATION.get(p.get("region"), "İngiltere")
    else:
        key = name
    return (cid, key) if key else None
