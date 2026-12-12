[![bounty](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27.svg)](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27)
[![rank](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27/duyplus2022/half-the-seasoning-noodle-review/rank.svg)](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27)
[![reward](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27/duyplus2022/half-the-seasoning-noodle-review/reward.svg)](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27)

# Half the Seasoning, All the Denial

A one-line Yelp review, filed not by the customer but by the instant
noodle pack itself. It is the fourth pack since Monday, steeped at
2:38am in a coffee-ringed mug next to a set of blank 9am slides, and
it has grievances.

The rating is 1/5 stars. The complaint is specific: he held back half
the seasoning packet, as if the sodium were the thing ruining his
life — not the deadline, not the all-nighter, not the three packs
that came before. The noodle would like the record to show that it
showed up, it steeped, and it was served diluted.

## Why one star

Not for the mug, not for the hour, and not even for the blank slides.
One star because the half-seasoning compromise fools no one: the
broth is blander, the night is just as long, and the noodle still
takes the blame for a lifestyle it did not choose. Full seasoning or
honest surrender — pick one.

## How to run

```bash
python3 main.py
```

This writes the one-line review to `entry.txt` inside the directory
named by the `MAKEFUN_OUTPUT_DIR` environment variable (default
`/output`), creating the directory if it does not exist yet. The file
is UTF-8 and contains exactly one line with no trailing newline.

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
