# Terminal Pet

Animated desktop pets for [Codex](https://github.com/openai/codex) and Orca, drawn in Procreate.

| Pet | Folder |
|---|---|
| Keith Haring x Spidy | [`pets/keith-haring-spidy`](pets/keith-haring-spidy) |
| Keith Haring x Deadpooly | [`pets/keith-haring-deadpooly`](pets/keith-haring-deadpooly) |
| Keith Haring x Mixed | [`pets/keith-haring-mixed`](pets/keith-haring-mixed) |
| Keith Haring x Snooply | [`pets/keith-haring-snooply`](pets/keith-haring-snooply) |

## Install a pet

**Orca:** Choose pet > Import .codex-pet bundle… > press Cmd+Shift+G > pick `pets/keith-haring-spidy` > Open.

**Codex:** copy the folder into `~/.codex/pets/`:

```bash
cp -R pets/keith-haring-spidy ~/.codex/pets/
```

## Repository layout

```
.
├── Keith Haring x Spidy/   # source frames exported from Procreate
│   └── idle.png            # Animated PNG, 3 frames
├── build_pet.py            # turns frames into a pet bundle
└── pets/
    └── keith-haring-spidy/ # ready-to-import bundle
        ├── pet.json
        └── spritesheet.webp
```

## Make or update a pet

### 1. Draw in Procreate

1. Make a new canvas of **192 × 208 px**.
2. Turn on **Actions (wrench) > Canvas > Animation Assist**.
3. Draw one frame per layer. Use **Add Frame** on the timeline, and watch the onion skin to keep frames lined up.
4. Make one Procreate file per animation (see the table below). Start with `idle` only; every other animation reuses it until you draw it.

### 2. Export

1. Hide the **Background** layer so the pet has a transparent background.
2. **Actions > Share > Animated PNG**, at max resolution.
3. Name the file after the animation, for example `idle.png` or `waving.png`.
4. AirDrop it into the frames folder, for example `Keith Haring x Spidy/`.

Plain **Share > PNG** saves only the current frame, so the pet will not move.
Separate PNGs named `idle_1.png`, `idle_2.png` … also work.

### 3. Build

Needs Python 3 and Pillow (`pip install pillow`).

```bash
python3 build_pet.py "Keith Haring x Spidy" keith-haring-spidy "Keith Haring x Spidy" \
  "Non-commercial fan art: Spider-Man in a Keith Haring-inspired style, drawn from a Pinterest reference. Not affiliated with or endorsed by Marvel, Disney, or the Keith Haring Foundation."
```

Arguments: frames folder, pet id, display name, and an optional description.
The script writes the bundle to `pets/<pet id>/` in this repo and installs it to `~/.codex/pets/<pet id>/`.
In Orca, import the folder again after each rebuild; Orca keeps its own copy.

## Sprite sheet format

One 1536 × 1872 WebP, 8 columns × 9 rows of 192 × 208 cells, transparent background.
Frames fill each row from the left; unused cells stay empty.

| Row | Animation | Frames | File name |
|---|---|---|---|
| 0 | idle | 6 | `idle.png` |
| 1 | running-right | 8 | `running-right.png` |
| 2 | running-left | 8 | `running-left.png` (mirrors running-right if missing) |
| 3 | waving | 4 | `waving.png` |
| 4 | jumping | 5 | `jumping.png` |
| 5 | failed | 8 | `failed.png` |
| 6 | waiting | 6 | `waiting.png` |
| 7 | running | 6 | `running.png` |
| 8 | review | 6 | `review.png` |

If you draw fewer frames than a row holds, the script repeats them to fill the row.
Format reference: [awesome-codex-pets pet contract](https://github.com/gennadi-kuzmin/awesome-codex-pets/blob/main/docs/pet-contract.md).

## License and fan-art notice

Keith Haring x Spidy, Keith Haring x Deadpooly, Keith Haring x Mixed, and Keith Haring x Snooply are **non-commercial fan art**. Spider-Man, Deadpool, Captain America, Iron Man, Wolverine, Hulk, and Thor are trademarks and copyrights of Marvel / Disney. Snoopy and Charlie Brown are trademarks and copyrights of Peanuts Worldwide. Every drawing was made from a Pinterest reference.
This project is not affiliated with or endorsed by Marvel, Disney, Peanuts Worldwide, or the Keith Haring Foundation.
Do not sell it or use it commercially. If a rights holder asks, it will be taken down.

The original drawings are shared under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/), to the extent the author holds rights in them.
`build_pet.py` is free to use and modify.
