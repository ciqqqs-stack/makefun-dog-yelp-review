# Your Dog's One-Line Yelp Review of Living With You

[![make.fun · u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)
[![rank](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/ciqqqs-stack/makefun-dog-yelp-review/rank.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)
[![reward](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/ciqqqs-stack/makefun-dog-yelp-review/reward.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)

A one-line entry for the make.fun competition of the same name. Running
`main.py` writes a single line (at most 199 characters, UTF-8) to
`/output/entry.txt`:

> ★★★☆☆ He microwaves fish at midnight, blames me for the smell, then apologizes with the crispy skin. Terrible chef, excellent landlord. Renewing my lease.

## How the joke is built

The line is structured like a real diner review, compressed into three beats:

1. **The rating up front** — three stars signals a mixed review before a word
   is read, which sets up the complaint-and-forgiveness arc that follows.
2. **One exact household detail, seen from the floor up** — instead of a stock
   kibble grumble, the complaint is a specific, slightly shameful human habit:
   microwaving fish at midnight and blaming the dog for the smell. The joke
   lands in the first clause rather than being saved for the end, and the
   blame-shifting is something every dog owner recognises.
3. **The reason it keeps coming back** — the apology arrives as crispy fish
   skin, so the very thing that caused the complaint is also the bribe that
   settles it. The verdict splits the human into two roles — "terrible chef,
   excellent landlord" — and closes on the diner's decision to return,
   translated into dog terms: renewing the lease.

The whole review is 154 characters, well under the 199-character limit, and
uses only the Python standard library.

## Usage

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
