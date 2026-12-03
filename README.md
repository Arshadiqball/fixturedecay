# fixturedecay

A model change is kept only when no fixture score drops.

`ship` is the new rule. It writes `kept.txt` only when that rule passes. The copied tool `promptdecay` is unchanged.

No API key. Python 3.11 or newer and the standard library.

## Run

```bash
python test_fixturedecay.py
```
