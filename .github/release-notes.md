<!-- title: Cities in every region -->
**Regions now list their largest cities.** In region view the tooltip names a region's three biggest cities (Bavaria: Munich, Nuremberg, Augsburg), and the side card and the phone card list six with their populations. The source is Natural Earth's 7,342 populated places. Cities are matched to regions by where they sit on the map, not by name: Natural Earth still labels French cities with the pre-2016 region names (Rhône-Alpes, Midi-Pyrénées) while the map shows the new ones, so matching by name would have silently come up empty there. 2,902 cities landed in a region, and 492 of the 507 regions have a list. Cities in Crimea are left out on purpose, because the peninsula is not part of the region layer.

**Ten languages showed their Turkish name in the English interface.** "Bali dili", "Açece" and "Afarca" now read Balinese, Acehnese and Afar, and the Omotic family label is translated too.

**A fresh clone failed to build.** `build_subs.py` crashed while downloading the Natural Earth source, which had kept CI red since August. It is green again.

**The Android app is signed with a new key.** The previous signing key was lost. If you installed an earlier APK, Android will not accept this one as an update: uninstall the app once, then install this version.
