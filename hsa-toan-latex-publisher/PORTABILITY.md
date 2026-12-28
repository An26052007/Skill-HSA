# PORTABILITY — Chạy `hsa-toan-latex-publisher` trên nhiều nền tảng

Tài liệu 1 trang giúp gắn đúng **1 nguồn chuẩn `SKILL.md`** lên Antigravity, CLI IDE khác (Claude Code, Cursor, Gemini CLI) và các nền tảng Web Sandbox (ChatGPT, Claude.ai, Gemini Spark).

---

## 1. Bảng phân hạng 3 Tier

| Mức (Tier) | Hồ sơ môi trường | LaTeX / Đồ họa 3D | Render PDF→PNG QA | Ảnh thực tế Lớp A | Đầu ra chuẩn |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Tier A (Full)** | Local Win/Mac/Linux có **TeX Live 2026** | `lualatex` + `luadraw 3.8` (`Dfacet` + `audit_3d_visibility.py`) | `pdftoppm` (`150–200 DPI`; hình 3D `300 DPI`) | `Nano Banana 2` / tool sinh ảnh host | **2 PDF sạch** (`06_pdf_thanh_pham/`) |
| **Tier B (Local rút gọn)** | Local CLI / Docker có TeX cũ (chưa có `luadraw 3.8`) | `xelatex` / `pdflatex` + `TikZ` / `tikz-3dplot` / `pgfplots` (dùng Python chiếu 3D) | `fitz` (`PyMuPDF`) hoặc `pypdfium2` | Tool sinh ảnh host hoặc ảnh người dùng gửi | **2 PDF** *(ghi rõ Tier B trong `04_qa_report.md`)* |
| **Tier C (Web Sandbox)** | **ChatGPT / Claude.ai / Gemini Spark** | Python (`SymPy`/`NumPy`/`SciPy`) + `Matplotlib` + xuất mã `.tex` chuẩn Overleaf | Preview ảnh Python/TikZ; **QA PDF để sau khi compile ở Overleaf/máy local** | Tool sinh ảnh nền tảng *(nếu có)* hoặc khung chờ sạch | **Gói `.zip` sẵn upload Overleaf** + `01_loigiai_chuan.md` + `01_bang_dap_an.md` |

---

## 2. Lệnh Python trung lập theo hệ điều hành (`<PY>`)

| Môi trường | Thay `<PY>` bằng |
| :--- | :--- |
| Windows (`.venv`) | `.\.venv\Scripts\python.exe` *(PowerShell thêm `& ` phía trước nếu cần)* |
| macOS / Linux / Docker (`.venv`) | `./.venv/bin/python` |
| Web Sandbox / global | `python3` |

Ví dụ chuẩn:
```bash
<PY> .agents/skills/hsa-toan-latex-publisher/scripts/check_env.py --write 00_dau_vao/00_env_status.md
<PY> .agents/skills/hsa-toan-latex-publisher/scripts/smoke_test.py
<PY> .agents/skills/hsa-toan-latex-publisher/scripts/init_project.py --name HSA602 --input "<PATH>"
```

---

## 3. Cách gắn vào từng nền tảng

- **Antigravity (Win/Mac/Linux):** giải nén vào `.agents/skills/hsa-toan-latex-publisher/` → tự nhận diện ngay.
- **Claude Code:** trỏ từ `CLAUDE.md` tới `.agents/skills/hsa-toan-latex-publisher/SKILL.md`.
- **Cursor:** thêm rule trong `.cursor/rules/` yêu cầu đọc `SKILL.md` trước khi xử lý đề Toán.
- **Gemini CLI:** trỏ từ `GEMINI.md` tới `.agents/skills/hsa-toan-latex-publisher/SKILL.md`.
- **ChatGPT / Claude.ai / Gemini Spark (Web — Tier C):** không cần `skills-lock.json` hay toàn bộ 11 skill phụ; chỉ tải lên tối thiểu:
  1. `SKILL.md`
  2. `QUICKSTART_PROMPT.txt`
  3. `templates/03_main_template.tex`
  4. `scripts/audit_3d_visibility.py`
  5. File đề gốc của bạn.
  Sau đó yêu cầu xuất **gói nguồn Overleaf `.zip`** + `01_loigiai_chuan.md` + `01_bang_dap_an.md` (chia lô 8–12 câu/lượt để không vượt giới hạn ngữ cảnh).

---

## 4. Cài đặt nhanh công cụ con (Windows vs Linux/macOS)

- **Windows (PowerShell admin hoặc `winget`):**
  - TeX Live 2026 (`install-tl-windows.exe`) + `tlmgr install luadraw tkz-elements tkz-euclide tkz-tab tikz-3dplot pgfplots tcolorbox adjustbox needspace booktabs caption tabularx`
  - `winget install oschwartz10612.Poppler` (`pdftoppm`, `pdfinfo`)
  - `winget install ImageMagick.ImageMagick` (`magick`)
  - `python -m venv .venv` → `.\.venv\Scripts\pip install sympy numpy scipy pillow pymupdf opencv-python-headless matplotlib pypdf pdfplumber pypdfium2 lxml` *(tùy chọn OCR: `marker-pdf` hoặc `mineru[core]`)*
- **Ubuntu / WSL / Docker:** xem `references/Huong_Dan_Cai_Dat_Moi_Truong_AI_Agent.md` §2–§3.
