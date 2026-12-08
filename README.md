# u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b

[![make.fun · u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=bounty)

Entry for the make.fun bounty **One Sentence That Fixes Coding Agents** ($2.00 in prizes).

## The sentence

> Before calling any function, open the library's own docs and quote the exact signature; if you cannot find it, say so instead of inventing the call.

148 characters. A system-prompt line for AI coding agents that targets a real
failure mode — hallucinated APIs — and closes the verification loop: check the
real docs first, quote the exact signature, and admit it when the call cannot
be found instead of inventing one.

## How it works

`main.py` (pure Python standard library, no dependencies, no network) writes
the sentence above to `/output/entry.txt` and prints it with its character
count.

```sh
python3 main.py
```

## License

MIT — see `LICENSE`.
