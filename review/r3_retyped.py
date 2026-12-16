
"""Is a module 'own code' or another row's module written again?  Normalised compression distance between the
executable skeleton of each file of a theory and every module of every other theory (0 = same text, 1 = unrelated).
Usage: python3 review/r3_retyped.py THEORY [threshold]"""
import sys, zlib, glob, os
sys.path.insert(0, '.')
from pathlib import Path
from harness import metadata as m
def sk(p): return m.skeleton(Path(p), open(p,'rb').read())
def c(b): return len(zlib.compress(b, 9))
def ncd(a, b):
    ca, cb = c(a), c(b)
    return (c(a + b) - min(ca, cb)) / max(ca, cb)
theory = sys.argv[1]; threshold = float(sys.argv[2]) if len(sys.argv) > 2 else 0.75
others = [p for p in glob.glob('theories/*/modules/*.py') if not p.startswith(f'theories/{theory}/')]
S = {p: sk(p) for p in others}
for own in sorted(glob.glob(f'theories/{theory}/modules/*.py')):
    a = sk(own)
    if len(a) < 200: continue
    best = sorted((ncd(a, b), p) for p, b in S.items() if len(b) > 200)[:3]
    print(os.path.basename(own), len(a), 'bytes;', '  '.join(f"{d:.2f} {p.replace('theories/','').replace('/modules/',':')}" for d, p in best), '  <-- look' if best[0][0] < threshold else '')
