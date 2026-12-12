#!/usr/bin/env python3
"""Atlası Unicode CLDR'ın ülke-dil tablosuyla karşılaştırır.

audit-data.py verinin kendi içinde tutarlı olup olmadığını soruyor; bu betik
dışarıya bakıyor: "başka bir kaynak bu ülkede şu dili sayıyor, biz hiç
saymıyoruz" türünden boşlukları buluyor. Kaynak, Unicode CLDR'ın
territoryInfo tablosu (açık lisanslı, 258 bölge, her biri için dil ve nüfus
yüzdesi; sayım ve Ethnologue temelli).

CLDR'ın rakamı atlasınkiyle aynı şeyi ölçmüyor: CLDR "dili kullanan nüfus"u
veriyor ve çoğu zaman ikinci dili de katıyor (Türkiye'de İngilizce %17). Bu
yüzden çıktı bir iş listesi, düzeltme değil: her satır bir sayım ya da
yayımlanmış kaynakla doğrulanmadan veriye girmez. Hiçbir rakam buradan
kopyalanmamalı.

Kullanım:  python3 tools/check-cldr.py            (data.json gerekir: make data)
           python3 tools/check-cldr.py --all      (kesme olmadan bütün satırlar)
CLDR dosyaları ilk çalıştırmada .cache/cldr/ altına indirilir (~250 KB).
"""
import ast
import json
import pathlib
import sys
import unicodedata
import urllib.request

HERE = pathlib.Path(__file__).resolve().parent.parent
CACHE = HERE / ".cache" / "cldr"
BASE = "https://raw.githubusercontent.com/unicode-org/cldr-json/main/cldr-json/"
FILES = {
    "territoryInfo.json": "cldr-core/supplemental/territoryInfo.json",
    "codeMappings.json": "cldr-core/supplemental/codeMappings.json",
    "names-tr.json": "cldr-localenames-full/main/tr/languages.json",
    "names-en.json": "cldr-localenames-full/main/en/languages.json",
}

# CLDR'ın ayrı kod verdiği ama atlasın (ve çoğu nüfus sayımının) bir üst dilin
# içinde saydığı çeşitler -> atlas slug'ı. Ayrı dil olarak eksik sayılmasınlar.
ALIAS = {
    # Arapça lehçeleri
    **dict.fromkeys("arz apc arq ary apd aeb acm ajp afb ars ayl shu acw ayh ayn "
                    "ssh abv avl ayp acx aec mey".split(), "ar"),
    # Hindistan sayımı bunları "Hintçe" başlığı altında sayıyor
    **dict.fromkeys("awa mag bgc hne mwr bjj wtm gbm kfy bra bns hoj raj sck swv "
                    "lmn noe wbr dhd mup xnr".split(), "hi"),
    **dict.fromkeys("syl rkt ctg".split(), "bn"),
    "dcc": "ur",
    **dict.fromkeys("lah pnb hno".split(), "pa"),
    # Almanca lehçeleri (Zensus evde konuşulan dil olarak "Almanca" sayıyor)
    **dict.fromkeys("bar gsw nds swg sli ksh pfl vmf wae".split(), "de"),
    **dict.fromkeys("zgh shi rif kab shy thv taq ttq tmh".split(), "tzm"),
    **dict.fromkeys("ckb kmr sdh".split(), "ku"),
    "nb": "no", "nn": "no", "tl": "fil", "zsm": "ms", "zlm": "ms", "mfa": "ms",
    "pes": "fa", "haz": "prs", "khk": "mn", "swh": "sw", "swc": "sw",
    "uzn": "uz", "uzs": "uz", "azj": "az", "azb": "az", "cmn": "zh",
    "cdo": "nan", "npi": "ne", "ekk": "et", "lvs": "lv", "ltg": "lv",
    "aln": "sq", "als": "sq", "gaz": "om", "hae": "om", "knc": "kr",
    "knn": "kok", "gom": "kok", "lir": "en", "fbl": "bik", "man": "mnk",
    "nod": "th", "sou": "th", "kng": "kg", "ldi": "kg",
    **dict.fromkeys("fuv fuc ffm fue fuh fub fuf fuq".split(), "ff"),
    **dict.fromkeys("quz quy que qub qug qvi".split(), "qu"),
    **dict.fromkeys("bbc btx bts btm akb".split(), "btk"),
}
# Ülkeye özgü eşleme: CLDR Afganistan'ın Farsçasını "fa" yazıyor, atlas Darice (prs) diyor.
COUNTRY_ALIAS = {"AF": {"fa": "prs"}}
# Büyük dünya dilleri: CLDR'ın yüzdesi çoğu zaman ikinci dili de katıyor; bu
# dillerin "eksik" satırları ayrıca işaretlenir (Filipinler'de İspanyolca %31
# gibi tarihî ya da ikinci dil rakamları).
WORLD = set("en fr es pt ar ru de nl da it zh".split())
# Ev dili olmayan, ayin ya da klasik diller: CLDR bazılarına nüfus yazıyor.
SKIP = set("cop la sa pi syc grc got chu ang enm fro peo und zxx mul".split())

