"""Check rebuilt files against the committed OUTPUT_SHA256SUMS. Usage: verify_outputs.py <data_root> <sums_file>"""
import hashlib, os, sys
root, sums = sys.argv[1], sys.argv[2]
ok = bad = missing = 0
for line in open(sums):
    want, rel = line.strip().split("  ", 1)
    p = os.path.join(root, rel)
    if not os.path.exists(p): missing += 1; print("MISSING", rel); continue
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""): h.update(b)
    if h.hexdigest() == want: ok += 1
    else: bad += 1; print("DIFFERS", rel)
print(f"identical: {ok}, differ: {bad}, missing: {missing}")
sys.exit(0 if bad == missing == 0 else 1)
