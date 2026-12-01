#!/usr/bin/env python3
"""Hands-free CIS 6280 course watcher & PDF extractor for scheduled GitHub Actions.

Checks https://jiataogu.me/cis6280-world-models/ for any newly published lecture PDFs,
downloads and extracts new PDFs into raw-material/extracted/ (updating index.json),
and skips already-extracted lectures cleanly.
"""
from __future__ import annotations

import hashlib
import json
import re
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COURSE_URL = "https://jiataogu.me/cis6280-world-models/"
EXT_DIR = ROOT / "raw-material" / "extracted"
TMP_PDF_DIR = ROOT / "raw-material" / "lectures"


def main() -> int:
    EXT_DIR.mkdir(parents=True, exist_ok=True)
    TMP_PDF_DIR.mkdir(parents=True, exist_ok=True)

    try:
        req = urllib.request.Request(COURSE_URL, headers={"User-Agent": "Mozilla/5.0"})
        html = urllib.request.urlopen(req, timeout=20).read().decode("utf-8", errors="ignore")
    except Exception as exc:
        print(f"SKIP: could not reach {COURSE_URL}: {exc}")
        return 0

    pdfs = sorted(set(re.findall(r"lectures/[a-zA-Z0-9_.\-]+\.pdf", html)))
    index_path = EXT_DIR / "index.json"
    existing = json.loads(index_path.read_text(encoding="utf-8")) if index_path.is_file() else []
    by_stem = {item["stem"]: item for item in existing}

    new_count = 0
    for rel in pdfs:
        fname = Path(rel).name
        stem = Path(rel).stem
        out_txt = EXT_DIR / f"{stem}.txt"
        if stem in by_stem and out_txt.is_file():
            continue
        url = COURSE_URL + rel
        print(f"NEW LECTURE DETECTED: {fname}")
        try:
            from pypdf import PdfReader
            import io

            data = urllib.request.urlopen(
                urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=45
            ).read()
            reader = PdfReader(io.BytesIO(data))
            pages = [f"=== PAGE {i}/{len(reader.pages)} ===\n{(p.extract_text() or '').strip()}" for i, p in enumerate(reader.pages, 1)]
            full_txt = "\n\n".join(pages) + "\n"
            out_txt.write_text(full_txt, encoding="utf-8")
            by_stem[stem] = {
                "stem": stem,
                "pdf_file": fname,
                "pdf_sha256": hashlib.sha256(data).hexdigest(),
                "extracted_file": f"raw-material/extracted/{out_txt.name}",
                "extracted_sha256": hashlib.sha256(out_txt.read_bytes()).hexdigest(),
                "pages": len(reader.pages),
                "chars": len(full_txt),
            }
            new_count += 1
        except Exception as exc:
            print(f"WARN: failed to ingest {fname}: {exc}")

    if new_count:
        ordered = [by_stem[k] for k in sorted(by_stem)]
        index_path.write_text(json.dumps(ordered, indent=2) + "\n", encoding="utf-8")
        print(f"Ingested {new_count} new lecture PDF(s) -> {index_path}")
    else:
        print(f"Up to date: all {len(pdfs)} published CIS 6280 lecture PDFs already extracted.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
