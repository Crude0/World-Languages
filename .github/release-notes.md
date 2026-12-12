<!-- title: A plainer page, fuller data -->
**The page is plainer.** Patterns that read as "made with AI" are gone: the italic words in the headline are set upright, the tracked uppercase labels are in sentence case, the 17 permanent arrows on buttons are removed (on card links an arrow now slides in only on hover or keyboard focus), and "·" separators that didn't separate data went from 63 to 11 on desktop and from 29 to 4 on the phone. The three grey boxes on the phone card became a thin ruled row. The identity is unchanged: Newsreader, IBM Plex and the language-family colours.

**Transitions.** Card figures settle in one after another when a value changes; the headline swaps softly when you change the question or the layer; menus grow out of their own button; a search with no results shakes the box once; copying a link and exporting PNG/SVG confirm with a short notice and a check mark. All of it is off when the system asks for reduced motion.

**More complete data.** A new `tools/check-cldr.py` compares the atlas with Unicode CLDR's territory–language table and prints a worklist. The first round closed these gaps:
- In the countries mapped at region level, 54 languages that were in the regional data but missing from the country list now appear on the country card, weighted by regional population (Nigeria went from 4 languages to 14, Russia from 16 to 31). Neapolitan and Sicilian joined the language index.
- Yi in China (8.5 million people) was missing from the map because its name didn't match; it is there now.
- Six Ugandan languages that were in the language table but attached to no country are now linked using the UBOS 2014 census; the unassigned share of Uganda fell from 36% to 6.5%.
- In the United States, eight minority languages missing from the list were added from the ACS 2019–2023: Haitian Creole, Telugu, Gujarati, Tamil, Serbo-Croatian, Hmong, Hebrew and Khmer.

The population assigned to no language fell from 194 million to 177 million.

**Turkish suffixes agree.** In the Turkish interface, suffixes now follow the name and the number ("İspanya'yı", "%34'ü"), and the View menu headings are back at their designed size.
