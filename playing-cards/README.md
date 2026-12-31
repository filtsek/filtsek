# Playing cards in one theme colour

A full 54-card deck (52 + 2 jokers) where hearts and diamonds, including their
face cards, use the theme colour. Spades and clubs are black and grey. Two themes so far: `pink` and `beige`.

The third theme, `noir`, is a dark deck: black cards, cream hearts and diamonds, red spades and clubs,
red jacks, queens and kings, four lily aces and a matching lily back (`output/noir/noir-back.pdf`).
Preview: `noir-preview.png`. The scripts that drew the lily art are in `source/noir/`.

## Night & Day deck

White cards with navy spades and clubs (the Night Court) and beige hearts and diamonds (the Day Court), after the sun and
moon on Prague's astronomical clock. Previews: `nightday-royals.png`, `nightday-aces.png`, `nightday-jokers.png`.
Build it with `node build-nightday.js` (needs python3 with shapely, numpy, fonttools and brotli); the 600 dpi images land in
`output/nightday/png/` (not stored in git), sized to the MakePlayingCards poker template. No back yet.
All drawings are original and made by the scripts in `source/nightday/`; colours are at the top of `eng.py`.
The letters and numbers use the Smythe font (SIL Open Font License, see `source/nightday/smythe-LICENSE.txt`).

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

## Jester jokers for pink and beige

The owner's pink and beige decks can use a jester picture as the joker. That picture is somebody else's drawing, so it is not
stored in this repository. To rebuild them: `python3 source/jester/prepare.py picture.png` (needs numpy, scipy, pillow), then
`node build.js pink beige`. The result goes to `output/private/`, which git ignores. Without the picture the decks use
their original jokers.

## King test card

`source/king/` holds an original king in a bold-outline, dot-shaded style for the pink and beige decks (a test, not in the decks yet).
Build it from any empty folder: run `python3 king.py`, `node shot.js`, `python3 ink.py`, then `node cards.js` from `source/king/`
(needs numpy, scipy, pillow). The finished cards land in that folder.

## Deck editor

`node source/editor/build-editor.js` writes `output/private/deck-editor.html`, one page that works offline: pick colours and a back,
see all cards, download print-ready PNGs (MakePlayingCards size or poker size with bleed). Without `source/jester/jester-map.png`,
which is private, it uses the original jokers.
