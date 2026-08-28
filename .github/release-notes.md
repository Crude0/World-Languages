<!-- title: It looked like a bug, and it read like one -->
**The same box said "you could talk to 69% of the population" and "none of your
languages registers here."** When the mutual-intelligibility model went in,
`knowLine()` — the function behind the tooltip on the map — was missed, and it
was still matching language names exactly. To someone seeing the atlas for the
first time that reads as broken software. It is fixed, and it goes one step
further: the reason is now written there too — "someone who speaks Turkish
understands roughly 75% of Azerbaijani". Leaving that explanation as a long
paragraph in the left column was not working; nobody reads it.

**The map now has country names on it.** Until now it had none: the only way to
tell what you were looking at was to hover. A name appears once the country is
large enough on screen — 11 of them in the world view (Russia, Canada, the
United States, China, Brazil, Australia and so on), 131 as you zoom, then 177.
The type size is fixed in screen pixels, and the text carries its own thin
outline, because country colours run both very light and very dark.
