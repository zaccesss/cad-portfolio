# Contributing

Thanks for looking at this project. A corrected size, a file that opens better or a clearer note is welcome. For anything larger, open an issue first so we can agree on it before you spend time on it.

## Where things go

| Path | What belongs there |
| --- | --- |
| `models/<name>/` | The assembly: one STEP file and two STL files |
| `models/<name>/parts/` | Every part on its own, as STEP and STL |
| `drawings/` | The flat drawings with their sizes, as DXF and as pictures |
| `docs/` | How each project was worked out and the size of every part |

## What must stay true

- Everything is in millimetres.
- The drawings decide. Where a model and a drawing disagree, the model is wrong.
- A size the drawing does not give is listed in [docs/models.md](docs/models.md#what-the-drawings-do-not-say).
- Every part is a closed solid. No two parts of an assembly cut into each other.

## Before you open a pull request

You need Python 3 and nothing else:

```bash
python3 tools/check.py
```

It checks that every part is there in both formats, that each STL file is watertight and that the links in the notes work. It cannot tell whether a size is right. Measure the part you changed as well. Add a line to [CHANGELOG.md](CHANGELOG.md) under `Unreleased`.

## Branches and commits

Branch from `main` with a short prefix, such as `fix/cap-height` or `docs/thread-pitch`. Commit subjects take the form `type: what it does`, in 72 characters or fewer.

## Using AI

AI tools are welcome within my [AI policy](https://github.com/zaccesss/ai-policy), also [on my site](https://isaacadjei.me/ai-policy). **Every pull request must say how AI was used, even when the answer is None.** Write your own issue and pull request titles and descriptions, understand everything you submit and test it before you open it.

## The full guide

> [!NOTE]
> My general guide is in [zaccesss/contribute](https://github.com/zaccesss/contribute) and on [my site](https://isaacadjei.me/contribute). This file takes precedence where the two differ. Everyone taking part follows the [code of conduct](CODE_OF_CONDUCT.md).
