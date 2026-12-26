"""Extract every PDF in the Mythology folder to plain text with page markers.

Writes one .txt per PDF into .freebuff/extract/text/ and a manifest.json with
page counts and character counts. Also extracts .docx/.pptx/.xlsx supporting
notes into .freebuff/extract/text_extra/ so they can be read as background.
"""
import json, os, re, sys, zipfile
from pathlib import Path

from pymupdf import open as pdf_open

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent / "text"
OUT.mkdir(parents=True, exist_ok=True)
EXTRA = Path(__file__).resolve().parent / "text_extra"
EXTRA.mkdir(parents=True, exist_ok=True)

SKIP_DIRS = {".freebuff"}


def slug(p: Path) -> str:
    return re.sub(r"[^A-Za-z0-9]+", "_", p.stem).strip("_").lower()


def extract_pdf(p: Path):
    doc = pdf_open(str(p))
    pages = []
    for i, page in enumerate(doc, 1):
        t = page.get_text("text") or ""
        pages.append(t)
    doc.close()
    text = "\n".join(f"\n===== PAGE {i} =====\n{t}" for i, t in enumerate(pages, 1))
    return text, pages


def docx_text(p: Path):
    try:
        with zipfile.ZipFile(p) as z:
            xml = z.read("word/document.xml").decode("utf-8", "ignore")
    except Exception as e:
        return f"[docx error: {e}]"
    xml = re.sub(r"</w:p>", "\n", xml)
    xml = re.sub(r"<w:tab[^>]*/>", "\t", xml)
    xml = re.sub(r"<[^>]+>", "", xml)
    import html
    return html.unescape(xml)


def pptx_text(p: Path):
    try:
        from pptx import Presentation
    except Exception as e:
        return f"[pptx unavailable: {e}]"
    out = []
    try:
        prs = Presentation(str(p))
        for i, slide in enumerate(prs.slides, 1):
            out.append(f"\n===== SLIDE {i} =====")
            for sh in slide.shapes:
                if sh.has_text_frame:
                    t = sh.text_frame.text.strip()
                    if t:
                        out.append(t)
                if getattr(sh, "has_table", False) and sh.has_table:
                    for row in sh.table.rows:
                        out.append(" | ".join(c.text.strip() for c in row.cells))
            if slide.has_notes_slide:
                n = slide.notes_slide.notes_text_frame.text.strip()
                if n:
                    out.append("[NOTES] " + n)
    except Exception as e:
        return f"[pptx error: {e}]"
    return "\n".join(out)


def xlsx_text(p: Path):
    try:
        import openpyxl
    except Exception as e:
        return f"[xlsx unavailable: {e}]"
    out = []
    try:
        wb = openpyxl.load_workbook(str(p), read_only=True, data_only=True)
        for ws in wb.worksheets:
            out.append(f"\n===== SHEET {ws.title} =====")
            for row in ws.iter_rows(values_only=True):
                vals = [str(v).strip() for v in row if v is not None and str(v).strip()]
                if vals:
                    out.append(" | ".join(vals))
    except Exception as e:
        return f"[xlsx error: {e}]"
    return "\n".join(out)


def main():
    manifest = {"pdfs": [], "extra": []}
    for p in sorted(ROOT.rglob("*.pdf")):
        if any(part in SKIP_DIRS for part in p.parts):
            continue
        rel = p.relative_to(ROOT).as_posix()
        text, pages = extract_pdf(p)
        s = slug(p)
        (OUT / f"{s}.txt").write_text(text, encoding="utf-8")
        manifest["pdfs"].append({
            "name": p.name, "rel": rel, "slug": s, "pages": len(pages),
            "chars": sum(len(x) for x in pages),
            "empty_pages": [i for i, x in enumerate(pages, 1) if len(x.strip()) < 20],
        })
        print(f"PDF {len(pages):3d} pages {sum(len(x) for x in pages):7d} chars  {rel}")
    for p in sorted(ROOT.rglob("*")):
        if any(part in SKIP_DIRS for part in p.parts) or not p.is_file():
            continue
        ext = p.suffix.lower()
        if ext == ".docx":
            t = docx_text(p)
        elif ext == ".pptx":
            t = pptx_text(p)
        elif ext == ".xlsx":
            t = xlsx_text(p)
        else:
            continue
        s = slug(p)
        (EXTRA / f"{s}.txt").write_text(t, encoding="utf-8")
        manifest["extra"].append({"name": p.name, "rel": p.relative_to(ROOT).as_posix(),
                                  "slug": s, "ext": ext, "chars": len(t)})
        print(f"EXTRA {ext:5s} {len(t):7d} chars  {p.relative_to(ROOT).as_posix()}")
    # The Morford chapter worksheets are a folder of .docx files (no PDF). Their plain text was
    # extracted earlier into text/morford_chapter_notes.txt with the same PAGE markers; keep the
    # manifest entry so the `mnotes` source in data/sources.py can load it.
    notes = OUT / "morford_chapter_notes.txt"
    if notes.exists():
        manifest["pdfs"].append({
            "name": "Morford Worksheets (Old and New Edition Notes)", "rel": "Morford Worksheets",
            "slug": "morford_chapter_notes", "pages": 24,
            "chars": len(notes.read_text(encoding="utf-8", errors="ignore")), "empty_pages": [],
        })
    (Path(__file__).resolve().parent / "manifest.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")


if __name__ == "__main__":
    main()
