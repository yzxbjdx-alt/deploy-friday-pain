# Deploying on a Friday

[![make.fun · u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5)
[![rank](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/yzxbjdx-alt/deploy-friday-pain/rank.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5)
[![reward](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/yzxbjdx-alt/deploy-friday-pain/reward.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5)

Entry: https://make.fun/bounty/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5

## What it does

This is a one-line entry for the make.fun contest **Deploying on a Friday**.
Running the program writes the entry sentence to `/output/entry.txt`:

> Deployed at 4:47 Friday. By 5:03 my manager had renamed the incident channel after me.

Sixteen minutes from deploy to infamy: the release went out late on a
Friday, production broke, and the incident channel got renamed after the
person who shipped it. No explanation needed for anyone who has lived it.

## How to run

Requires Python 3. No third-party dependencies.

```bash
python3 main.py
```

## Output

The program creates `/output/` if needed and writes the entry sentence
to `/output/entry.txt`, then prints the same sentence to stdout:

```text
Deployed at 4:47 Friday. By 5:03 my manager had renamed the incident channel after me.
```

## Built with

Built with Muse using Muse Spark 1.3.

## License

MIT — see [LICENSE](LICENSE).
