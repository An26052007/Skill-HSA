#!/usr/bin/env python3
"""Pre-production smoke test (Pha A3) for hsa-toan-latex-publisher.

Verifies end-to-end that:
  1. Python math & PDF libs (sympy, numpy, scipy, PIL) run cleanly
  2. LuaLaTeX + HarfBuzz Lora Bold (axis={wght=700}) + Vietnamese diacritics compile
  3. 1 transparent RGBA sticker embeds cleanly
  4. 1 luadraw 3.8 [3d] figure using Dfacet (mode=5) + explicit dashed/solid edges compiles
  5. PDF -> PNG rendering works (pdftoppm, fallback fitz / pypdfium2)
"""

from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent


def refresh_windows_path() -> None:
    if os.name != "nt":
        return
    try:
        import winreg

        parts = []
        for root, sub in [
            (winreg.HKEY_LOCAL_MACHINE, r"SYSTEM\CurrentControlSet\Control\Session Manager\Environment"),
            (winreg.HKEY_CURRENT_USER, r"Environment"),
        ]:
            try:
                with winreg.OpenKey(root, sub) as k:
                    val, _ = winreg.QueryValueEx(k, "Path")
                    parts.append(val)
            except OSError:
                pass
        if parts:
            existing = os.environ.get("PATH", "")
            os.environ["PATH"] = ";".join(parts) + (";" + existing if existing else "")
    except Exception:
        pass


def test_python() -> bool:
    import numpy as np
    import scipy.integrate as spi
    import sympy as sp
    from PIL import Image

    x = sp.Symbol("x")
    assert sp.integrate(x**2, (x, 0, 3)) == 9
    assert abs(float(np.dot([1, 0, 0], [0, 1, 0]))) < 1e-12
    val, _ = spi.quad(lambda t: t, 0, 2)
    assert abs(val - 2.0) < 1e-9
    sticker = SKILL_DIR / "assets" / "stickers" / "sticker_cheer.png"
    with Image.open(sticker) as im:
        assert im.mode == "RGBA", f"Expected RGBA sticker, got {im.mode}"
    print("[PASS] Python check (sympy, numpy, scipy, Pillow RGBA sticker)")
    return True


def render_pdf_to_png(pdf_path: Path, out_png: Path) -> str:
    if shutil.which("pdftoppm"):
        prefix = out_png.with_suffix("")
        r = subprocess.run(
            ["pdftoppm", "-png", "-r", "150", "-singlefile", str(pdf_path), str(prefix)],
            capture_output=True,
            text=True,
            timeout=60,
        )
        if r.returncode == 0 and out_png.exists() and out_png.stat().st_size > 1000:
            return "pdftoppm"
    try:
        import fitz

        doc = fitz.open(str(pdf_path))
        pix = doc[0].get_pixmap(dpi=150)
        pix.save(str(out_png))
        if out_png.exists() and out_png.stat().st_size > 1000:
            return "fitz"
    except Exception:
        pass
    try:
        import pypdfium2 as pdfium

        pdf = pdfium.PdfDocument(str(pdf_path))
        img = pdf[0].render(scale=150 / 72).to_pil()
        img.save(str(out_png))
        if out_png.exists() and out_png.stat().st_size > 1000:
            return "pypdfium2"
    except Exception:
        pass
    return ""


