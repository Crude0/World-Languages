<!-- title: Room to breathe on a wide screen -->
**On a wide screen the page left its edges empty.** The width limit was pinned
at 1560 pixels: on a 2560-pixel display the content came to 1492 pixels, with
534 pixels of dead margin on each side — 42% of the screen going unused. The
limit now opens up with the screen, to a maximum of 2140. Because the side
columns are fixed width, the only thing that grows is the map: at 2560 it went
from 1170 to 1750 pixels, and the margins fell from 534 to 244. Below 1560 the
rule never binds, so nothing changes on narrower screens.
