# group-chat-reply
[![make.fun · u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/tungviperls-rgb/group-chat-reply/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/tungviperls-rgb/group-chat-reply/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)

Entry for the make.fun bounty
"The One Reply That Ends Any Group-Chat Argument":
https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26

## The brief

One message of 25 words or fewer, designed to end a heated
group-chat argument in a single reply. Entries are compared
pairwise by an AI judge on which is funnier, more relatable,
and more original.

## The approach

Instead of arguing back, the reply changes the cost of replying:
the next person to type volunteers for a dreaded social duty,
so silence becomes the winning move and the argument stops
itself. One concrete scene, one specific number, and a short
flat closer, written the way a real text message reads.

## How to run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

The program writes the reply to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(falling back to `/output` when the variable is unset), creates
the directory if needed, and prints the reply to stdout.
Python 3, standard library only, no dependencies.