MIN_PEOPLE = 50        # bin kişi: bundan küçük eksikler listelenmez...
MIN_PCT = 5            # ...ama yüzdesi bundan büyükse küçük ülkede de listelenir
DIFF = 20              # puan: "çok farklı" eşiği


def fetch():
    CACHE.mkdir(parents=True, exist_ok=True)
    for name, path in FILES.items():
        f = CACHE / name
        if not f.exists():
            print(f"· {name} indiriliyor (CLDR)")
            req = urllib.request.Request(BASE + path, headers={"User-Agent": "world-languages-build"})
            with urllib.request.urlopen(req, timeout=60) as r:
                data = r.read()
            json.loads(data)                       # bozuksa burada patlar
            f.write_bytes(data)


def norm(s):
    s = unicodedata.normalize("NFKD", s.lower())
    s = "".join(ch for ch in s if not unicodedata.combining(ch)).replace("ı", "i")
    for suf in (" dilleri", " dili"):
        if s.endswith(suf):
            s = s[: -len(suf)]
    return s.strip()


def build_alias():
    """build_data.py'deki ALIAS (aynı dilin iki yazımı) — betiği çalıştırmadan okunur."""
    tree = ast.parse((HERE / "src" / "build_data.py").read_text(encoding="utf-8"))
    for node in tree.body:
        if isinstance(node, ast.Assign) and getattr(node.targets[0], "id", "") == "ALIAS":
            return ast.literal_eval(node.value)
    return {}


