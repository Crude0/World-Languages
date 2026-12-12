#!/usr/bin/env python3
"""Veri kapsamı geri gitmesin diye CI'da koşan eşik denetimi.

audit-data.py ve check-cldr.py iş listesi çıkarıyor; bu betik yalnızca iki
sayının kötüleşmesine izin vermiyor:

  1. Hiçbir dile atanmamış nüfus (ülke listesinin toplamı %100'ün altında
     kaldığı kadar). 12 Aralık 2026'da 176,0 milyon (audit-data.py küçük
     açıkları saymadığı için daha az diyor; Kenya'da Svahili'nin ikinci dile
     geçmesi 5,7 milyon ekledi, gerçek bir açık). Göç alan dört ülkenin sayım
     tabloları 174,7 milyona indirdi, eşik 175'e çekildi. Endonezya'nın 2010
     sayımının 35 dil grubu 141,9 milyona, Etiyopya'nın 2007 sayımı 130,1 milyona,
     Kenya'nın küçük grupları 126,2 milyona, Benin'in 2002 sayımı 124,2 milyona,
     Gana, Vietnam, Zambiya, Mali ve Burkina Faso sayımları 89,7 milyona indirdi,
     eşik 90. Eşik, veri iyileştikçe aşağı çekilmeli; yukarı çekmek gerekiyorsa
     sebebi commit'e yazılmalı.
  2. Dil tablosunda olup hiçbir ülkeye ya da bölgeye bağlı olmayan diller.
     Yalnız Latince bilerek böyle (resmî dil, ev dili değil).

Kullanım: python3 tools/guard-data.py   (data.json gerekir: make data)
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent.parent
MAX_UNASSIGNED_MN = 90          # milyon kişi
ORPHAN_OK = {"la"}               # bağlanmamış olabilecek diller
# Kaynağı hiç olmadığı için bilerek atanmamış bırakılan ülkeler: eşiğe sayılmaz,
# ayrıca yazdırılır. Kaynak bulunursa buradan çıkarılmalı.
KNOWN_GAPS = {"834": "Tanzanya: sayım dil ve etnik köken sormuyor"}

D = json.load(open(HERE / "data.json", encoding="utf-8"))
C, L = D["countries"], D["langs"]

gap = lambda c: c["pop"] * max(0.0, 100 - sum(p for _, p in c.get("mix", []))) / 100 / 1000
unassigned = sum(gap(c) for cid, c in C.items() if cid not in KNOWN_GAPS)   # milyon
orphans = sorted(k for k, l in L.items()
                 if not l.get("in") and not l.get("sub") and k not in ORPHAN_OK)

fail = []
print(f"atanmamış nüfus: {unassigned:.1f} mn (eşik {MAX_UNASSIGNED_MN} mn)")
for cid, why in KNOWN_GAPS.items():
    print(f"  bilinen boşluk, sayılmadı: {gap(C[cid]):.1f} mn · {why}")
if unassigned > MAX_UNASSIGNED_MN:
    fail.append(f"atanmamış nüfus eşiği aştı: {unassigned:.1f} > {MAX_UNASSIGNED_MN} mn")
print(f"bağlanmamış dil: {len(orphans)}")
if orphans:
    fail.append("hiçbir ülkeye bağlı olmayan dil: " + ", ".join(f"{k} ({L[k]['n']})" for k in orphans))

for f in fail:
    print(f"::error::{f}")
sys.exit(1 if fail else 0)
