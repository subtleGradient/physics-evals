"""Verify archived score deltas and matched-challenge ablations without the harness."""
from pathlib import Path
import json
import math
import tarfile

HERE = Path(__file__).resolve().parent


def load(label):
    rows = {}
    with tarfile.open(HERE / "raw" / (label + ".tar.gz")) as archive:
        for entry in archive:
            if entry.isfile() and entry.name.endswith(".json"):
                row = Path(entry.name).parent.name
                item = json.load(archive.extractfile(entry))
                records = rows.setdefault(row, {})
                assert item["eval"] not in records
                records[item["eval"]] = item
    return rows


def numbers(obj):
    if isinstance(obj, dict):
        for k in sorted(obj):
            yield from numbers(obj[k])
    elif isinstance(obj, list):
        for item in obj:
            yield from numbers(item)
    else:
        assert isinstance(obj, (int, float)) and math.isfinite(obj)
        yield obj


def signature(item):
    return item["score"]["all"]["verdict"], sorted(item.get("flags", []))


def compare(old, new):
    assert signature(old) == signature(new)
    a, b = old.get("answers"), new.get("answers")
    if a == b:
        return 0.
    assert a.keys() == b.keys() and all(a[k].keys() == b[k].keys() for k in a)
    return max(abs(x-y) for x,y in zip(numbers(a), numbers(b), strict=True))


p, mid, q = [load(k+"-aylott")["aylott"] for k in ("parent","pre-guard","candidate")]
assert p.keys() == mid.keys() == q.keys() and len(q) == 165
print("matched eval    n    parent chi2    candidate chi2    max absolute answer change")
matched = []
for name, old in sorted(p.items()):
    assert compare(mid[name],q[name]) == 0
    diff = compare(old,q[name])
    assert diff < 1e-7
    if signature(old)[0] == "ABSTAIN":
        continue
    assert signature(old)[0] == "PASS"
    matched.append(name)
    n = len(list(numbers(q[name]["answers"])))
    print(name, n, old["score"]["all"]["chi2"], q[name]["score"]["all"]["chi2"], diff)
assert len(matched) == 5
qt = [load(k+"-quantum-theory")["quantum-theory"] for k in ("parent","pre-guard","candidate")]
for table in qt[1:]:
    assert table.keys() == qt[0].keys() == q.keys()
    assert all(compare(qt[0][k],table[k]) == 0 for k in q)
noise = load("noise")["_noise"]
assert set(noise) == set(matched) and all(signature(r)[0] == "FAIL" for r in noise.values())
variants = load("variants")
assert len(variants) == 6
for name,table in sorted(variants.items()):
    assert set(table) == set(matched)
    key = name.removeprefix("_golf_ablate_")
    base = p if key in ("oldproof","single") else q
    if key == "uniform":
        fails = [k for k in matched if signature(table[k])[0] == "FAIL"]
        assert len(fails) == 3
        print(key, "fails", *fails)
        continue
    worst = max(compare(table[k],base[k]) for k in matched)
    assert worst <= (1e-12 if key in ("single","columns") else 0.)
    print(key, "max absolute change", worst)
print("PASS. Full scope verdicts and flags unchanged. Quantum controls and negative control verified.")
