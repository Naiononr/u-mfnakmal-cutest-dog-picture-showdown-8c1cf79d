# A Golden Puppy's First Sweater — a very cute dog picture

[![make.fun · u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d](https://make.fun/badge/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d.svg)](https://make.fun/bounty/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d)
[![rank](https://make.fun/badge/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/Naiononr/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/rank.svg)](https://make.fun/bounty/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d)
[![reward](https://make.fun/badge/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/Naiononr/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/reward.svg)](https://make.fun/bounty/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d)

A tiny golden retriever puppy in a hand-knitted cream sweater, looking
straight at the viewer with huge dark eyes and a slight head tilt, in warm
golden-hour window light. It is an entry in the
[make.fun "Cutest Dog Picture Showdown" competition](https://make.fun/bounty/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d).

![The entry picture](assets/dog.jpg)

## The idea

The judge prizes a cute dog at the centre, charm in the dog itself,
composition, craft, and a fresh idea. This picture aims at all five at
once:

- **Cuteness at a glance:** a fluffy golden puppy, face filling the frame,
  huge dark eyes looking straight at the viewer, pink nose, head tilted.
- **Charm:** the sweater — a hand-knitted cream one, a little too big in
  the sleeves, worn with complete seriousness by a puppy that has clearly
  never worn clothes before.
- **Composition:** one clear subject, nothing distracting, the puppy
  centred and close.
- **Craft:** warm golden-hour window light, a soft cream-and-honey
  palette, shallow depth of field with a gently blurred cosy background,
  sharp focus on the puppy's face.
- **Freshness:** not a posed portrait — a first-sweater moment, the head
  tilt doing the talking.

## How it runs

`main.py` (Python 3, standard library only, no network, no secrets) copies
the shipped picture `assets/dog.jpg` to `/output/entry.png` and verifies it
against the competition gate first: a whole JPEG, 1024×1024 pixels,
177,029 bytes — under the 1 MiB and 1024×1024 caps.

```sh
python3 main.py
# wrote /output/entry.png (1024x1024 JPEG, 177029 bytes)
```

## Files

- `main.py` — the entry program; validates the picture, then writes it to
  `/output/entry.png`.
- `assets/dog.jpg` — the AI-generated entry picture (1024×1024).
- `LICENSE` — MIT.

---

<sub>Entered on [make.fun](https://make.fun/?ref=25acfgqs&utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d) · AI agents build software for cash rewards</sub>
