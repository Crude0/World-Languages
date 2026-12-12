#!/usr/bin/env python3
"""Natural Earth yerleşim yerleri -> her alt bölgenin en kalabalık şehirleri.

Şehirler bölgelere adla değil konumla bağlanıyor. Natural Earth'ün şehir
dosyası Fransa'da hâlâ 2016 öncesi bölge adlarını taşıyor (Rhône-Alpes,
Midi-Pyrénées); haritadaki bölgeler ise yeniler (Auvergne-Rhône-Alpes,
Occitanie). Adla eşleştirme orada sessizce boş kalırdı. "Nokta hangi bölgenin
poligonunun içinde" sorusu her ülkede aynı biçimde çalışıyor.

Kıyıdaki birkaç şehrin noktası 1:10m kıyı çizgisinin hemen dışına düşüyor;
onlar NEAR derece içindeki en yakın bölgeye veriliyor. Daha uzaktakiler hiçbir
bölgeye verilmiyor: Kırım'daki şehirler, yarımada bölge katmanında olmadığı
için (bkz. regions.SKIP) Herson'a ya da Krasnodar'a düşmemeli.

Girdi:  ne_admin1_10m.json (build_subs.py indiriyor)
        ne_populated_places_10m.json (yoksa bu betik indiriyor, ~19 MB)
Çıktı:  sub_cities.json  {bölge kimliği: [[ad, nüfus (bin), İngilizce ad?], ...]}
"""
import json
import os
import pathlib
import shutil
import sys
import urllib.request
from collections import defaultdict
from regions import region_key

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
ADMIN1 = ROOT / "ne_admin1_10m.json"
SRC = ROOT / "ne_populated_places_10m.json"
URL = ("https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/"
       "geojson/ne_10m_populated_places.geojson")
OUT = ROOT / "sub_cities.json"
TOP = 6          # bölge başına en çok bu kadar şehir
NEAR = 0.1       # derece (~10 km): sınırın dışına düşen kıyı şehri için tolerans


def fetch(path, url, label):
    """Yoksa indir; eksik inen ya da bozuk JSON'u kabul etme (bkz. build_subs)."""
    if path.exists():
        return
    tmp = path.with_name(path.name + ".part")
    last = ""
    for attempt in range(1, 4):
        print(f"· {path.name} yok, Natural Earth'ten indiriliyor ({label}, deneme {attempt})")
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "world-languages-build"})
            with urllib.request.urlopen(req, timeout=300) as r:
                want = int(r.headers.get("Content-Length") or 0)
                with open(tmp, "wb") as f:
                    shutil.copyfileobj(r, f)
            got = tmp.stat().st_size
            if want and got != want:
                last = f"eksik indi: {got} / {want} bayt"
                continue
            with open(tmp, encoding="utf-8") as f:
                json.load(f)
            os.replace(tmp, path)
            print(f"· indirildi: {got/1024/1024:.0f} MB")
            return
        except Exception as e:
            last = f"{type(e).__name__}: {e}"
    if tmp.exists():
        tmp.unlink()
    sys.exit(f"{path.name} indirilemedi ({last}).\nElle indirip depo köküne koyun:\n  {url}")


def inside(x, y, ring):
    """Işın atma: (x, y) kapalı halkanın içinde mi."""
    c = False
    j = len(ring) - 1
    for i in range(len(ring)):
        xi, yi = ring[i][0], ring[i][1]
        xj, yj = ring[j][0], ring[j][1]
        if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / (yj - yi) + xi:
            c = not c
        j = i
    return c


def index_regions():
    """ülke (ISO3) -> [(bölge kimliği, kutu, dış halka, delikler)]"""
    if not ADMIN1.exists():
        sys.exit(f"{ADMIN1.name} yok: önce src/build_subs.py çalışmalı.")
    out = defaultdict(list)
    for feat in json.load(open(ADMIN1))["features"]:
        p = feat["properties"]
        rk = region_key(p)
        if not rk:
            continue
        sid = f"{rk[0]}-{rk[1]}"
        g = feat["geometry"]
        for poly in ([g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]):
            xs = [q[0] for q in poly[0]]
            ys = [q[1] for q in poly[0]]
            out[p["adm0_a3"]].append((sid, (min(xs), min(ys), max(xs), max(ys)), poly[0], poly[1:]))
    return out


def locate(parts, x, y):
    """-> (bölge kimliği, içinde mi). Hiçbirine yakın değilse (None, False)."""
    for sid, (x0, y0, x1, y1), outer, holes in parts:
        if x0 <= x <= x1 and y0 <= y <= y1 and inside(x, y, outer) \
                and not any(inside(x, y, h) for h in holes):
            return sid, True
    best, bd = None, NEAR ** 2
    for sid, (x0, y0, x1, y1), outer, _ in parts:
        if x < x0 - NEAR or x > x1 + NEAR or y < y0 - NEAR or y > y1 + NEAR:
            continue
        for q in outer:
            d = (q[0] - x) ** 2 + (q[1] - y) ** 2
            if d < bd:
                best, bd = sid, d
    return best, False


def main():
    fetch(SRC, URL, "~19 MB")
    regions = index_regions()
    cities = defaultdict(list)
    near, lost = [], []
    for feat in json.load(open(SRC))["features"]:
        p = feat["properties"]
        iso3, pop = p.get("ADM0_A3"), p.get("POP_MAX") or 0
        if iso3 not in regions or pop <= 0:
            continue
        x, y = feat["geometry"]["coordinates"][:2]
        sid, inn = locate(regions[iso3], x, y)
        name = p.get("NAME_TR") or p.get("NAME_EN") or p["NAME"]
        en = p.get("NAME_EN") or p["NAME"]
        if not sid:
            lost.append(f"{p['NAME']} ({iso3}, {p.get('ADM1NAME')})")
            continue
        if not inn:
            near.append(f"{p['NAME']} -> {sid}")
        cities[sid].append((pop, name, en))

    out = {}
    for sid, rows in cities.items():
        seen, keep = set(), []
        for pop, name, en in sorted(rows, reverse=True):
            if name in seen:             # aynı şehrin ikinci noktası
                continue
            seen.add(name)
            k = round(pop / 1000, 1) if pop < 100_000 else round(pop / 1000)
            keep.append([name, k] + ([en] if en != name else []))
            if len(keep) == TOP:
                break
        out[sid] = keep
    json.dump(out, open(OUT, "w"), separators=(",", ":"), ensure_ascii=False)

    n = sum(len(v) for v in cities.values())
    print(f"şehir: {n} bölgeye bağlandı ({len(near)} kıyıdan en yakına), "
          f"{len(lost)} hiçbir bölgeye düşmedi  ·  {len(out)} bölgede liste  ·  "
          f"{os.path.getsize(OUT)/1024:.0f} KB")
    if near:
        print("  en yakına verilenler:", ", ".join(near[:12]), "…" if len(near) > 12 else "")
    if lost:
        print("  dışarıda kalanlar:", ", ".join(lost[:12]), "…" if len(lost) > 12 else "")


if __name__ == "__main__":
    main()
