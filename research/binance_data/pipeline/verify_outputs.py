"""Check rebuilt files against OUTPUT_SHA256SUMS. Usage: verify_outputs.py <data_root> <sums_file>"""
import hashlib
import re
import sys
from pathlib import Path, PurePosixPath


def read_checksums(sums):
    checksums = {}
    with sums.open(encoding="utf-8") as file:
        for number, line in enumerate(file, 1):
            want, separator, rel = line.rstrip("\n").partition("  ")
            path = PurePosixPath(rel)
            if (not separator or not re.fullmatch(r"[0-9a-fA-F]{64}", want)
                    or not path.parts or path.is_absolute() or ".." in path.parts
                    or path.as_posix() != rel or "\\" in rel or ":" in rel
                    or rel in checksums):
                raise ValueError(f"Invalid checksum entry at line {number}")
            checksums[rel] = want.lower()
    if not checksums:
        raise ValueError("Empty checksum list")
    return checksums


def main(root, sums):
    root = Path(root).resolve()
    try:
        checksums = read_checksums(Path(sums))
        paths = {rel: root / rel for rel in checksums}
        for path in paths.values():
            if path.resolve() != path or (path.exists() and not path.is_file()):
                raise ValueError(f"Unsafe output path: {path.relative_to(root)}")
    except (OSError, ValueError, RuntimeError) as err:
        print(f"Verification failed: {err}", file=sys.stderr)
        return 1

    ok = bad = missing = 0
    for rel, path in paths.items():
        try:
            digest = hashlib.sha256()
            with path.open("rb") as file:
                for chunk in iter(lambda: file.read(1 << 20), b""):
                    digest.update(chunk)
        except FileNotFoundError:
            missing += 1
            print("MISSING", rel)
            continue
        except OSError as err:
            print(f"Verification failed for {rel}: {err.strerror}", file=sys.stderr)
            return 1
        if digest.hexdigest() == checksums[rel]:
            ok += 1
        else:
            bad += 1
            print("DIFFERS", rel)
    print(f"identical: {ok}, differ: {bad}, missing: {missing}")
    return int(bool(bad or missing))


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:]))
