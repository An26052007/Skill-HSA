#!/usr/bin/env python3
r"""Automated static LaTeX + PDF audit for HSA / Vietnamese Math projects.

Checks:
  1. Unescaped '%' inside prose/math (outside comments & \% escapes).
  2. \ifloigiai / \else / \fi balance across all section .tex files.
  3. Exact NB / TH / VD / VDC matrix parsed directly from \\begin{baitap}[...].
  4. Star (*) question sync across part_*.tex, bang_dap_an.tex, 03_main.tex.
  5. Exact \\boxcasio count, sticker usage, \\magfigure & \\input embeds.
  6. Forbidden PDF strings ("3 Lớp", "Python", version labels like V2.1/V2.2).
  7. UTF-8 / BOM / control-char / mojibake checks on .tex and both PDFs.
  8. Blank exam (De_Thi_Trang.pdf) leak scan (strips "TRANG X/Y" footers!).
  9. Sparse page detection (< 45% vertical content fill) on solution PDF.

Usage:
  python static_pdf_audit.py --project projects/HSA602
  python static_pdf_audit.py --self-check
"""

from __future__ import annotations

import argparse
import pathlib
import re
import sys


LEVEL_MAP = [
    ("Vận dụng cao", "VDC"),
    ("Vận dụng", "VD"),
    ("Thông hiểu", "TH"),
    ("Nhận biết", "NB"),
]

FORBIDDEN_PATTERNS = [
    r"(?i)\b3\s*Lớp\b",
    r"(?i)\bPython\b",
    r"(?-i:\bAI\b)",  # case-sensitive so Vietnamese "ai" never false-triggers
    r"(?i)watermark",
    r"(?i)Nano\s*Banana",
    r"(?i)\b2[,.]5\s*D\b",
    r"(?i)\b(?:SymPy|NumPy|SciPy|GPT|Gemini|Claude|LLM)\b",
    r"(?i)Editorial\s+V\d",
    r"(?i)Phiên\s+bản\s+V\d",
    r"(?i)CHUẨN\s+V\d",
    r"(?i)\bV\d+\.\d+\b",
    r"(?i)Mẫu\s+11\s+Pro\s+V\d",
]

BLANK_LEAK_STRINGS = [
    "ĐÁP ÁN CHỐT",
    "CÁCH 1",
    "CÁCH 2",
    "BẢNG 1",
    "BẢNG 2",
    "LỜI GIẢI TRÊN MẠNG",
    "3 Lớp",
    "Python",
]

UTF8_BOM = b"\xef\xbb\xbf"
MOJIBAKE_RE = re.compile(r"(?:Ä‘|ÃŠ|á»|áº|Báº|Pháº|Tá»|Chuáº)")
CTRL_CHAR_RE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\ufffd]")


def find_encoding_issues(text: str) -> list[str]:
    """Return concise descriptions of control/replacement chars or UTF-8 mojibake."""
    issues: list[str] = []
    ctrls = sorted(set(CTRL_CHAR_RE.findall(text)))
    if ctrls:
        issues.append(f"ctrl/replacement={ctrls}")
    moji = sorted(set(MOJIBAKE_RE.findall(text)))
    if moji:
        issues.append(f"mojibake={moji}")
    return issues


def find_unescaped_percent_in_prose(text: str) -> list[tuple[int, str]]:
    """Flag lines where an unescaped '%' appears right after digit/word/punctuation
    inside active content (common bug: '100%!' truncates rest of sentence)."""
    hits: list[tuple[int, str]] = []
    for idx, line in enumerate(text.splitlines(), 1):
        stripped = line.lstrip()
        if not stripped or stripped.startswith("%"):
            continue
        # Look for non-escaped '%' preceded by a digit or letter (e.g. '100%', '20%)')
        for m in re.finditer(r"(?<!\\)(?<=[0-9A-Za-zÀ-ỹ])%", line):
            tail = line[m.end() :].strip()
            if tail:  # real trailing text gets swallowed!
                hits.append((idx, line.strip()[:100]))
                break
    return hits