def main() -> None:
    parser = argparse.ArgumentParser(description="Smoke test for hsa-toan-latex-publisher.")
    parser.add_argument("--keep", action="store_true", help="Keep temporary smoke test files")
    args = parser.parse_args()

    refresh_windows_path()
    ok = True

    try:
        test_python()
    except Exception as exc:
        print(f"[FAIL] Python check: {exc}")
        sys.exit(1)

    if not shutil.which("lualatex"):
        print("[SKIP] lualatex not found -> Tier C (no local LaTeX compile).")
        sys.exit(0)

    tmp_obj = tempfile.TemporaryDirectory(prefix="hsa_smoke_")
    workdir = Path(tmp_obj.name)
    try:
        sticker_path = (SKILL_DIR / "assets" / "stickers" / "sticker_cheer.png").as_posix()
        lua_fig = workdir / "smoke_pyr.tex"
        lua_fig.write_text(
            r"""\begin{luadraw}{name=smoke_pyr}
local M = luadraw.pt3d.M
local g = luadraw.graph3d:new{window={-0.6,3.8,-0.8,3.6}, viewdir={316,78}, size={6.5,5.2}}
local A = M(0,0,0)
local B = M(3,0,0)
local D = M(-1,2.2,0)
local C = B + D - A
local S = M(0.6,0.8,3.1)
g:Dfacet({{A,B,S},{B,C,S}}, {mode=5, color="magblue", opacity=0.09, twoside=true})
g:Dpolyline3d({A,D}, false, "dashed,magblue!75,line width=0.65pt")
g:Dpolyline3d({C,D}, false, "dashed,magblue!75,line width=0.65pt")
g:Dpolyline3d({S,D}, false, "dashed,magblue!75,line width=0.65pt")
g:Dpolyline3d({S,A}, false, "solid,magblue,line width=0.92pt")
g:Dpolyline3d({S,B}, false, "solid,magblue,line width=0.92pt")
g:Dpolyline3d({S,C}, false, "solid,magblue,line width=0.92pt")
g:Dpolyline3d({A,B,C}, false, "solid,magblue,line width=0.92pt")
g:Ddots3d({S,A,B,C,D}, "color=magblue,fill=magblue,scale=0.8")
g:Dlabel3d("$S$", S, {pos="N"}, "$A$", A, {pos="SW"}, "$B$", B, {pos="SE"}, "$C$", C, {pos="E"}, "$D$", D, {pos="NW"})
g:Show()
\end{luadraw}
""",
            encoding="utf-8",
        )

        main_tex = workdir / "smoke_main.tex"
        main_tex.write_text(
            rf"""\documentclass[11pt,a4paper]{{article}}
\usepackage[margin=18mm]{{geometry}}
\usepackage{{fontspec}}
\setmainfont{{Inter}}[UprightFont=*, BoldFont=* Bold, ItalicFont=* Italic, BoldItalicFont=* Bold Italic]
\setsansfont{{Lora}}[
  Renderer=HarfBuzz, Extension=.ttf, Ligatures=TeX,
  UprightFont=Lora, UprightFeatures={{RawFeature={{axis={{wght=400}}}}}},
  BoldFont=Lora, BoldFeatures={{RawFeature={{axis={{wght=700}}}}}}
]
\usepackage{{graphicx, xcolor}}
\usepackage{{tikz}}
\usepackage[3d]{{luadraw}}
\definecolor{{magblue}}{{HTML}}{{1E3A8A}}
\pagestyle{{empty}}
\begin{{document}}
{{\sffamily\Large\bfseries Kiểm thử khô Tiếng Việt — Ổn định 100\%}}\\[8pt]
Nội dung kiểm tra font \textbf{{Inter Bold}}, phông tiêu đề {{\sffamily\bfseries Lora Bold HarfBuzz}}, dấu tiếng Việt và sticker RGBA:\\[8pt]
\includegraphics[height=2.0cm]{{{sticker_path}}}\\[10pt]
\textbf{{Hình luadraw 3.8 (SD, AD, CD nét đứt):}}\\[4pt]
\input{{smoke_pyr.tex}}
\end{{document}}
""",
            encoding="utf-8",
        )

        r = subprocess.run(
            ["lualatex", "-interaction=nonstopmode", "-halt-on-error", "smoke_main.tex"],
            cwd=str(workdir),
            capture_output=True,
            text=True,
            timeout=120,
        )
        pdf_path = workdir / "smoke_main.pdf"
        if r.returncode != 0 or not pdf_path.exists():
            print("[FAIL] LuaLaTeX smoke compile failed.")
            print("\n".join(r.stdout.splitlines()[-25:]))
            ok = False
        else:
            print(f"[PASS] LuaLaTeX + HarfBuzz Lora Bold + RGBA + luadraw 3.8 ({pdf_path.stat().st_size:,} B)")
            out_png = workdir / "smoke_page.png"
            renderer = render_pdf_to_png(pdf_path, out_png)
            if renderer:
                print(f"[PASS] PDF -> PNG render via {renderer} ({out_png.stat().st_size:,} B)")
            else:
                print("[FAIL] PDF -> PNG render failed (no pdftoppm/fitz/pypdfium2)")
                ok = False

        if args.keep:
            print(f"[INFO] Kept smoke artifacts at: {workdir}")
        else:
            tmp_obj.cleanup()
    except Exception as exc:
        print(f"[FAIL] Smoke test error: {exc}")
        if not args.keep:
            tmp_obj.cleanup()
        sys.exit(1)

    if ok:
        print("=== SMOKE TEST: ALL PASS (READY FOR PRODUCTION) ===")
        sys.exit(0)
    sys.exit(1)


if __name__ == "__main__":
    main()
