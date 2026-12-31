# Playing cards in one theme colour

A full 54-card deck (52 + 2 jokers) where hearts and diamonds, including their
face cards, use the theme colour. Spades and clubs are black and grey. Two themes so far: `pink` and `beige`.
Six original back designs to choose from are in `backs/` (scripts in `backs/source/`, Python with numpy and shapely).
Eight antique-style backs (lattices, borders, medallions) are in `backs/vintage/`.

- `output/<theme>/<theme>-overview.png` – all cards at a glance
- `output/<theme>/<theme>-deck.pdf` – print file, one card per page
- `output/<theme>/svg/` – every card as an editable vector file
- `output/<theme>/png/` – 600 dpi images (not stored in git, created by the script)

Card size is 63.5 x 88.9 mm (poker). Files are 69.85 x 95.25 mm, because they include
3.175 mm of bleed on each side that the printer cuts off.

## Change the colours

Edit `THEMES` at the top of `build.js`, then run `node build.js` (needs Node and Playwright).

## Credits and licences

- Cards: [responsive-playing-cards](https://github.com/digitaldesignlabs/responsive-playing-cards),
  based on Chris Aguilar's deck, ace of spades by Byron Knoll. LGPL-3.0.
- Joker: [SVG-cards](https://github.com/htdebeer/SVG-cards) by David Bellot and Huub de Beer. LGPL-2.1.

Changes made: recoloured, resized with bleed, symbol positions straightened, new joker lettering.
Licence texts are in `source/`.
