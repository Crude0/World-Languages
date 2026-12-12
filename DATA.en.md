**English** · [Türkçe](DATA.md)

# Data: sources, method and limits

This document says where every number on the map comes from, how it is computed
and where it is weak. All of the figures are **approximate**; read them as orders
of magnitude, not to the decimal.

## Layers

| Layer | File | Coverage | What it says |
|---|---|---|---|
| Majority language | `C` in `src/build_data.py` | 234/234 | The language most people speak at home; where the common language is mostly a second language, the largest home language |
| Home languages | `src/lang_mix.py` (`MIX`) | 234/234 | Distribution of native-language shares |
| Migrant/minority tail | `src/diaspora.py` | 56 countries, 440 rows | Communities below 1%, down to 0.05% |
| Second language | `src/lang_mix.py` (`L2`) | 189/234 | Languages spoken well enough to hold a conversation without being native |
| Population | `src/population.py` | 234/234 | UN 2024 estimate, thousands |
| State / province | `src/subdiv.py` | 507 regions, 18 countries | Language distribution and population per region |
| Writing system | `src/layers.py` (`SCRIPT_FIX`, `SCRIPT2`) | 155/155 languages | Which alphabet the language is written in; the second one where two are in use |
| Official language | `src/layers.py` (`OFFICIAL`, `DE_FACTO`) | 234/234 | The state's official languages in law; the de facto one where none is declared |

## Sources

