# Tools

[`check.py`](check.py) checks the whole repo with nothing but Python 3:

```bash
python3 tools/check.py
```

| Check | What it catches |
| --- | --- |
| Every part is there as STEP and STL | A part saved in only one format |
| Every STL file is watertight | A hole in the surface, which a printer cannot handle |
| Every STEP file is in millimetres and holds the right number of solids | A wrong unit or a lost part |
| An assembly has as much material as its parts together | An assembly that was not saved again after a part changed |
| Every link and picture in the notes exists | A file that was moved or renamed |