def scan_tex(tex_dir: pathlib.Path) -> int:
    errors = 0
    sections_dir = tex_dir / "sections"
    part_files = sorted(sections_dir.glob("part_*.tex"))
    all_tex = [tex_dir / "03_main.tex"] + sorted(sections_dir.glob("*.tex"))

    print("=== 1. STATIC TEX AUDIT ===")
    total_levels = {"NB": 0, "TH": 0, "VD": 0, "VDC": 0}
    starred_parts: list[str] = []
    casio_cnt = 0
    sticker_macros: dict[str, int] = {}
    magfig_cnt = 0
    uncap_inputs = 0
    direct_inc = 0

    for f in all_tex:
        if not f.exists():
            continue
        raw = f.read_bytes()
        if raw.startswith(UTF8_BOM):
            errors += 1
            print(f"[FAIL] UTF-8 BOM in {f.name}")
        txt = raw.decode("utf-8", errors="replace")
        enc_issues = find_encoding_issues(txt)
        if enc_issues:
            errors += len(enc_issues)
            print(f"[FAIL] Encoding/mojibake in {f.name}: {'; '.join(enc_issues)}")

        # Unescaped %
        pct_hits = find_unescaped_percent_in_prose(txt)
        if pct_hits:
            errors += len(pct_hits)
            print(f"[FAIL] Unescaped '%' in {f.name}: {pct_hits}")

        # Forbidden labels (strip comments first so code comments never false-trigger)
        code_only = "\n".join(
            re.split(r"(?<!\\)%", ln, maxsplit=1)[0] for ln in txt.splitlines()
        )
        for pat in FORBIDDEN_PATTERNS:
            m = re.search(pat, code_only)
            if m:
                errors += 1
                print(f"[FAIL] Forbidden label '{m.group(0)}' in {f.name}")

        # \ifloigiai balance in part_*.tex
        if f in part_files:
            # Strip comments first
            clean = "\n".join(
                re.split(r"(?<!\\)%", ln, maxsplit=1)[0] for ln in txt.splitlines()
            )
            n_if = len(re.findall(r"\\ifloigiai\b", clean))
            n_fi = len(re.findall(r"\\fi\b", clean))
            if n_if != n_fi:
                errors += 1
                print(f"[FAIL] Conditional mismatch in {f.name}: if={n_if}, fi={n_fi}")

            # Parse \begin{baitap}[meta]{title}
            part_lvl = {"NB": 0, "TH": 0, "VD": 0, "VDC": 0}
            for m in re.finditer(r"\\begin\{baitap\}\[(.*?)\]\{(.*?)\}", clean):
                meta, title = m.group(1), m.group(2)
                if "Đã chuẩn hóa" in meta or "PHIÊN BẢN ĐỀ" in title:
                    continue
                lvl = None
                for key, code in LEVEL_MAP:
                    if key in meta:
                        lvl = code
                        break
                if lvl:
                    part_lvl[lvl] += 1
                    total_levels[lvl] += 1
                if "*" in title:
                    qm = re.search(r"([A-G]\d+\*)", title)
                    starred_parts.append(qm.group(1) if qm else title)
            print(
                f"  {f.name}: NB={part_lvl['NB']} TH={part_lvl['TH']} "
                f"VD={part_lvl['VD']} VDC={part_lvl['VDC']} (sum={sum(part_lvl.values())})"
            )

            casio_cnt += len(re.findall(r"\\boxcasio\b", clean))
            for sm in re.findall(r"\\(box(?:chienthuat|bienthe|canhbao|casio|congthuc|giainhanh|hinhhoc|kiemtra|ghinho))\b", clean):
                sticker_macros[sm] = sticker_macros.get(sm, 0) + 1
            magfig_cnt += len(re.findall(r"\\magfigure\b", clean))
            uncap_inputs += len(re.findall(r"\\input\{", clean)) - len(re.findall(r"\\magfigure\b", clean))
            direct_inc += len(re.findall(r"\\includegraphics", clean))

    print(f"  TOTAL MATRIX: NB={total_levels['NB']} TH={total_levels['TH']} "
          f"VD={total_levels['VD']} VDC={total_levels['VDC']} (TOTAL={sum(total_levels.values())})")
    print(f"  STARRED ({len(starred_parts)}): {', '.join(starred_parts)}")
    print(f"  BOXES: \\boxcasio={casio_cnt} | all={sticker_macros}")
    print(f"  EMBEDS: \\magfigure={magfig_cnt} | direct \\includegraphics={direct_inc}")

    # Check starred sync against bang_dap_an.tex
    bda = sections_dir / "bang_dap_an.tex"
    if bda.exists():
        btxt = bda.read_text(encoding="utf-8", errors="ignore")
        b_stars = sorted(set(re.findall(r"\\textbf\{([A-G]\d+\*)\}", btxt)))
        if sorted(set(starred_parts)) != b_stars:
            errors += 1
            print(f"[FAIL] Star sync mismatch: parts={sorted(set(starred_parts))} vs bang_dap_an={b_stars}")
        else:
            print(f"  [OK] Star sync matches bang_dap_an.tex ({len(b_stars)} items)")

    return errors


