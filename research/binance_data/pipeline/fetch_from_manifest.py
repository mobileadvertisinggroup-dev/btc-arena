"""Download exactly the files listed in the manifest and verify each against it.

Usage: python3 -I fetch_from_manifest.py <data_root> [manifest_csv]
- Skips files already present whose SHA-256 matches the manifest (no re-download).
- A downloaded file is written only if its SHA-256 equals the manifest's official hash.
- The official .CHECKSUM file is saved next to each zip and must agree with the manifest.
Exit code 1 if any file is missing upstream, mismatched or failed.
"""
import csv, hashlib, os, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor

def sha256_bytes(b): return hashlib.sha256(b).hexdigest()

def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""): h.update(chunk)
    return h.hexdigest()

def get(url, tries=4):
    for i in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=120) as r: return r.read()
        except Exception as e:
            err = e; time.sleep(2 ** i)
    raise RuntimeError(f"{url}: {err}")

def process(root, row):
    path = os.path.join(root, "raw", row["file"]); want = row["sha256_official"]
    os.makedirs(os.path.dirname(path), exist_ok=True)
    try:
        cpath = path + ".CHECKSUM"
        if not os.path.exists(cpath):
            open(cpath, "wb").write(get(row["source_url"] + ".CHECKSUM"))
        if open(cpath).read().split()[0] != want:
            return "checksum_file_disagrees_with_manifest", row["file"]
        if os.path.exists(path) and sha256_file(path) == want:
            return "already_verified", row["file"]
        data = get(row["source_url"])
        if sha256_bytes(data) != want:
            return "sha256_mismatch", row["file"]
        tmp = path + ".part"; open(tmp, "wb").write(data); os.replace(tmp, path)
        return "downloaded_verified", row["file"]
    except Exception as e:
        return "error", f"{row['file']}: {e}"

def main(root, manifest):
    rows = list(csv.DictReader(open(manifest)))
    counts, problems = {}, []
    with ThreadPoolExecutor(8) as ex:
        for status, detail in ex.map(lambda r: process(root, r), rows):
            counts[status] = counts.get(status, 0) + 1
            if status not in ("already_verified", "downloaded_verified"): problems.append(f"{status}: {detail}")
    print(f"{len(rows)} files in manifest:", counts)
    for p in problems: print("  PROBLEM", p)
    return 1 if problems else 0

if __name__ == "__main__":
    root = sys.argv[1]
    sys.exit(main(root, sys.argv[2] if len(sys.argv) > 2 else os.path.join(root, "manifest", "download_manifest.csv")))
