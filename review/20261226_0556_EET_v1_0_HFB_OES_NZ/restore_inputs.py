"""Recover the ten omitted external files, using the original digest manifest."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import sys
import tempfile
from urllib.parse import urlsplit
from urllib.request import build_opener, HTTPRedirectHandler, Request

ROOT = Path(__file__).resolve().parent
SOURCES = ROOT / "source"
FILES = frozenset({
    "2013-HFB24.txt", "hfb17.lme", "hfb17.o2", "hfb24.o2", "hfb27.lme",
    "hfb27.o2", "jitr_mass_HFB24.dat", "mass.mas03", "mass.mas12", "nseos_hfb24.data"
})
ALLOWED = frozenset({"raw.githubusercontent.com", "amdc.impcas.ac.cn"})


def validate_url(url):
    u = urlsplit(url)
    if u.scheme != "https" or u.netloc not in ALLOWED or u.query or u.fragment:
        raise ValueError(f"Unexpected download URL {url!r}")
    return url


class StrictRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return super().redirect_request(req, fp, code, msg, headers, validate_url(newurl))


def manifest():
    if SOURCES.is_symlink() or not SOURCES.is_dir():
        raise ValueError("Expected the package source/ directory, not a symlink")
    entries = json.loads((SOURCES / "table_sources.json").read_text(encoding="utf-8"))
    rows = [e for e in entries if e['file'] in FILES]
    if len(rows) != len(FILES) or {e["file"] for e in rows} != FILES:
        raise ValueError("Missing or repeated source manifest entry")
    for e in rows:
        validate_url(e['url'])
        if type(e['bytes']) is not int or not 0 < e['bytes'] < 10_000_000:
            raise ValueError(f"Invalid size for {e['file']}")
        if len(e['sha256']) != 64 or any(c not in '0123456789abcdef' for c in e['sha256']):
            raise ValueError(f"Invalid SHA-256 for {e['file']}")
    return rows


def verify(path, row):
    if path.is_symlink() or not path.is_file():
        raise ValueError(f"{row['file']} must be a regular file")
    if path.stat().st_size != row['bytes']:
        raise ValueError(f"{row['file']} byte count mismatch")
    if hashlib.sha256(path.read_bytes()).hexdigest() != row['sha256']:
        raise ValueError(f"{row['file']} SHA-256 mismatch")


def restore(from_dir=None):
    rows = manifest()
    pending = []
    for row in rows:
        target = SOURCES / row["file"]
        if target.is_symlink() or target.exists():
            verify(target,row)
            print("Verified existing",row["file"])
        else:
            pending.append(row)
    if pending:
        client = build_opener(StrictRedirect()) if from_dir is None else None
        with tempfile.TemporaryDirectory(prefix='.restore-',dir=SOURCES) as tmp:
            for row in pending:
                name = row["file"]
                staged = Path(tmp) / name
                if from_dir is not None:
                    original = from_dir / name
                    verify(original,row)
                    shutil.copyfile(original,staged)
                else:
                    req = Request(row["url"],headers={"User-Agent":"OES-mass-audit/1.0"})
                    with client.open(req,timeout=60) as response:
                        validate_url(response.geturl())
                        staged.write_bytes(response.read(row["bytes"]+1))
                verify(staged,row)
                print("Verified input",name)
            for row in pending:
                name = row["file"]
                target = SOURCES / name
                # Exclusive creation also protects files added after initial verification.
                with (Path(tmp)/name).open('rb') as src, target.open('xb') as dst:
                    shutil.copyfileobj(src,dst)
                verify(target,row)
                print("Restored",name)
    print(f"Verified {len(rows)} files by byte count and SHA-256, {len(pending)} restored.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--from-dir",type=Path,help="Local directory holding original files, no downloads")
    args = parser.parse_args()
    try:
        restore(args.from_dir)
    except (OSError,ValueError,TypeError,KeyError) as err:
        sys.exit(f"Restore stopped. No existing files overwritten. {err}")
