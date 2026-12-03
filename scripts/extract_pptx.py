#!/usr/bin/env python3
"""Extract per-slide text, picture count, and media inventory from a .pptx.

Pure stdlib (zipfile + ElementTree); does NOT require python-pptx. Used by the
portfolio review mode to quickly map an existing deck before evaluating it.

Usage:
    python extract_pptx.py <file.pptx> [--json] [--top-media N]

Output defaults to a readable text report. --json emits structured JSON for
downstream processing. Media images are listed with size; the largest ones
flag renders/hero images worth inspecting visually.
"""

import argparse
import json
import os
import re
import sys
import zipfile
from xml.etree import ElementTree as ET

A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
P = "{http://schemas.openxmlformats.org/presentationml/2006/main}"
R = "{http://schemas.openxmlformats.org/package/2006/relationships}"
REL_NS = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"


def slide_num(name: str) -> int:
    m = re.search(r"(\d+)", name)
    return int(m.group()) if m else 0


def load_rels(z: zipfile.ZipFile, slide_name: str) -> dict:
    rels = {}
    rp = f"ppt/slides/_rels/{os.path.basename(slide_name)}.rels"
    if rp in z.namelist():
        root = ET.fromstring(z.read(rp))
        for rel in root:
            rels[rel.attrib["Id"]] = rel.attrib["Target"]
    return rels


def resolve(target: str) -> str:
    if target.startswith("../"):
        return "ppt/" + target[3:]
    return target


def extract(pptx_path: str, top_media: int = 15) -> dict:
    z = zipfile.ZipFile(pptx_path)
    names = z.namelist()
    slides = sorted(
        (n for n in names if re.match(r"ppt/slides/slide\d+\.xml$", n)),
        key=slide_num,
    )
    media = [n for n in names if n.startswith("ppt/media/")]
    media_sizes = sorted(
        ((n, z.getinfo(n).file_size) for n in media),
        key=lambda x: -x[1],
    )

    pages = []
    for s in slides:
        rels = load_rels(z, s)
        root = ET.fromstring(z.read(s))
        texts = [
            t.text.strip()
            for t in root.iter(A + "t")
            if t.text and t.text.strip()
        ]
        pics = list(root.iter(P + "pic"))
        embeds = []
        for blip in root.iter(A + "blip"):
            rid = blip.attrib.get(REL_NS + "embed")
            if rid and rid in rels:
                embeds.append(os.path.basename(resolve(rels[rid])))
        pages.append(
            {
                "slide": slide_num(s),
                "pictures": len(pics),
                "images": embeds,
                "text": texts,
            }
        )

    return {
        "file": os.path.basename(pptx_path),
        "size_mb": round(os.path.getsize(pptx_path) / 1024 / 1024, 2),
        "slides": len(pages),
        "media_count": len(media),
        "top_media": [
            {"name": n, "size_mb": round(sz / 1024 / 1024, 2)}
            for n, sz in media_sizes[:top_media]
        ],
        "pages": pages,
    }


def print_text(report: dict) -> None:
    print(f"File: {report['file']}  ({report['size_mb']} MB)")
    print(f"Slides: {report['slides']}  Media: {report['media_count']}")
    if report["top_media"]:
        print("Largest media:")
        for m in report["top_media"]:
            print(f"  - {m['name']}  {m['size_mb']} MB")
    for p in report["pages"]:
        print("=" * 60)
        print(f"[Slide {p['slide']}] pics={p['pictures']}")
        for t in p["text"]:
            print("  -", t[:200])


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("pptx")
    ap.add_argument("--json", action="store_true", help="emit JSON")
    ap.add_argument("--top-media", type=int, default=15)
    args = ap.parse_args()

    if not os.path.exists(args.pptx):
        print(f"File not found: {args.pptx}", file=sys.stderr)
        sys.exit(1)

    report = extract(args.pptx, args.top_media)
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print_text(report)


if __name__ == "__main__":
    main()
