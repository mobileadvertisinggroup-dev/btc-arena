import hashlib, os, glob, csv, sys, urllib.request, datetime as dt
from concurrent.futures import ThreadPoolExecutor
ROOT = sys.argv[1]; RAW = f"{ROOT}/raw"
def one(p):
    rel = os.path.relpath(p, RAW)            # monthly/1m/BTCUSDT/BTCUSDT-1m-2017-08.zip
    kind, iv, sym, name = rel.split("/")
    url = f"https://data.binance.vision/data/spot/{kind}/klines/{sym}/{iv}/{name}"
    cp = p + ".CHECKSUM"
    if not os.path.exists(cp):
        for i in range(4):
            try:
                with urllib.request.urlopen(url + ".CHECKSUM", timeout=60) as r: data = r.read(); break
            except Exception as e: err = e
        else: raise err
        open(cp, "wb").write(data)
    official = open(cp).read().split()[0]
    b = open(p, "rb").read()
    local = hashlib.sha256(b).hexdigest()
    return dict(kind=kind, interval=iv, symbol=sym, file=rel, source_url=url, bytes=len(b),
                sha256_local=local, sha256_official=official, checksum_match=local == official,
                file_mtime_utc=dt.datetime.fromtimestamp(os.path.getmtime(p), dt.timezone.utc).isoformat())
files = sorted(glob.glob(f"{RAW}/*/*/*/*.zip"))
with ThreadPoolExecutor(16) as ex: rows = list(ex.map(one, files))
with open(f"{ROOT}/manifest/download_manifest.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)
print(len(rows), "files;", sum(not r["checksum_match"] for r in rows), "mismatches;", sum(r["bytes"] for r in rows)/1e9, "GB")