**Borders** — [Natural Earth](https://www.naturalearthdata.com/): 1:50m for
countries, 1:10m for subdivisions. Public domain. The borders do not express any
claim of sovereignty; Kosovo, Northern Cyprus and Somaliland are shown separately
because their language distributions differ from their surroundings.

**Population** — UN Population Division, *World Population Prospects 2024*.
National statistical offices for dependent territories.

**Language shares** — compiled and rounded from the language questions of
national censuses (Canada, US ACS, the Swiss structural survey, India 2011,
Australia, New Zealand, Ukraine 2001, Bolivia 2012 and others), Ethnologue and
official language policy.

**Second language** — Eurobarometer 386 (2012) in Europe, on the "able to hold a
conversation" criterion. National censuses and estimates elsewhere.

**Unmatched language names.** The distribution tables (`src/lang_mix.py`,
`src/subdiv.py`, `src/diaspora.py`) carry language names as text; a name that finds no
entry in the language table in `src/build_data.py` is dropped along with its row.
Up to 0.8.0 the dropped rows added up to 0.94 billion people. Every language
with more than two million speakers — 63 of them — has now been added, and an
alias table (`ALIAS`) maps the spellings that referred to the same language.
89 small languages remain unmatched (about 57 million in total); they still show
in the distribution bars on a country card but not in the language index or on
the map.

**Regional language data** is compiled from different sources per country: the
2021 Russian census; the Language Atlas of China (中国语言地图集) together with
the ethnic breakdown of the 2020 census; South Africa's Census 2022; Germany's
Mikrozensus 2023 (the language mainly spoken at home, per state, from the
Integrationsmonitoring der Länder indicators J2 and A1a; an earlier note wrongly
credited the question to Zensus 2022); Ethnologue and ethnic-distribution estimates for Nigeria, which has no
census asking about language; and INED/INSEE surveys for France, whose census
does not ask either. The Nigerian and French figures are therefore estimates.

**Regional data completes the country lists.** In the countries mapped at region
level, the state and province tables were richer than the country list: Nigeria's
states had Fula, Kanuri and Tiv while the country list held four languages. The
build now adds every language missing from a country list with its share
weighted by regional population (0.1% and above; 54 rows in 12 countries). A
language already in the country list keeps its own figure, which comes from its
own source. Italy's and France's regional languages (Neapolitan, Sicilian,
Occitan, Breton…) are included: the region layer already counts them as home
languages.

**Uganda** has no census question on language. The six languages added to its
list (Soga, Kiga, Masaba, Acholi, Lugbara, Nyoro) use the ethnic breakdown of the
UBOS 2014 National Population and Housing Census Main Report (Table 4.3 and
Appendix Table A8) as a proxy, as for Nigeria, rounded down.

**Pakistan, Nepal and Kenya** were updated from newer censuses. Pakistan's 2023
mother-tongue table (PBS, excluding Gilgit-Baltistan and Azad Kashmir) added
Balochi, Hindko and Brahui; from Nepal's 2021 mother-tongue table every language
at 0.5% and above was taken (16 languages). Kenya's census asks no language
question, so the ethnic table of the 2019 census (KNBS Volume IV) is used as a
proxy. Swahili is counted as Kenya's common language: it is on the second-language
list (75%), not the home-language list. Kenya therefore has no majority language,
and the map shows its largest home language, Kikuyu (17%). The earlier 90%
home-language share for Swahili came from no census. The smaller groups above
0.1% in the same table were added too (Teso, Embu, Taita, Samburu, Kuria, Tharaka,
Mbeere, Suba, Pokomo, Rendille); the Borana, Orma, Gabra and Sakuye speak Oromo,
so they are counted under Oromo (1.27%), and the Swahili and Bajuni communities
under Swahili as a first language (0.31%). The same rule applies to
Tanzania (previously 95%); its census asks neither language nor ethnicity, so only
the Sukuma and Chagga shares are known and most of the population is deliberately
left unassigned.

**Four immigrant countries** were rewritten from official tables: Canada's 2021
census (language spoken most often at home, StatCan 98-10-0200), Australia's 2021
census (language used at home, ABS G13), the 2021 census of England and Wales
(main language, ONS TS024; 89% of the UK population) and Germany's Mikrozensus
2024 (language mainly spoken at home, Destatis 12211-40). Every language at 0.05%
and above was taken; the earlier immigrant rows were rounded estimates. Two main
language shares changed measure: German in Germany went from 95% to 81% and
English in the UK from 98% to 91%. The old figures were the share who speak the
language and stay that way on the country row; the home-language list now gives
the language mainly spoken at home. Canada's old row used mother tongue and now
uses the language spoken most often at home. Groups the censuses do not split by
language (Australian Indigenous languages, "other Chinese" in England) are not
added. Germany's 16 states were updated from the Mikrozensus 2023 state table
(German from 72% in Bremen to 93% in Mecklenburg-Vorpommern); the table splits
only people with a migration background by language, so everyone else is counted
as German-speaking.

**Mozambique** was rewritten from its 2017 census (INE, IV RGPH). INE's site
could not be reached, so the tables come from Internet Archive copies made in
2019–2020. The national table (Quadro 23, language spoken most often at home)
gives nine languages; its "other Mozambican languages" row (11.9%) was split
using the 11 provincial tables into Yao, Chopi, Bitonga, Ronga, Mwani, Makonde,
Koti and the Shona varieties of Manica. The most common home language is Makhuwa
(26.3%); Portuguese is second at 16.8%, but 47.4% of the population speak it
(Quadro 24). The Kenya rule applies: Portuguese is counted as the common
language on the second-language list (30.6%), and the map shows the largest home
language, Makhuwa. The earlier 50% home-language share for Portuguese came from
no census. In Cabo Delgado 16% of answers are "unknown", which probably explains
the low Makonde figure (0.28%).

**Indonesia** now uses the full language table of its 2010 census (BPS,
*Kewarganegaraan, Suku Bangsa, Agama, dan Bahasa Sehari-hari Penduduk Indonesia*,
2011, Table L4.1: language used daily at home). BPS's site blocks automated access
with a verification screen, so the publication's 2015 Internet Archive copy was
used. The earlier 14 rows became 35 groups; BPS's own grouped rows ("languages of
Maluku", "Dayak languages" and so on) are taken as they are. The country's
unassigned population fell from 34.6 million to 1.7 million.

**The Kenya rule now also applies to Indonesia and Pakistan.** In both, the
national language is spoken by most people but is a small home language:
Indonesian is spoken by 94% but used at home by 20%, Urdu by 77% but a first
language for 9.2%. As in Kenya, Tanzania and Mozambique, the national language
stays on the second-language list as the common language, and the map shows the
largest home language: Javanese in Indonesia (31.8%) and Punjabi in Pakistan (37%).

**Ethiopia** now uses the mother-tongue table of its 2007 census national report
(CSA, Table 3.2); CSA's site did not respond, so the report's Internet Archive
copy was used. Of the table's 92 languages, the 34 at 0.1% and above were taken
(there were 10 before; Sidamo is 4.0%, not 4.8%). Ethiopia has not held a census
since, so the shares are from 2007. The Kenya rule applies here too: the map
shows the largest first language, Oromo (33.8%), and Amharic, the federal working
language and common language, is on the second-language list (33%).

**Benin** now uses the ethnic subgroups of its 2002 census (RGPH3), which are
coded by language name: Benin's census asks no language question, so ethnicity
is the proxy, as in Kenya. The source is Assani's ODSEF report on that census
(2009, annex tables A2–A9); the 2013 census published only the nine main groups.
The 38 languages at 0.1% and above were taken (there were 4 rows before). French
sat on the home-language list at 35%, while as the common language it was
already on the second-language list at 35%. Under the Kenya rule it came off
the home-language list. The map still shows Fon, but at 17.6%, not 25%: close
Gbe languages such as Gun, Ayizo and Mahi are counted separately.

**Five more countries now use census tables**; each had only four languages
listed:
- **Ghana:** the nine major ethnic groups of the 2021 census (GSS, Volume 3C,
  Table 5.5). The census asks no language question and did not publish
  subgroups, so the rows are language groups (Mole-Dagbani languages 18.5%,
  Gurma, Guan, Gurunsi and Mande languages). Ga and Dangme are counted as one
  group, so the language index entry for Ga became Ga-Dangme.
- **Vietnam:** the ethnic-group table of the 2019 census (GSO, Table 2); the 21
  groups at 0.1% and above, Kinh (Vietnamese) 85.32%. The Tày language was
  linked to Thai (the language of Thailand) by a matching error; it now stands
  under its own name.
- **Zambia:** the language most often spoken at home in the 2022 census
  (ZamStats, National Analytical Report, Figure 10.1). The census counts Nyanja
  and Chewa separately; they are one language, so they are combined under Chewa
  (18.1%). Languages under 1% (10.2% together) are not broken down.
- **Mali:** the mother-tongue table of the 2022 census (RGPH5, INSTAT, Table
  3.01); Bambara 49.9%. Hassaniya is counted under Arabic, as in Mauritania.
- **Burkina Faso:** the main language spoken in the 2019 census (INSD, Table
  11); Mooré 52.9%, French at home 2.2%.

**An outside check.** `tools/check-cldr.py` compares the atlas with Unicode
CLDR's territory–language table and prints a worklist: languages attached to no
country, names that match no language record, and languages CLDR counts that the
atlas does not count at all. CLDR's percentages can include second-language
speakers, so the output is not a correction; no row enters the data until a
census confirms it.

**What is left out.** Brazil's 27 states are not included: Portuguese is around
98% in every one of them, so 2389 points of geometry would buy a single flat
colour. Crimea, Sevastopol and the Paracel Islands are not included either —
Natural Earth's admin-1 data attaches them to Russia and China, and this
repository takes no position on borders. Switching to region level therefore
never changes which country a place is counted as part of.

**The writing system is not typed in by hand**: the letters of each language's
own name for itself (its endonym) are counted by Unicode block, and the most
frequent block is taken as the script. That covers all 155 languages on its own
and leaves no table to maintain. Only six exceptions are written out
(`SCRIPT_FIX`): the Japanese endonym looks like pure kanji but the script is
kanji + hiragana + katakana; Konkani's official script in Goa is Devanagari;
Chinese and Cantonese arrive from the "CJK" block; and the Unicode block names
for Meetei and Inuktitut do not translate directly into script names.

**Languages written in two scripts** (`SCRIPT2`) are a separate table of 13.
Serbian's official script is Cyrillic but Latin is used everywhere too; Punjabi
is written in Gurmukhi in India and Shahmukhi in Pakistan; Kazakh is moving to
Latin between 2023 and 2031. The map colours by the primary script, and the
second one appears on the country card.

**Official languages** are compiled from constitutions and language acts, and
ordered by **legal precedence**, not by everyday use. Ireland's constitution
names Irish the first official language while daily life runs in English — both
are listed, in the constitution's order. The 16 countries that have declared no
official language in law are held in the `DE_FACTO` table with the language the
state actually uses, and are marked "no official language in law" on the card.
(The United States is not among them: an executive order made English official
in 2025.)

## Calculations

**Speaker count** = population of the country (or region) × the share of that
language, summed over all countries. So "Spanish 503 million" means the sum, over
every country, of its population times the Spanish native-language share.

**A language's total** keeps native and second-language speakers apart. For
English, native ≈ 418 million and second language ≈ 1.36 billion; the "Total"
ranking adds the two (≈ 1.8 billion).

**Percentages can exceed 100%.** In multilingual countries many people speak more
than one language at home, and sources like the Swiss structural survey allow
multiple answers.

## Known limits

**The criteria differ from country to country.** One census asks "what is your
mother tongue", another "which language do you speak at home". These are not the
same thing and the figures shift accordingly. Keep it in mind when comparing
across countries.

**Ancestry ≠ language.** Diaspora figures count the people who *speak the
language at home*, not everyone of that descent. Belgium has a population of
Turkish descent of about 220,000 but roughly 150,000 speak Turkish at home; the
difference is language loss in the second and third generation.

**Türkiye's provincial figures are estimates.** There is no official language
census in Türkiye; the provincial shares for Kurdish, Zaza and Arabic are
approximations derived from survey-based studies (of the KONDA kind).

**Diaspora coverage is uneven.** The migrant-community tail has been filled in
for the 56 main destination countries; not every small community in every country
is listed. If one you know is missing it can be added to `src/diaspora.py`.

**No city-level data.** Language statistics per municipality are not published in
most countries. Sweden, for example, publishes *country of birth* per
municipality, not language spoken — a different measure, and presenting it as
language data would be misleading. The finest level of detail therefore stops at
province / state / canton.

**War and migration age quickly.** Ukrainian migration after 2022 is reflected in
the figures for Poland, Czechia, Germany and the Baltic states; those numbers are
more volatile than the rest.

**The line between "language" and "dialect" is contested.** Arabic is collapsed
into one row even though Moroccan and Iraqi speech are not mutually intelligible.
Chinese is split into Mandarin and Cantonese but Wu and Min sit on their own
rows. Serbo-Croatian is counted as one language in some countries and separately
in others. These are classification choices, not data errors.

**Language families are grouped for colour.** The map has eight family colours
plus "other", because more than that cannot be told apart reliably (see the
palette note in the README). "East and South Asian languages" is therefore a
*geographic* grouping — Sino-Tibetan, Japonic, Koreanic, Dravidian, Austroasiatic
and Tai-Kadai are separate families and the label does not claim otherwise. The
exact family of every language is shown in its own row and tooltip.

## Contributing

If you think a number is wrong, open an issue with the source. The data files are
plain Python dictionaries and are easy to edit:

- `src/lang_mix.py` — native and second-language distribution per country
- `src/diaspora.py` — small communities
- `src/population.py` — populations
- `src/subdiv.py` — state/province distributions
- `L` and `C` in `src/build_data.py` — the language list and the majority language
  per country

After a change, `make` is enough; `src/build_data.py` stops with an error if it finds
an undefined country or language.
