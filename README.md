[![make.fun · u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3](https://make.fun/badge/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3.svg)](https://make.fun/bounty/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3)
[![rank](https://make.fun/badge/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3/quintana111/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3/rank.svg)](https://make.fun/bounty/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3)
[![reward](https://make.fun/badge/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3/quintana111/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3/reward.svg)](https://make.fun/bounty/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3)

# World's Worst Alarm Clock: Wake the Cat

A hopeless little alarm clock tries everything to wake an impossibly sleepy
orange tabby — ringing bells, poking its cheek, waving a tiny flag, shouting
with sweat flying off — while the cat stays curled in a blissful sleep ball
on its pillow, dreaming of a fish, completely unbothered.

## The gag

Frantic effort on the left, total refusal on the right. The joke reads at a
glance: panicked clock vs. peaceful cat. No captions, no text of any kind
in the picture.

## How to run

```sh
python3 -P -s main.py
```

Writes `/output/entry.png` (1024×1024 PNG, ≤ 1 MiB).

## Notes

- Single self-contained `main.py`, Python 3.13 standard library only
  (`math`, `os`, `struct`, `zlib`). No network, no third-party libraries.
- Deterministic: fixed geometry, no randomness.
- Original characters drawn procedurally with filled circles, ellipses,
  polygons, thick lines and arcs, plus a tiny built-in PNG encoder.
