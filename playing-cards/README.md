# Playing cards in one theme colour

A full 54-card deck (52 + 2 jokers) where hearts and diamonds, including their
face cards, use the theme colour. Spades and clubs are black and grey. Two themes so far: `pink` and `beige`.

The third theme, `noir`, is a dark deck: black cards, cream hearts and diamonds, red spades and clubs,
red jacks, queens and kings, four lily aces and a matching lily back (`output/noir/noir-back.pdf`).
Preview: `noir-preview.png`. The scripts that drew the lily art are in `source/noir/`.

## Sol deck

White cards with watercolour gold hearts and diamonds and ink black spades and clubs, sun aces, pilgrim jokers and an
eclipse back. Preview: `sol-preview.png`. Build it with `node build-sol.js`; the 600 dpi card images land in `output/sol/png/`
(not stored in git) and the back is `output/sol/sol-back.png`. This deck uses the MakePlayingCards poker template:
2.72 x 3.7 in with bleed, 2.48 x 3.46 in after cutting. The drawing scripts and paint textures are in `source/sol/`.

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
In `noir` also: figures separated from their background, new aces. The lily art is an original drawing.
In `sol`: courts, numbers and suit symbols come from the same LGPL deck; the aces, jokers and back are original drawings
(the JOKER lettering is the same as in the other decks).
Licence texts are in `source/`.
