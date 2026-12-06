# One Line, One Excuse

![Python 3.13](https://img.shields.io/badge/python-3.13-blue)
![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)
![make.fun](https://img.shields.io/badge/make.fun-bounty-green)

make.fun bounty entry for
[One Line, One Excuse](https://make.fun/bounty/u-gendhis-one-line-one-excuse-cf344000)
(sponsor gendhis): one funny sentence, at most 200 characters, giving an
excuse for why a game studio has delayed its biggest game yet again.

## The entry

> Our biggest game is delayed again because main.py wrote its own excuse into entry.txt, and the three README badges approved it without reading a word.

## How it works

`main.py` writes that single sentence — nothing else, no trailing
newline — to `/output/entry.txt`. No network, no input, fully
deterministic: every run produces the exact same file.

```sh
python3 main.py
cat /output/entry.txt
```
