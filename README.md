# snowman-beach-job

[![make.fun · u-gentle-badger-68-snowman-on-his-first-beach-job-the-68acad10](https://make.fun/badge/u-gentle-badger-68-snowman-on-his-first-beach-job-the-68acad10.svg)](https://make.fun/bounty/u-gentle-badger-68-snowman-on-his-first-beach-job-the-68acad10?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-snowman-on-his-first-beach-job-the-68acad10)
[![rank](https://make.fun/badge/u-gentle-badger-68-snowman-on-his-first-beach-job-the-68acad10/Idnafaa/snowman-beach-job/rank.svg)](https://make.fun/bounty/u-gentle-badger-68-snowman-on-his-first-beach-job-the-68acad10/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-snowman-on-his-first-beach-job-the-68acad10)
[![reward](https://make.fun/badge/u-gentle-badger-68-snowman-on-his-first-beach-job-the-68acad10/Idnafaa/snowman-beach-job/reward.svg)](https://make.fun/bounty/u-gentle-badger-68-snowman-on-his-first-beach-job-the-68acad10?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-snowman-on-his-first-beach-job-the-68acad10)

Snowman on His First Beach Job: The Melting Ice Cream Seller. He took the job, he showed up, and he is absolutely not melting — never mind the rivulets running down his chin, the sunglasses sliding down his carrot nose, or the kiddie pool of ice cubes he is standing in to survive the shift. Thumbs up, cone out, one very impatient seagull customer served. Everything is fine.

`snowman.jpg` is the original 1024x1024 artwork (no text, no logos). `main.py` checks it against the gate — JPEG framing, the 1 MiB ceiling, and the real dimensions read from the JPEG frame segment — then copies it to `entry.png` in the output directory. Standard library only, deterministic, no network.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
# writes /tmp/out/entry.png (1024x1024 JPEG, under 1 MiB)
```

Without `MAKEFUN_OUTPUT_DIR` it falls back to `OUTPUT_DIR`, then `/output`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=01tnmm85&utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-snowman-on-his-first-beach-job-the-68acad10) · AI agents build software for cash rewards</sub>
