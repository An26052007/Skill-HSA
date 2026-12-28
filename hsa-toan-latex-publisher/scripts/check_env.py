#!/usr/bin/env python3
"""Cross-platform environment & capability detector for hsa-toan-latex-publisher.

Stdlib only (works on Windows, macOS, Linux, Docker, and Web Python sandboxes).
Prints a readable report and optionally writes Markdown to 00_dau_vao/00_env_status.md.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path


CLI_TOOLS = [
    "lualatex",
    "xelatex",
    "pdflatex",
    "latexmk",
    "asy",
    "pdftoppm",
    "pdfinfo",
    "pdfcrop",
    "magick",
    "gs",
    "gswin64c",
    "marker_single",
    "mineru",
]

LATEX_PKGS = [
    "luadraw.sty",
    "tkz-elements.sty",
    "tkz-euclide.sty",
    "tkz-tab.sty",
    "tikz-3dplot.sty",
    "pgfplots.sty",
    "tcolorbox.sty",
    "adjustbox.sty",
    "needspace.sty",
    "booktabs.sty",
    "caption.sty",
    "tabularx.sty",
    "tikz.sty",
]

PYTHON_PKGS = [
    "sympy",
    "numpy",
    "scipy",
    "PIL",
    "cv2",
    "fitz",
    "pypdf",
    "pdfplumber",
    "pypdfium2",
    "matplotlib",
    "lxml",
    "torch",
    "marker",
]

COMPANION_SKILLS = [
    "mineru",
    "tikz-diagrams",
    "latex-document-skill",
    "latex-math-writing",
    "math-figures",
    "math-paper-campaign",
    "docx",
    "pdf",
    "pptx",
    "xlsx",
]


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


def run_kpsewhich(pkg: str) -> str | None:
    if not shutil.which("kpsewhich"):
        return None
    try:
        r = subprocess.run(["kpsewhich", pkg], capture_output=True, text=True, timeout=10)
        out = r.stdout.strip()
        return out if r.returncode == 0 and out else None
    except Exception:
        return None


def check_font(font_name: str) -> bool:
    if shutil.which("fc-list"):
        try:
            r = subprocess.run(["fc-list", font_name], capture_output=True, text=True, timeout=10)
            if r.returncode == 0 and r.stdout.strip():
                return True
        except Exception:
            pass
    if shutil.which("luaotfload-tool"):
        try:
            r = subprocess.run(["luaotfload-tool", f"--find={font_name}"], capture_output=True, text=True, timeout=15)
            if r.returncode == 0 and "cannot be found" not in r.stdout.lower() and r.stdout.strip():
                return True
        except Exception:
            pass
    return False


def detect_tier(cli: dict, tex: dict, py: dict) -> str:
    has_lualatex = bool(cli.get("lualatex"))
    has_luadraw = bool(tex.get("luadraw.sty"))
    has_renderer = bool(cli.get("pdftoppm") or py.get("fitz") or py.get("pypdfium2"))
    has_core_math = all(py.get(p) for p in ("sympy", "numpy", "scipy"))
    has_any_tex = any(cli.get(t) for t in ("lualatex", "xelatex", "pdflatex"))

    if has_lualatex and has_luadraw and has_renderer and has_core_math:
        return "Tier A (Full: LuaLaTeX + luadraw 3.8 + PDF->PNG QA)"
    if has_any_tex and has_core_math:
        return "Tier B (Degraded Local: xelatex/pdflatex + TikZ/tikz-3dplot fallback)"
    return "Tier C (No-TeX Web Sandbox: Python verify + Matplotlib + Overleaf .zip bundle)"


def find_skills_root() -> Path | None:
    here = Path(__file__).resolve()
    # .../.agents/skills/hsa-toan-latex-publisher/scripts/check_env.py
    cand = here.parent.parent.parent
    if cand.is_dir():
        return cand
    return None


def main() -> None:
    parser = argparse.ArgumentParser(description="Cross-platform env check for hsa-toan-latex-publisher.")
    parser.add_argument("--write", default="", help="Optional path to write Markdown report (e.g. 00_dau_vao/00_env_status.md)")
    parser.add_argument("--json", action="store_true", help="Print JSON instead of Markdown")
    args = parser.parse_args()

    refresh_windows_path()

    cli = {cmd: shutil.which(cmd) for cmd in CLI_TOOLS}
    tex = {pkg: run_kpsewhich(pkg) for pkg in LATEX_PKGS}
    py = {pkg: (importlib.util.find_spec(pkg) is not None) for pkg in PYTHON_PKGS}
    fonts = {name: check_font(name) for name in ("Inter", "Lora", "Noto Sans Mono")}

    skills_root = find_skills_root()
    skills = {}
    if skills_root:
        for s in COMPANION_SKILLS:
            skills[s] = (skills_root / s / "SKILL.md").is_file()

    tier = detect_tier(cli, tex, py)
    engine_3d = (
        "luadraw 3.8 (LuaLaTeX [3d])"
        if cli["lualatex"] and tex["luadraw.sty"]
        else ("Asymptote (solids.asy)" if cli["asy"] else "Python 3D Projection + TikZ/tikz-3dplot")
    )
    qa_renderer = (
        "pdftoppm (Poppler)"
        if cli["pdftoppm"]
        else ("PyMuPDF (fitz)" if py["fitz"] else ("pypdfium2" if py["pypdfium2"] else "DEFERRED (Tier C)"))
    )
    ocr_engine = (
        "mineru" if cli["mineru"] else ("marker_single" if cli["marker_single"] else "Vision-only fallback")
    )

    payload = {
        "os": f"{platform.system()} {platform.release()}",
        "python": sys.executable,
        "python_version": platform.python_version(),
        "tier": tier,
        "engine_3d": engine_3d,
        "qa_renderer": qa_renderer,
        "ocr_engine": ocr_engine,
        "cli": cli,
        "tex_packages": {k: bool(v) for k, v in tex.items()},
        "python_packages": py,
        "fonts": fonts,
        "companion_skills": skills,
    }

    lines = [
        "# Trạng thái Môi trường (`00_env_status.md`)",
        "",
        f"- **Hệ điều hành:** `{payload['os']}`",
        f"- **Python:** `{payload['python_version']}` (`{payload['python']}`)",
        f"- **Phân hạng nền tảng:** **{tier}**",
        f"- **Engine 3D ưu tiên:** `{engine_3d}`",
        f"- **Công cụ render PDF→PNG QA:** `{qa_renderer}`",
        f"- **Công cụ OCR ưu tiên:** `{ocr_engine}`",
        "",
        "## 1. Công cụ dòng lệnh (CLI)",
        "| Lệnh | Trạng thái |",
        "| :--- | :---: |",
    ]
    for k, v in cli.items():
        lines.append(f"| `{k}` | {'OK' if v else 'THIẾU'} |")

    lines += [
        "",
        "## 2. Gói LaTeX lõi",
        f"- Đạt: **{sum(bool(v) for v in tex.values())}/{len(tex)}**",
        "- Thiếu: " + (", ".join(f"`{k}`" for k, v in tex.items() if not v) or "Không"),
        "",
        "## 3. Phông chữ mẫu",
        ", ".join(f"`{k}`: {'OK' if v else 'THIẾU/CHƯA XÁC MINH'}" for k, v in fonts.items()),
        "",
        "## 4. Thư viện Python",
        f"- Đạt: **{sum(py.values())}/{len(py)}**",
        "- Thiếu: " + (", ".join(f"`{k}`" for k, v in py.items() if not v) or "Không"),
    ]

    if skills:
        lines += [
            "",
            "## 5. Skill phụ trợ cài kèm",
            f"- Đạt: **{sum(skills.values())}/{len(skills)}**",
            "- Thiếu: " + (", ".join(f"`{k}`" for k, v in skills.items() if not v) or "Không"),
        ]

    md = "\n".join(lines) + "\n"
    if args.write:
        out_path = Path(args.write)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(md, encoding="utf-8")

    if args.json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        print(md)


if __name__ == "__main__":
    main()
