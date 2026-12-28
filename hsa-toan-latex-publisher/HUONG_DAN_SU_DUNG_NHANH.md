# HƯỚNG DẪN SỬ DỤNG NHANH — QUY TRÌNH 2 PHA (`hsa-toan-latex-publisher`)

Cẩm nang vận hành trọn vẹn theo **Kiến trúc 2 Pha** (khắc phục hoàn toàn lỗi trộn lẫn *cài đặt 1 lần* với *chạy từng đề*, bổ sung **smoke test môi trường**, **cổng quyết định 4 nhánh** và **fallback đa nền tảng Tier A/B/C**).

---

## 1. Pha A — Thiết lập 1 lần (*Bootstrap*: chỉ làm khi máy mới hoặc nâng cấp TeX/Python)

1. **A1. Cài skill:** giải nén `hsa-toan-latex-publisher-skill.zip` vào `.agents/skills/hsa-toan-latex-publisher/` *(dùng trên Claude Code, Cursor, ChatGPT, Claude web, Gemini Spark → xem `PORTABILITY.md`)*.
2. **A2. Chuẩn bị & kiểm tra công cụ con** *(TeX Live 2026, `luadraw 3.8`, Poppler, ImageMagick, Python `.venv`, OCR)*:
   ```powershell
   # Windows (.venv) — macOS/Linux đổi sang ./.venv/bin/python
   & .\.venv\Scripts\python.exe .agents\skills\hsa-toan-latex-publisher\scripts\check_env.py
   ```
   *(Cần hướng dẫn cài công cụ trên Windows/Linux? Xem `PORTABILITY.md` §4.)*
3. **A3. Smoke test khô (*Kiểm thử môi trường trước khi làm đề thật*):**
   ```powershell
   & .\.venv\Scripts\python.exe .agents\skills\hsa-toan-latex-publisher\scripts\smoke_test.py
   ```
   Script tự test `sympy/numpy/scipy`, sticker `RGBA`, compile mini `lualatex` (`Lora Bold` HarfBuzz + dấu tiếng Việt + hình `luadraw 3.8` `Dfacet` nét đứt) và render PDF→PNG. Thấy **`ALL PASS`** là xong Pha A — **dùng lại cho vô số đề sau**.

---

## 2. Pha B — Sản xuất lặp lại theo từng đề (`B0 → B7`)

| Bước | Việc AI Agent làm | Đầu ra / Cổng chuyển tiếp |
| :--- | :--- | :--- |
| **B0 (CĐ0). Scaffold** | Chạy `init_project.py --name <TEN> --input "<PATH>"` + ghi `00_env_status.md` bằng `check_env.py --write` | Đủ 7 folder `00 → 06`, 10 sticker RGBA, `03_main.tex`, stub `.md` |
| **B1 (CĐ1). Bóc tách đề** | EXIF/deskew ảnh, đọc chéo OCR + Vision, gắn 5 thẻ hình, chọn chủ đề bìa Hero, gắn cờ câu mờ/thiếu/sai | `01_de_goc/00_de_goc.md`, `00_dau_vao/00_template_spec.md` *(mờ không đọc nổi → `STOP-ASK-USER`)* |
| **B2 (CĐ2). Giải & kiểm chứng** | Chia lô 8–12 câu; Tự luận CT GDPT 2018 + CASIO 4 bước (`VctAns`, `MENU 6 → 2`); kiểm chứng **3 lớp Python** (`verify_*.py`), kiểm bẫy $A_3$, tứ giác tự cắt, ĐKXĐ $\forall y$, đủ 2 TH $V_1/V_2$, chứng minh duy nhất | `02_loi_giai_va_kiem_chung/` *(sai/thiếu đề → `NORMALIZE+WARN`)* |
| **B3 (CĐ3+3.5). Đồ họa & Audit 3D** | Soi pixel 2×–6× hình có đường giao/mũi tên; ảnh Lớp A đúng số vật thể đề (`#FFFFFF`, 0 chữ rác); mạng ống/lưới/cây dùng TikZ phân lớp (hoặc lai ghép `RGBA` + TikZ 2.5D); **cấm lộ công thức trong hình đề**; 3D `luadraw 3.8` (`Dfacet`, barycentric $H$, `dist_2d`, `300 DPI`) | `03_hinh_anh_assets/02_visual_manifest.md` *(xóa file hình cũ mâu thuẫn)* |
| **B4 (CĐ4). Xuất bản LaTeX** | Tách `part_A..G.tex`, `11pt`, bìa `-94/-80mm` (KPI `28–29mm`, số liệu trung thực), `"2 Lớp: Tự luận + CASIO"`, 0 nhãn phiên bản, chạy `static_pdf_audit.py` + **compile 2 lượt `lualatex`** | `04_xuat_ban_latex/` *(0 lỗi, 0 `Overfull \hbox`, 0 `%` hở, 0 Warning)* |
| **B5 (CĐ5). QA Thị giác** | Render PNG `150–200 DPI` (ưu tiên `200 DPI` vòng chốt), soi mắt thật đủ **13 Tiêu chí Vàng** (đề ≥40 câu có thể tách 4 agent soi song song, tối đa **3 vòng**), kiểm trang đuôi thưa `<45%` | `05_kiem_thu_qa/04_qa_report.md`, `qa_pages/vong_X/` |
| **B6. Cổng Quyết định** | Chốt 1 trong 4 nhánh: **`PUBLISH`** · **`FIX-LOOP`** (vòng < 3) · **`NORMALIZE+WARN`** · **`STOP-ASK-USER`** | Điều hướng rõ ràng, không lặp vô hạn |
| **B7. Đóng gói & Dọn rác** | Chuyển đúng 2 PDF sạch sang `06_pdf_thanh_pham/`, xóa `*.aux/*.log/*.out/*.toc/_tmp_blank.*` | Hoàn tất sạch sẽ! |

