"""Download exactly the files listed in the manifest and verify each against it.

Usage: python3 -I fetch_from_manifest.py <data_root> [manifest_csv]
- Skips files already present whose SHA-256 matches the manifest (no re-download).
- A downloaded file is written only if its SHA-256 equals the manifest's official hash.
- The official .CHECKSUM file is saved next to each zip and must agree with the manifest.
Exit code 1 if any file is missing upstream, mismatched or failed.
"""
import csv, hashlib, os, re, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path, PurePosixPath
from tempfile import NamedTemporaryFile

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


def destination(root, row):
    rel = row.get("file", "")
    parts = PurePosixPath(rel).parts
    if len(parts) != 4 or "/".join(parts) != rel:
        raise ValueError("Invalid download manifest path")
    kind, interval, symbol, name = parts
    periods = {"monthly": r"[0-9]{4}-[0-9]{2}", "daily": r"[0-9]{4}-[0-9]{2}-[0-9]{2}"}
    if kind not in periods or interval not in ("1m", "1h") or not re.fullmatch(r"[A-Z0-9]+", symbol):
        raise ValueError("Invalid download manifest identity")
    match = re.fullmatch(f"{symbol}-{interval}-({periods[kind]})" + r"\.zip", name)
    if match is None:
        raise ValueError("Invalid download manifest filename")
    date.fromisoformat(match[1] + ("-01" if kind == "monthly" else ""))
    url = f"https://data.binance.vision/data/spot/{kind}/klines/{symbol}/{interval}/{name}"
    if row.get("source_url") != url or not re.fullmatch(r"[0-9a-f]{64}", row.get("sha256_official", "")):
        raise ValueError("Invalid download manifest provenance")
    path = Path(root).resolve() / "raw" / rel
    sidecar = path.with_name(path.name + ".CHECKSUM")
    for candidate in (path, sidecar):
        if candidate.resolve() != candidate or (candidate.exists() and not candidate.is_file()):
            raise ValueError("Unsafe download destination")
    return path, sidecar


def save_verified(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(dir=path.parent, prefix=path.name + ".", suffix=".part", delete=False) as file:
        tmp = Path(file.name)
        try:
            file.write(data)
            file.close()
            os.replace(tmp, path)
        finally:
            tmp.unlink(missing_ok=True)


def process(root, row):
    try:
        path, sidecar = destination(root, row)
        want = row["sha256_official"]
        from_disk = sidecar.exists()
        checksum = sidecar.read_bytes() if from_disk else get(row["source_url"] + ".CHECKSUM")
        tokens = checksum.decode("ascii").split()
        if len(tokens) != 2 or tokens[0] != want or tokens[1].removeprefix("*") != path.name:
            return "checksum_file_disagrees_with_manifest", row["file"]
        if not from_disk:
            save_verified(sidecar, checksum)
        if path.exists() and sha256_file(path) == want:
            return "already_verified", row["file"]
        data = get(row["source_url"])
        if sha256_bytes(data) != want:
            return "sha256_mismatch", row["file"]
        save_verified(path, data)
        return "downloaded_verified", row["file"]
    except Exception as e:
        return "error", f"{row.get('file', '<missing>')}: {e}"

def main(root, manifest):
    try:
        with open(manifest, encoding="utf-8", newline="") as file:
            reader = csv.DictReader(file, strict=True)
            fields = reader.fieldnames or []
            if len(fields) != len(set(fields)) or not {"file", "source_url", "sha256_official"}.issubset(fields):
                raise ValueError("Invalid download manifest columns")
            rows = list(reader)
        if not rows or any(None in row or any(value is None for value in row.values()) for row in rows):
            raise ValueError("Empty or malformed download manifest")
        destinations = [destination(root, row)[0] for row in rows]
        if len(destinations) != len(set(destinations)):
            raise ValueError("Duplicate download destination")
    except (OSError, ValueError, csv.Error) as err:
        print(f"Invalid download manifest: {err}", file=sys.stderr)
        return 1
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