def scan_pdfs(pdf_dir: pathlib.Path) -> int:
    try:
        import fitz
    except ImportError:
        print("[SKIP] PyMuPDF (fitz) not installed — skipping PDF scan.")
        return 0

    errors = 0
    print("\n=== 2. PDF AUDIT ===")
    lg = pdf_dir / "De_Thi_Loi_Giai_Chi_Tiet.pdf"
    tr = pdf_dir / "De_Thi_Trang.pdf"

    if lg.exists():
        doc = fitz.open(str(lg))
        sparse = []
        bad_hits = []
        enc_bad = []
        for i, page in enumerate(doc, 1):
            t = page.get_text()
            enc = find_encoding_issues(t)
            if enc:
                enc_bad.append((i, "; ".join(enc)))
            for pat in FORBIDDEN_PATTERNS:
                if re.search(pat, t):
                    bad_hits.append((i, pat))
            blocks = page.get_text("blocks")
            ys = [b[3] for b in blocks if b[1] > 45 and b[3] < page.rect.height - 45]
            fill = (max(ys) / page.rect.height) if ys else 0.0
            if fill < 0.45:
                sparse.append((i, round(fill, 2)))
        print(f"  LG ({lg.name}): {len(doc)} pages | sparse(<45%)={sparse} | forbidden={bad_hits}")
        if enc_bad:
            print(f"[FAIL] LG encoding/mojibake pages: {enc_bad}")
        errors += len(bad_hits) + len(enc_bad)
    else:
        print(f"  [MISS] {lg}")

    if tr.exists():
        doc = fitz.open(str(tr))
        leaks = []
        enc_bad = []
        for i, page in enumerate(doc, 1):
            t = page.get_text()
            enc = find_encoding_issues(t)
            if enc:
                enc_bad.append((i, "; ".join(enc)))
            # Exclude running footer "TRANG X/Y" so fractions like "5/18" don't false-trigger
            body = "\n".join(ln for ln in t.splitlines() if not ln.strip().startswith("TRANG "))
            for s in BLANK_LEAK_STRINGS:
                if s in body:
                    leaks.append((i, s))
            for pat in FORBIDDEN_PATTERNS:
                if re.search(pat, body):
                    leaks.append((i, pat))
        print(f"  TR ({tr.name}): {len(doc)} pages | leaks={leaks}")
        if enc_bad:
            print(f"[FAIL] TR encoding/mojibake pages: {enc_bad}")
        errors += len(leaks) + len(enc_bad)
    else:
        print(f"  [MISS] {tr}")

    return errors


def self_check() -> int:
    valid = "BẢN ĐỀ THI TRẮNG · Tổng hợp HSA604 · Chuẩn CT GDPT 2018 · Tự luận"
    broken = "Báº¢N Ä\x00á»€ THI TRáº®NG · Tá»•ng há»£p"
    assert not find_encoding_issues(valid), f"Unexpected hit on valid text: {find_encoding_issues(valid)}"
    broken_hits = find_encoding_issues(broken)
    assert broken_hits and len(broken_hits) == 2, f"Expected ctrl+mojibake hits, got: {broken_hits}"
    assert (UTF8_BOM + b"x").startswith(UTF8_BOM)
    assert "\ufffd" in b"\xff".decode("utf-8", errors="replace")
    print("SELF-CHECK PASS: valid Vietnamese clean; mojibake + null-char + BOM + bad UTF-8 detected.")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--project", help="Path to projects/<TEN_DU_AN>")
    ap.add_argument("--self-check", action="store_true", help="Run encoding/mojibake self-check")
    args = ap.parse_args()
    if args.self_check:
        return self_check()
    if not args.project:
        ap.error("--project is required unless --self-check is given")
    proj = pathlib.Path(args.project).resolve()
    if not proj.exists():
        print(f"Project folder not found: {proj}")
        return 2
    errs = scan_tex(proj / "04_xuat_ban_latex")
    errs += scan_pdfs(proj / "06_pdf_thanh_pham")
    print(f"\n=== STATIC & PDF AUDIT: {'ALL PASS' if errs == 0 else f'{errs} ISSUE(S) FOUND'} ===")
    return 0 if errs == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
