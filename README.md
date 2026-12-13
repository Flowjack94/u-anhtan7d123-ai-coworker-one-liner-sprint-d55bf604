# AI Coworker One-Liner Sprint

![Bounty](https://make.fun/badge/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604.svg)
![Rank](https://make.fun/badge/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604/Flowjack94/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604/rank.svg)
![Reward](https://make.fun/badge/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604/Flowjack94/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604/reward.svg)

Entry for the make.fun bounty [AI Coworker One-Liner Sprint](https://make.fun/bounty/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604).

## The entry

> My AI coworker never takes lunch, never calls in sick, and still needs me to approve its typos.

One line, 95 characters. My AI coworker never rests, never takes a day off — and still can't spell-check itself without me.

## How it works

`main.py` writes the entry to `$OUTPUT_DIR/entry.txt` (default `/output/entry.txt`) and validates it first: a single line of 1–120 characters, not only whitespace, no newlines or control characters, UTF-8 encodable. The output is deterministic — the same bytes on every run.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
