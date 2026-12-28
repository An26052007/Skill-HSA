#!/usr/bin/env python3
"""Scaffold a new HSA / Toan THPT LaTeX project using the 00 -> 06 folder standard."""

import argparse
import shutil
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
WORKSPACE_ROOT = SKILL_DIR.parent.parent.parent

STAGE_DIRS = [
    "00_dau_vao/inputs",
    "00_dau_vao/inputs_clean",
    "01_de_goc",
    "02_loi_giai_va_kiem_chung",
    "03_hinh_anh_assets/cropped",
    "03_hinh_anh_assets/illustrations",
    "03_hinh_anh_assets/stickers",
    "03_hinh_anh_assets/luadraw",
    "03_hinh_anh_assets/asy",
    "03_hinh_anh_assets/casio",
    "03_hinh_anh_assets/tikz/scripts",
    "03_hinh_anh_assets/tikz/preview",
    "04_xuat_ban_latex/sections",
    "04_xuat_ban_latex/_luadraw",
    "05_kiem_thu_qa/qa_pages/vong_1/loigiai",
    "05_kiem_thu_qa/qa_pages/vong_1/detrang",
    "06_pdf_thanh_pham",
]


def main() -> None:
    parser = argparse.ArgumentParser(description="Scaffold a new HSA LaTeX project (00 -> 06).")
    parser.add_argument("--name", required=True, help="Project folder name under projects/")
    parser.add_argument("--input", default="", help="Optional path to raw exam file or folder to copy into 00_dau_vao/inputs/")
    parser.add_argument("--root", default=str(WORKSPACE_ROOT / "projects"), help="Parent folder for projects/")
    args = parser.parse_args()

    proj = Path(args.root) / args.name
    for rel in STAGE_DIRS:
        (proj / rel).mkdir(parents=True, exist_ok=True)

    # Copy 10 transparent RGBA stickers
    sticker_src = SKILL_DIR / "assets" / "stickers"
    sticker_dst = proj / "03_hinh_anh_assets" / "stickers"
    stickers = sorted(sticker_src.glob("*.png"))
    for s in stickers:
        shutil.copy2(s, sticker_dst / s.name)

    # Copy main LaTeX template + parameterized template reference
    tpl_main = SKILL_DIR / "templates" / "03_main_template.tex"
    if not (proj / "04_xuat_ban_latex" / "03_main.tex").exists():
        shutil.copy2(tpl_main, proj / "04_xuat_ban_latex" / "03_main.tex")
    shutil.copy2(
        SKILL_DIR / "templates" / "template_mau_11_pro_v2.tex",
        proj / "00_dau_vao" / "inputs" / "template_mau_11_pro_v2.tex",
    )

    # Copy reusable 3D visibility auditor & coordinate verifier scripts
    scripts_dst = proj / "03_hinh_anh_assets" / "tikz" / "scripts"
    shutil.copy2(SKILL_DIR / "scripts" / "audit_3d_visibility.py", scripts_dst / "audit_3d_visibility.py")
    shutil.copy2(SKILL_DIR / "scripts" / "verify_3d_template.py", scripts_dst / "verify_3d_template.py")

    # Create lightweight stage deliverable stubs (only if missing)
    stubs = {
        "00_dau_vao/00_env_status.md": "# Trạng thái Môi trường\n\n> Chạy `scripts/check_env.py --write 00_dau_vao/00_env_status.md` để điền tự động.\n",
        "00_dau_vao/00_template_spec.md": "# Đặc tả Template LaTeX\n\n- Engine: `lualatex`\n- Cỡ chữ: `11pt`\n- Chủ đề bìa Hero: `hsa`\n- Phông chữ: `Inter` + `Lora` (`HarfBuzz`, `axis={wght=400/700}`)\n",
        "01_de_goc/00_de_goc.md": "# Đề gốc sạch (CĐ1)\n\n> Dán/trích xuất toàn bộ đề, ranh giới Phần và 5 thẻ hình tại đây.\n",
        "03_hinh_anh_assets/02_visual_manifest.md": "# Bảng Ánh xạ Hình ảnh & Kiểm định 3D/Oxyz (CĐ3.5)\n\n> Liệt kê từng hình, trạng thái `PASS/FAIL` và danh sách cạnh `SOLID`/`DASHED`.\n",
        "05_kiem_thu_qa/04_qa_report.md": "# Báo cáo Kiểm thử QA (CĐ5 — tối đa 3 vòng)\n\n> Ghi kết quả 13 Tiêu chí Vàng, CĐ3.5 và quyết định cổng cuối (`PUBLISH / FIX-LOOP / NORMALIZE+WARN / STOP-ASK-USER`).\n",
    }
    for rel, content in stubs.items():
        fpath = proj / rel
        if not fpath.exists():
            fpath.write_text(content, encoding="utf-8")

    # Copy raw input files if provided
    copied_inputs = 0
    if args.input:
        inp = Path(args.input)
        dst_in = proj / "00_dau_vao" / "inputs"
        if inp.is_dir():
            for item in sorted(inp.iterdir()):
                if item.is_file():
                    shutil.copy2(item, dst_in / item.name)
                    copied_inputs += 1
        elif inp.is_file():
            shutil.copy2(inp, dst_in / inp.name)
            copied_inputs = 1

    print(f"[OK] Created project: {proj}")
    print(f"     Stage folders : 7 (00_dau_vao -> 06_pdf_thanh_pham)")
    print(f"     RGBA stickers : {len(stickers)}")
    print(f"     Inputs copied : {copied_inputs}")
    print(f"     Main template : {proj / '04_xuat_ban_latex' / '03_main.tex'}")


if __name__ == "__main__":
    main()
