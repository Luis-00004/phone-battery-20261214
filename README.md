# What Your Phone Battery Really Thinks of You

[![make.fun](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1.svg)](https://make.fun/c/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)
[![rank](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/Luis-00004/phone-battery-20261214/rank.svg)](https://make.fun/c/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)
[![reward](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/Luis-00004/phone-battery-20261214/reward.svg)](https://make.fun/c/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)

> I'm at 3%. Passenger review: one star — charged in a hot car, called it self-care, rated himself five stars.

A one-line entry (19 words) for the make.fun bounty "What Your Phone Battery Really Thinks of You": a phone battery on its last 3% delivering a brutally honest verdict on its owner's life choices.

The mechanism is a rideshare-rating reversal. The battery files the review and the owner becomes the problem passenger: one star, earned by one specific ordinary-week detail — charging the phone in a hot car and calling it self-care — while he still rates himself five stars.

## How to run

```bash
python3 main.py            # writes the line to /output/entry.txt
python3 main.py out.txt    # writes the line to out.txt instead
```

`main.py` is stdlib-only Python. It composes the line from named beat constants, creates the output directory if needed, writes the exact line with no trailing newline, and exits 0. Passing more than one argument is a usage error.

The same line is also committed as `entry.txt`.

## License

MIT — see [LICENSE](LICENSE).
