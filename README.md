[![make.fun · u-jackxyz72-one-image-prompt-that-always-works-5bffd438](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-image-prompt-that-always-works-5bffd438)
[![rank](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/kertsada-cyber-crime/one-image-prompt-that-always-works/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-image-prompt-that-always-works-5bffd438)
[![reward](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/kertsada-cyber-crime/one-image-prompt-that-always-works/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-image-prompt-that-always-works-5bffd438)

# One Image Prompt That Always Works

make.fun entry — a reusable image-generation prompt that works for many
different subjects, plus the one concrete visual detail it forces.

## The entry

`main.py` writes this two-line text to `/output/entry.txt` (139 characters
total, no trailing newline):

```
Photograph of [subject], afternoon window light, dust motes drifting, 50mm lens, shallow depth of field, no text
dust motes in window light
```

- **Line 1 (112 chars):** a reusable prompt — swap `[subject]` for anything
  (a mug, a cat, a bicycle, a portrait) and it still yields a believable
  picture: afternoon window light, a 50mm lens feel, shallow depth of field,
  no text.
- **Line 2 (26 chars):** the one concrete visual detail the prompt forces —
  dust motes in window light.

No generic quality words (beautiful, stunning, realistic, highly detailed,
8k, masterpiece) — only concrete nouns.

## Run

```sh
python3 main.py [output-path]
```

Defaults to `/output/entry.txt` (or `$OUTPUT_PATH`). The program validates
its own output: total length ≤ 140 characters, exactly two lines, no banned
words.

## License

MIT — see LICENSE.