---

## 3. Cấu trúc chuẩn mỗi dự án (`projects/<TEN_DU_AN>/`)

```text
00_dau_vao/                  # inputs/, inputs_clean/, 00_env_status.md, 00_template_spec.md
01_de_goc/                   # 00_de_goc.md (đề sạch + ranh giới Phần + 5 thẻ hình)
02_loi_giai_va_kiem_chung/   # 01_loigiai_chuan.md, 01_bang_dap_an.md, verify_*.py
03_hinh_anh_assets/          # 02_visual_manifest.md, cropped, illustrations, stickers, luadraw, asy, casio, tikz
04_xuat_ban_latex/           # 03_main.tex, sections/, _luadraw/
05_kiem_thu_qa/              # 04_qa_report.md, qa_pages/vong_X/{loigiai,detrang}/
06_pdf_thanh_pham/           # De_Thi_Loi_Giai_Chi_Tiet.pdf & De_Thi_Trang.pdf
```

---

## 4. Checklist 9 quy chuẩn vàng & 13 Tiêu chí Vàng

- **Kiến thức:** 100% CT GDPT 2018 (cấm kiến thức Đại học; khoảng đơn điệu nối bằng **"và"**).
- **Nội bộ vs PDF:** nội bộ kiểm chứng **Python 3 lớp**; trên PDF chỉ ghi **`2 Lớp: Tự luận + CASIO fx-580VNX`** (0 nhãn `"3 Lớp"`/`"Python"`, 0 nhãn phiên bản `V2`/`V2.1`…).
- **Cỡ chữ & bìa trung thực:** `11pt`, không `\tiny` cho chữ học sinh; KPI **`28–29mm`**, 4 thẻ đáy `23mm`; ghi đúng số hình thật, danh sách `*`, phạm vi câu có CASIO & sticker thực dùng.
- **Bìa Hero thu gọn:** `-94mm → -80mm`, `\magsetcovertheme{hsa | geometry3d | probability | calculus | logic}`.
- **Ảnh thực tế Lớp A (vd `Nano Banana 2`) vs hình toán Lớp B:**
  - Lớp A (nền `#FFFFFF`, 0 chữ rác, **đúng số vật thể đề**): đặt **bên phải câu hỏi** trên cả 2 PDF (`keepaspectratio`) — vuông/đứng `33–36%` (`4.5–5.0cm`); ngang `38–40%` (`3.6–4.0cm`). Mạng ống/cầu vượt/mũi tên có chiều phải soi pixel `2×–6×` và dựng **TikZ 2.5D phân lớp** (ống 2 chiều tách 2 làn 1 chiều).
  - Lớp B (đồ thị, BBT, sơ đồ cây tổng=1 dùng `fill=none`, mạch điện, 3D/Oxyz): giữ **bên dưới**; **cấm nhúng công thức lộ đáp án vào file hình đề**.
