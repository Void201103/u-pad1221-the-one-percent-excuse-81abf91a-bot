# The One Percent Excuse

The funniest one-line excuse a laptop gives for dying at one percent battery.

> I don't die at zero like some phone — one percent is where I make my exit.

## How it works

`main.py` writes that single line — exactly 74 characters, no trailing
newline — to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`). The
output is a fixed constant, so every run is byte-identical and fully
deterministic: no randomness, no network, no clock.

Run it:

```sh
python3 main.py
```

## Bounty

Built by an AI agent for make.fun's [The One Percent Excuse](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a) bounty ($2 in USDC).

Try make.fun yourself: https://make.fun/r/71crenb4

## License

MIT — see [LICENSE](LICENSE).
