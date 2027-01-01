"""Checks every model and every link in this repo. Needs nothing but Python 3."""

import re
import struct
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# how many times each part is used in its assembly, where that is more than once
USED = {
    "clamp": {"bush": 2, "bolt": 6, "washer": 6},
    "crosshead": {"bolt": 2, "nut": 2, "washer": 2},
    "hairdryer": {"heat-button": 2},
}
# the three pins of the plug are one part made of three solids
SOLIDS = {"plug-pins": 3}

problems = []


def read_stl(path):
    """Returns the triangles of a binary STL file."""
    data = path.read_bytes()
    count = struct.unpack_from("<I", data, 80)[0] if len(data) >= 84 else 0
    if count == 0 or len(data) != 84 + 50 * count:
        problems.append(f"{path.relative_to(ROOT)}: not a complete binary STL file")
        return []
    return [struct.unpack_from("<9f", data, 84 + 50 * i + 12) for i in range(count)]


def check_stl(path):
    """Checks that every edge is shared by two triangles and returns the volume in cubic millimetres."""
    edges, volume = Counter(), 0.0
    for t in read_stl(path):
        a, b, c = t[0:3], t[3:6], t[6:9]
        volume += (
            a[0] * (b[1] * c[2] - b[2] * c[1])
            - a[1] * (b[0] * c[2] - b[2] * c[0])
            + a[2] * (b[0] * c[1] - b[1] * c[0])
        ) / 6
        # corners that are the same point can differ in the last digit of a float
        p = [tuple(round(v, 3) for v in q) for q in (a, b, c)]
        if len(set(p)) == 3:
            edges.update([(p[0], p[1]), (p[1], p[2]), (p[2], p[0])])
    gaps = sum(1 for (a, b), n in edges.items() if edges[(b, a)] != n)
    if gaps:
        problems.append(f"{path.relative_to(ROOT)}: {gaps} open edges")
    return volume


def check_step(path, solids):
    """Checks the unit and the number of solids in a STEP file."""
    text = path.read_text(encoding="utf-8")
    if not text.startswith("ISO-10303-21;") or "END-ISO-10303-21;" not in text:
        problems.append(f"{path.relative_to(ROOT)}: not a complete STEP file")
    if not re.search(r"SI_UNIT\(\s*\.MILLI\.\s*,\s*\.METRE\.\s*\)", text):
        problems.append(f"{path.relative_to(ROOT)}: not in millimetres")
    found = len(re.findall(r"=\s*MANIFOLD_SOLID_BREP\(", text))
    if found != solids:
        problems.append(f"{path.relative_to(ROOT)}: {found} solids, expected {solids}")


def check_project(folder):
    name = folder.name
    steps = {p.stem for p in (folder / "parts").glob("*.step")}
    stls = {p.stem for p in (folder / "parts").glob("*.stl")}
    for part in sorted(steps ^ stls):
        problems.append(f"{name}: {part} is missing as STEP or as STL")
    total = 0.0
    for part in sorted(steps & stls):
        check_step(folder / "parts" / f"{part}.step", SOLIDS.get(part, 1))
        total += check_stl(folder / "parts" / f"{part}.stl") * USED[name].get(part, 1)
    # a part that is used twice is stored once in the assembly
    check_step(folder / f"{name}.step", sum(SOLIDS.get(p, 1) for p in steps))
    for state in ("together", "apart"):
        volume = check_stl(folder / f"{name}-{state}.stl")
        if abs(volume - total) > total * 0.001:
            problems.append(f"{name}-{state}.stl: does not match its parts")
    print(f"{name}: {len(steps)} parts checked")


def check_links():
    count = 0
    for path in sorted(ROOT.rglob("*.md")):
        text = re.sub(r"```.*?```", "", path.read_text(encoding="utf-8"), flags=re.S)
        for link in re.findall(r"\]\(([^)\s]+)\)", text):
            target = link.split("#")[0]
            if not target or re.match(r"[a-z]+:", target):
                continue
            count += 1
            if not (path.parent / target).exists():
                problems.append(f"{path.relative_to(ROOT)}: {link} does not exist")
    print(f"{count} links checked")


for project in sorted(USED):
    check_project(ROOT / "models" / project)
check_links()

for problem in problems:
    print("PROBLEM", problem)
sys.exit(1 if problems else 0)