def main():
    show_all = "--all" in sys.argv
    fetch()
    D = json.load(open(HERE / "data.json", encoding="utf-8"))
    C, L = D["countries"], D["langs"]
    ti = json.load(open(CACHE / "territoryInfo.json"))["supplemental"]["territoryInfo"]
    cm = json.load(open(CACHE / "codeMappings.json"))["supplemental"]["codeMappings"]
    tr = json.load(open(CACHE / "names-tr.json"))["main"]["tr"]["localeDisplayNames"]["languages"]
    en = json.load(open(CACHE / "names-en.json"))["main"]["en"]["localeDisplayNames"]["languages"]

    a2id = {a2: v["_numeric"] for a2, v in cm.items() if "_numeric" in v}
    a2id["XK"] = "900"                           # Kosova: CLDR'da sayısal kod yok
    NAME_ALIAS = build_alias()
    canon = lambda n: norm(NAME_ALIAS.get(n, n))
    lang_names = {norm(l["n"]) for l in L.values()}
    tr_code = {norm(v): k for k, v in tr.items()}      # CLDR Türkçe adı -> kod

    # 1) Bağlantı hataları: araştırma gerektirmeyen, verinin kendi içindeki kopukluklar
    orphan = [(k, l["n"]) for k, l in L.items() if not l.get("in") and not l.get("sub")]
    unlinked = {}
    for cid, c in C.items():
        for n, p in c.get("mix", []):
            if canon(n) not in lang_names:
                unlinked.setdefault(n, []).append((c["pop"] * p / 100, c["n"], p))
    print(f"\n[BAĞLANMAMIŞ DİL] Dil tablosunda var, hiçbir ülkeye ya da bölgeye bağlı değil "
          f"— {len(orphan)}")
    for k, n in orphan:
        print(f"   {k:6} {n}")
    rows = sorted(((sum(x[0] for x in v), n, v) for n, v in unlinked.items()), reverse=True)
    print(f"\n[EŞLEŞMEYEN AD] Ülke listesinde geçiyor, dil tablosundaki hiçbir adla eşleşmiyor "
          f"(dizinde ve haritada görünmez) — {len(rows)} ad, ~{sum(r[0] for r in rows)/1000:.0f} mn kişi")
    for tot, n, v in rows if show_all else rows[:25]:
        code = tr_code.get(norm(n))
        hint = (f" · CLDR '{code}'" + (f" = atlasta '{L[code]['n']}' (ALIAS yeter)" if code in L else ""))\
            if code else ""
        where = ", ".join(f"{cn} %{p:g}" for _, cn, p in sorted(v, reverse=True)[:3])
        print(f"   {n:22} ~{tot/1000:5.1f} mn · {where}{hint}")

    missing, low, high, gap_rows = [], [], [], []
    for a2, info in ti.items():
        cid = a2id.get(a2)
        if cid not in C:
            continue
        c = C[cid]
        pop = c["pop"]                            # bin kişi (atlasın nüfusu)
        mix, l2 = {}, {}
        for n, p in c.get("mix", []):
            mix[canon(n)] = mix.get(canon(n), 0) + p
        for n, p in c.get("l2", []):
            l2[canon(n)] = l2.get(canon(n), 0) + p

        # CLDR satırlarını atlasın kimliğine topla (ar + arz + apc -> ar)
        agg = {}
        for code, v in info.get("languagePopulation", {}).items():
            base = code.split("_")[0]
            if base in SKIP:
                continue
            key = COUNTRY_ALIAS.get(a2, {}).get(base) or ALIAS.get(base, base)
            pct = float(v["_populationPercent"])
            name_tr = L[key]["n"] if key in L else tr.get(key, tr.get(base, key))
            name_en = L[key]["ne"] if key in L else en.get(key, en.get(base, key))
            a = agg.setdefault(key, {"pct": 0.0, "tr": name_tr, "en": name_en, "codes": []})
            a["pct"] = min(100.0, a["pct"] + pct)
            a["codes"].append(code)

        cands = []
        for key, a in agg.items():
            k = norm(a["tr"])
            p1, p2 = mix.get(k, 0), l2.get(k, 0)
            ppl = pop * a["pct"] / 100
            if not p1 and not p2:
                if ppl >= MIN_PEOPLE or a["pct"] >= MIN_PCT:
                    row = (ppl, c["n"], a["tr"], a["en"], a["pct"], a["codes"], key in WORLD)
                    missing.append(row)
                    cands.append(row)
            elif a["pct"] - (p1 + p2) >= DIFF and ppl >= 1000:
                low.append((ppl, c["n"], a["tr"], p1, p2, a["pct"]))
            elif p1 - a["pct"] >= DIFF:
                high.append((pop * p1 / 100, c["n"], a["tr"], p1, a["pct"]))

        s = sum(p for _, p in c.get("mix", []))
        if s < 100 and pop * (100 - s) / 100 >= 1000:
            gap_rows.append((pop * (100 - s) / 100, c["n"], round(s, 1),
                             sorted(cands, reverse=True)[:5]))

    cut = (lambda xs, n: xs) if show_all else (lambda xs, n: xs[:n])
    fmt = lambda k: f"{k/1000:.1f} mn" if k >= 1000 else f"{k:.0f} bin"

    home = sorted((r for r in missing if not r[6]), reverse=True)
    world = sorted((r for r in missing if r[6]), reverse=True)
    print(f"\n[EKSİK OLABİLİR] CLDR sayıyor, atlasta ne ana dil ne ikinci dil olarak var "
          f"— {len(home)} satır, toplam ~{fmt(sum(r[0] for r in home))}")
    print("   (her satır bir sayım ya da yayımlanmış kaynakla doğrulanmadan veriye girmemeli)")
    for ppl, cn, ntr, nen, pct, codes, _ in cut(home, 50):
        print(f"   {cn:28} {ntr} ({nen}) · CLDR %{pct:g} · ~{fmt(ppl)} · {','.join(codes)}")
    print(f"\n[DÜNYA DİLİ, MUHTEMELEN İKİNCİ DİL] Aynı durum, ama büyük bir dünya dili "
          f"— {len(world)} satır (çoğu CLDR'ın ikinci dil ya da tarihî rakamı)")
    for ppl, cn, ntr, nen, pct, codes, _ in cut(world, 12):
        print(f"   {cn:28} {ntr} · CLDR %{pct:g} · ~{fmt(ppl)}")

    gap_rows.sort(reverse=True)
    print(f"\n[AÇIK + ADAY] Nüfusun bir kısmı hiçbir dile atanmamış ülkeler ve CLDR'dan adaylar "
          f"— {len(gap_rows)} ülke")
    for g, cn, s, cands in cut(gap_rows, 20):
        cs = ", ".join(f"{r[2]} %{r[4]:g}" for r in cands) or "CLDR'da da aday yok"
        print(f"   {cn:28} açık ~{fmt(g):>8} (toplam %{s}) · {cs}")

    low.sort(reverse=True)
    print(f"\n[ATLAS DÜŞÜK] CLDR'ın yüzdesi atlasın ana + ikinci dil toplamından {DIFF}+ puan "
          f"yüksek — {len(low)} satır")
    for ppl, cn, ntr, p1, p2, pct in cut(low, 25):
        print(f"   {cn:28} {ntr:20} atlas %{p1:g} + ikinci dil %{p2:g} · CLDR %{pct:g}")

    high.sort(reverse=True)
    print(f"\n[ATLAS YÜKSEK] Atlasın ana dil payı CLDR'ın (ikinci dili de katan) yüzdesinden "
          f"{DIFF}+ puan yüksek — {len(high)} satır")
    for ppl, cn, ntr, p1, pct in cut(high, 25):
        print(f"   {cn:28} {ntr:20} atlas %{p1:g} · CLDR %{pct:g}")


if __name__ == "__main__":
    main()