- **3D/Oxyz (`luadraw 3.8`):** cấm `Dpoly(..., twoside=true)`; dùng `Dfacet(mode=5)` + `audit_3d_visibility.py`; **đoạn nội cầu (`OM, HM, B*N, HK...`) bắt buộc `dashed`**, dùng **ray-sphere occlusion trong Lua** cắt cạnh sau `(P)` bị cầu che & chấm rỗng (`fill=white`) tại điểm xuyên mặt cầu; **quét `viewdir` bằng Python** tách cột dọc/đỉnh phụ và đảm bảo điểm ngoài cầu chiếu ngoài đường bao (`≥ 1.18R`); kiểm barycentric chân $H$, nới `window` + đường gióng `dotted` cho nhãn dài, đủ góc vuông đáy, cấm điểm phụ "ma", đồng bộ chú thích.
- **CASIO fx-580VNX:** đủ 4 bước (bản chất → phím → đọc LCD → cảnh báo bẫy); **`MENU 5`: dùng `VctAns` (`OPTN ↓ 1`)**, hồi quy **`MENU 6 → 2`**.
- **Phân tầng 4 nhóm đề gốc:** **(A)** thiếu/sai/lỗi AI (`*`, `\boxcanhbao` + chuẩn hóa + giải Python); **(B)** mơ hồ/lệch tên/nhiễu (nêu 2 cách hiểu); **(C)** câu trùng/lặp đề cũ (**vẫn giải tự thân 3–5 dòng**); **(D)** lệch chuyên đề (giữ mã, gắn đúng thẻ thể loại).
- **Kiểm toán tự động (`static_pdf_audit.py`):** thoát `\%`, đếm Ma trận `NB/TH/VD/VDC` trực tiếp từ `.tex`, khớp `*` ở cả 2 PDF, quét rò rỉ đề trắng (loại trừ `TRANG X/Y`), phát hiện trang thưa `<45%`.
- **QA 13 Tiêu chí Vàng:** (1) font/cỡ chữ `11pt` · (2) 0 tràn lề · (3) 3D/Oxyz chuẩn CĐ3.5 · (4) sơ đồ cây tổng=1, không cắt mũi tên, đúng màu bi · (5) thực tế 2 lớp đúng vị trí/tỉ lệ/số lượng · (6) CASIO 4 bước, `VctAns` & LCD đúng `D`/`R` · (7) bố trí hình không float · (8) `\clearpage` đúng & 0 trang trắng/thưa · (9) chặn thò đầu câu mới · (10) chặn rớt đuôi câu cũ · (11) footer/thẻ bìa `28–29mm`/sticker `RGBA` đẹp · (12) đề trắng sạch 100% (đồng bộ mức độ & `*`) · (13) khớp chéo đáp án, ma trận tự động & số liệu bìa.

---

## 5. Câu lệnh mẫu dán nhanh cho đoạn chat mới

```text
Dùng skill hsa-toan-latex-publisher (Pha B: B0 → B7) tạo trọn bộ 2 PDF sạch
(De_Thi_Loi_Giai_Chi_Tiet.pdf và De_Thi_Trang.pdf) cho toàn bộ đề trong:
- Thư mục đề gốc: <DÁN ĐƯỜNG DẪN VÀO ĐÂY>
- Tên dự án: <TEN_DU_AN> (vd: HSA602)
- Chủ đề bìa Hero: <hsa | geometry3d | probability | calculus | logic>

Chạy đủ cổng CĐ1, kiểm chứng nội bộ Python 3 lớp (PDF chỉ ghi "2 Lớp: Tự luận + CASIO"),
0 nhãn phiên bản, 11pt, ảnh thực tế bên phải đúng tỉ lệ, audit_3d_visibility.py + CĐ3.5
cho mọi hình 3D/Oxyz, QA tối đa 3 vòng và chốt bằng Cổng Quyết định 4 nhánh.
```

---

## 6. Mẹo nhanh & tài nguyên kèm theo

- **Lỗi khóa file PDF trên Windows:** đóng tab PDF đang mở rồi biên dịch lại.
- **ChatGPT / Claude web / Gemini Spark:** không cần `skills-lock.json` hay 11 skill phụ — chạy chế độ **Tier C** (xem `PORTABILITY.md` để xuất gói Overleaf `.zip`).
- **Tài nguyên trong skill:** `SKILL.md` · `HUONG_DAN_SU_DUNG_NHANH.md` · `PORTABILITY.md` · `QUICKSTART_PROMPT.txt` · `references/` · `templates/` (gồm 5 mẫu `luadraw_examples/`) · `assets/` (10 sticker `RGBA` + 3 mẫu TikZ) · `scripts/` (`check_env.py`, `check_env.ps1`, `smoke_test.py`, `init_project.py`, `audit_3d_visibility.py`, `verify_3d_template.py`, `static_pdf_audit.py`).
