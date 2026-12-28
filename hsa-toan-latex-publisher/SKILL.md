---
name: hsa-toan-latex-publisher
description: >-
  End-to-end 2-Phase workflow (Bootstrap A1–A3 + Per-Project Pipeline B0–B7
  with 4-branch Decision Gate) for solving and publishing Vietnamese
  middle/high-school & HSA Math exam sets into two spotless LuaLaTeX PDFs
  (De_Thi_Loi_Giai_Chi_Tiet.pdf & De_Thi_Trang.pdf) following CT GDPT 2018,
  3-layer internal verification (Solver ↔ Python ↔ Critic), "2 Lớp: Tự luận +
  CASIO fx-580VNX" PDF presentation, right-side real-world illustrations (e.g.
  Nano Banana 2), strict solid/dashed luadraw 3.8 3D/Oxyz visibility auditing
  (CĐ3.5), compact 5-theme Hero cover, 11pt typography, zero version labels,
  cross-platform Tier A/B/C fallbacks, and standardized 7-folder (00 → 06)
  project structure.
---

# HSA / Toán THPT LaTeX Publisher Skill

Dùng skill này khi người dùng gửi một thư mục ảnh rời, PDF (text/scan) hoặc `.docx` đề thi Toán THCS–THPT / HSA Việt Nam và muốn tạo bộ tài liệu xuất bản sạch gồm **2 ấn bản PDF** (hoặc gói Overleaf `.zip` ở Tier C):
- `06_pdf_thanh_pham/De_Thi_Loi_Giai_Chi_Tiet.pdf` (`\loigiaitrue`)
- `06_pdf_thanh_pham/De_Thi_Trang.pdf` (`\loigiaifalse`)

---

## 1. Kiến trúc 2 Pha (Thiết lập 1 lần · Sản xuất lặp từng đề)

> **Quy ước `<PY>`:** Windows `.\.venv\Scripts\python.exe` · macOS/Linux `./.venv/bin/python` · Web Sandbox `python3`. Xem chi tiết đa nền tảng tại [PORTABILITY.md](PORTABILITY.md).

### Pha A — Thiết lập 1 lần (*Bootstrap*: chỉ chạy khi máy mới hoặc sau khi nâng cấp TeX/Python)

| Bước | Hành động chính | Tiêu chí qua cổng (Exit Criteria) |
| :--- | :--- | :--- |
| **A1. Cài skill & đồng bộ quy tắc** | Gắn `hsa-toan-latex-publisher` vào `.agents/skills/` (và tùy chọn skill phụ `mineru`, `tikz-diagrams`, `latex-document-skill`, `docx`, `pdf`…). | Đủ `SKILL.md`, `templates/`, `assets/stickers/` (10 file RGBA), `scripts/`. Không mâu thuẫn quy tắc `11pt` / lệnh cấm `Dpoly`. |
| **A2. Chuẩn bị & kiểm tra công cụ con** | Cài TeX Live 2026 (`luadraw 3.8` + 12 gói lõi), Poppler, ImageMagick, Python `.venv`, OCR (`marker-pdf`/`mineru`) rồi chạy:<br>`<PY> .agents/skills/hsa-toan-latex-publisher/scripts/check_env.py` | Xác định rõ **Tier A / B / C** (0 công cụ bắt buộc bị thiếu ở Tier A). |
| **A3. Smoke test khô (*Kiểm thử môi trường*)** | Chạy `<PY> .agents/skills/hsa-toan-latex-publisher/scripts/smoke_test.py` (compile thử 1 file mini gồm `Lora Bold` HarfBuzz + dấu tiếng Việt + sticker `RGBA` + hình `luadraw 3.8` `Dfacet` nét đứt + render PDF→PNG + test `sympy/numpy/scipy`). | `=== SMOKE TEST: ALL PASS ===` (FAIL → quay lại A2). **Xong Pha A: dùng lại cho vô số đề.** |

### Pha B — Sản xuất lặp theo từng đề (*Per-Project Pipeline `0 → 5` + Cổng Quyết định*)

| Bước | Hành động chính | Tiêu chí qua cổng (Exit Criteria) |
| :--- | :--- | :--- |
| **B0 (CĐ0). Scaffold** | `<PY> .agents/skills/hsa-toan-latex-publisher/scripts/init_project.py --name <TEN_DU_AN> --input "<PATH>"` + ghi `00_dau_vao/00_env_status.md` (chạy `check_env.py --write 00_dau_vao/00_env_status.md`). | Đủ 7 thư mục `00_dau_vao → 06_pdf_thanh_pham`, 10 sticker RGBA, `03_main.tex`, stub `.md` & đề gốc nguyên vẹn. |
| **B1 (CĐ1). Bóc tách & đặc tả đầu vào** | Xoay EXIF/deskew → `inputs_clean/`; sắp thứ tự trang (không tin tên file); đọc chéo OCR + Vision; chốt `01_de_goc/00_de_goc.md` (5 thẻ hình) + `00_dau_vao/00_template_spec.md` (chọn chủ đề bìa Hero). | 100% câu được đánh số & gắn thẻ; không câu nào mất/vắt trang. **Ảnh quá mờ không đọc nổi → `STOP-ASK-USER`**. Nghi thiếu/sai đề → gắn cờ **`NORMALIZE+WARN`**. |
| **B2 (CĐ2). Giải & kiểm chứng Toán 3 lớp** | Chia lô **8–12 câu/lượt** nếu đề > 15 câu. Chạy `Solver ↔ Python (02_loi_giai_va_kiem_chung/verify_*.py) ↔ Critic`. Đủ Tự luận + CASIO fx-580VNX 4 bước (lưu ý `VctAns`, `MENU 6 → 2`). Kiểm bẫy $A_3$ phủ 3 lần, tứ giác tự cắt, ĐKXĐ $\forall y$, đủ 2 TH $V_1/V_2$, chứng minh duy nhất; câu lặp đề cũ vẫn viết lời giải tự thân. | `verify_*.py` pass 100%, 0 mâu thuẫn 3 lớp, khớp `01_bang_dap_an.md`, ma trận `NB/TH/VD/VDC` đếm từ `.tex`, 0 kiến thức Đại học. *(Lệch → giải lại trong B2.)* |
| **B3 (CĐ3+CĐ3.5). Đồ họa & Audit 3D** | Soi pixel gốc 2×–6× hình có đường giao/cầu vượt/mũi tên. Ảnh Lớp A (nền `#FFFFFF`, 0 chữ rác, đúng số vật thể đề); mạng ống/cầu vượt/lưới ô/cây dùng TikZ phân lớp (hoặc lai ghép `RGBA` cutout + TikZ 2.5D); **cấm nhúng công thức lộ đáp án trong hình đề**. Cây `fill=none`, kiểm màu bi/ký hiệu. 3D/Oxyz `luadraw 3.8` (`Dfacet` `mode=5` + `audit_3d_visibility.py`, kiểm barycentric chân $H$, `dist_2d`, đủ góc vuông đáy, đồng bộ chú thích). Render PNG `300 DPI` soi mắt thật. | 100% hình đạt `8/8` lỗi chí mạng; **100% hình 3D/Oxyz PASS từng cạnh thấy–khuất**, không điểm phụ "ma", xóa file hình cũ mâu thuẫn; ghi đủ `03_hinh_anh_assets/02_visual_manifest.md`. *(FAIL → `FIX-LOOP` tại B3.)* |
| **B4 (CĐ4). Xuất bản LaTeX & Compile 2 lượt** | Tách `sections/part_A..G.tex` & `bang_dap_an.tex`, đường dẫn `../03_hinh_anh_assets/`, bìa `-94/-80mm` (KPI `28–29mm`, số liệu trung thực), `11pt`, `"2 Lớp: Tự luận + CASIO"`, 0 nhãn phiên bản, ảnh thực tế bên phải/hình toán bên dưới. Đồng bộ nhãn mức độ & `\flagdeloi` trên đề trắng. Chạy `scripts/static_pdf_audit.py --project .` và biên dịch **2 lượt `lualatex`** cho cả `\loigiaitrue` & `\loigiaifalse`. | `0` lỗi, `0 Overfull \hbox`, `0 LaTeX Warning`, `0` `%` chưa thoát, `0` rò rỉ trên đề trắng *(Tier C: xuất `.zip` Overleaf)*. *(Lỗi → `FIX-LOOP` tại B4.)* |
| **B5 (CĐ5). QA Thị giác đa vòng** | Render PNG `150–200 DPI` (ưu tiên `200 DPI` vòng chốt) bằng `pdftoppm` *(fallback: `fitz` / `pypdfium2`)* vào `05_kiem_thu_qa/qa_pages/vong_X/{loigiai,detrang}/`. Đề lớn (`≥40` câu) có thể tách 4 agent soi song song *(Pixel Forensic · Math/Static Python · 3D CĐ3.5 · 2D/Cây/Ảnh)*. Soi mắt thật đủ **13 Tiêu chí Vàng** (Mục 5) + kiểm trang đuôi thưa (`<45%`). | Đủ bảng điểm 13/13 vào `05_kiem_thu_qa/04_qa_report.md` (tối đa **3 vòng** `vong_1 → vong_3`), `static_pdf_audit.py` báo `ALL PASS`. |
| **B6. Cổng Quyết định (4 nhánh)** | Đối chiếu B1–B5 theo đúng 4 ngưỡng cứng bên dưới. | Chốt rõ 1 nhãn: **`PUBLISH`**, **`FIX-LOOP`**, **`NORMALIZE+WARN`**, hoặc **`STOP-ASK-USER`**. |
| **B7. Đóng gói & dọn rác** *(sau `PUBLISH`)* | Di chuyển 2 PDF sạch vào `06_pdf_thanh_pham/` (`De_Thi_Loi_Giai_Chi_Tiet.pdf`, `De_Thi_Trang.pdf`), xóa `*.aux`, `*.log`, `*.out`, `*.toc`, `_tmp_blank.*`, không để PDF cũ hậu tố phiên bản ở gốc dự án. | `06_pdf_thanh_pham/` chỉ có đúng 2 PDF sạch; hồ sơ `02_visual_manifest.md` + `04_qa_report.md` hoàn chỉnh. |

### 4 nhánh của Cổng Quyết định (B6)
1. **`PUBLISH`:** `0` lỗi/warning/`Overfull`, **13/13 Tiêu chí Vàng PASS**, **100% hình 3D/Oxyz PASS CĐ3.5**, bảng đáp án khớp 100% lời giải → chuyển sang **B7**.
2. **`FIX-LOOP`:** có lỗi sửa được (toán lệch → `B2`; cạnh khuất 3D/8 lỗi → `B3`; lỗi LaTeX/dàn trang/tràn lề/rớt câu → `B4`) và số vòng QA `< 3` → sửa xong quay lại **B5**.
3. **`NORMALIZE+WARN`:** phát hiện câu thiếu dữ kiện/sai đề gốc → **giữ nguyên câu gốc**, chẩn đoán rõ trong `\boxcanhbao`, tạo `[PHIÊN BẢN ĐỀ ĐÃ CHUẨN HÓA]` và giải + kiểm chứng Python riêng ngay bên dưới (ghi minh bạch vào bảng đáp án & `04_qa_report.md`).
4. **`STOP-ASK-USER`:** ảnh gốc quá mờ không đọc được, thiếu công cụ bắt buộc không có fallback phù hợp, mâu thuẫn toán học sau khi giải lại, hoặc hết **3 vòng QA** vẫn còn FAIL → dừng và báo rõ người dùng quyết định.

---

## 2. Cấu trúc thư mục chuẩn (`00` → `06`)

```text
projects/<TEN_DU_AN>/
├── 00_dau_vao/                        # inputs/, inputs_clean/, 00_env_status.md, 00_template_spec.md
├── 01_de_goc/                         # 00_de_goc.md (đề sạch + ranh giới Phần + 5 thẻ hình)
├── 02_loi_giai_va_kiem_chung/         # 01_loigiai_chuan.md, 01_bang_dap_an.md, verify_*.py
├── 03_hinh_anh_assets/                # 02_visual_manifest.md, cropped/, illustrations/, stickers/, luadraw/, asy/, casio/, tikz/{*.tex,scripts/,preview/}
├── 04_xuat_ban_latex/                 # 03_main.tex, sections/ (part_A..G.tex, bang_dap_an.tex), _luadraw/
├── 05_kiem_thu_qa/                    # 04_qa_report.md, qa_pages/vong_X/{loigiai,detrang}/
└── 06_pdf_thanh_pham/                 # De_Thi_Loi_Giai_Chi_Tiet.pdf, De_Thi_Trang.pdf
```

> **Quy tắc đường dẫn tương đối:** biên dịch từ `04_xuat_ban_latex/`; mọi tài nguyên ảnh/sticker/`luadraw`/`TikZ` trỏ qua `../03_hinh_anh_assets/...` (giữ `\input{sections/...}`).
> **Mã hóa UTF-8 (Windows/PS 5.1):** **CẤM** dùng PowerShell 5.1 `Get-Content` / `Set-Content` (hoặc redirection) để sao chép/biến đổi `.tex` sang `_tmp_blank.tex` vì dễ lệch UTF-8 → Windows-1252 gây vỡ font tiếng Việt (`Báº¢N Ä€á»€`, `\x00`) trên `De_Thi_Trang.pdf`. **Bắt buộc** sinh `_tmp_blank.tex` bằng **Python `encoding="utf-8", newline="\n"`** và chạy `static_pdf_audit.py` (quét mojibake/null-byte cả `.tex` & 2 PDF).

---

## 3. Các Nguyên tắc Bắt buộc

1. **Khóa phạm vi CT GDPT 2018 (THCS–THPT VN):** cấm kiến thức Đại học (L'Hôpital, Taylor/Maclaurin, định thức/ma trận nghịch đảo, tích phân suy rộng, PTVP, Lagrange/Cauchy). Ký hiệu chuẩn SGK VN ($C_n^k$, $A_n^k$, khoảng đơn điệu nối bằng **"và"**, cấm `\cup`).
2. **Nội bộ 3 lớp Python · Hiển thị PDF `"2 Lớp"` · Cấm từ khóa AI/công cụ:** nội bộ bắt buộc `Solver ↔ Python ↔ Critic`; **trên PDF cuối tuyệt đối không ghi `"3 Lớp"`, `"Python"`, `"AI"`, `"lỗi AI"`, `"watermark"`, `"Nano Banana"`, `"2,5D"`, `"SymPy/NumPy/SciPy"`, `"GPT/Gemini/Claude/LLM"`** — dùng văn phong học thuật tự nhiên (*"lỗi nét vẽ trong hình minh họa gốc"*, *"vẽ lại rõ ràng"*) và chỉ hiển thị **`2 Lớp: Tự luận + CASIO fx-580VNX`**.
3. **Không ghi nhãn/số phiên bản vào file xuất:** cấm `V2`, `V2.1`, `V2.2`, `Phiên bản V2`, `Editorial V2`, `Mẫu 11 Pro V2` trên bìa, header/footer, nội dung và tên file PDF.
4. **Cỡ chữ chuẩn `11pt` & trung thực bìa:** `\documentclass[11pt,a4paper]{article}`, không dùng `\tiny` cho chữ hướng tới học sinh; khung bìa đủ cao (`KPI 28–29mm`, `4 thẻ đáy 23mm`). **Cấm ghi sai trên bìa** (số hình thật, đúng danh sách `*`, phạm vi câu có CASIO, số mẫu sticker thực dùng).
5. **Phân tầng 4 nhóm đề gốc & đồng bộ `*` (`NORMALIZE+WARN`):** **(A)** thiếu/sai/lỗi AI hình gốc (`*`): giữ nguyên câu gốc + `\boxcanhbao` (chỉ rõ lỗi từng nguồn mạng nếu có) + `[PHIÊN BẢN ĐỀ ĐÃ CHUẨN HÓA]` + giải Python; **(B)** mơ hồ/lệch lượng từ/lệch tên/dữ kiện nhiễu: nêu rõ 2 cách hiểu; **(C)** câu trùng/lặp đề cũ: **vẫn viết lời giải đầy đủ 3–5 dòng**; **(D)** lệch chuyên đề: giữ mã, gắn đúng thẻ thể loại. Khớp 100% danh sách `*` giữa `part_*.tex`, `\flagdeloi`, `BẢNG 1`, `01_bang_dap_an.md` và **2 trang bìa**.
6. **Ảnh bối cảnh thực tế (Lớp A), lai ghép 2.5D & kiểm đếm vật thể:**
   - Ưu tiên công cụ sinh ảnh khả dụng (*`Nano Banana 2` / DALL·E / fallback ghép ảnh liền mạch hoặc vector khi `HTTP 503`/`429`*) — nền `#FFFFFF`, **0 chữ/số rác**, **đúng số lượng vật thể theo đề** (vd: *5 người thử* → đúng **5 ly**).
   - **Cấm** giao toàn bộ hình toán/mạng đường giao phức tạp cho AI: soi pixel gốc **2×–6×**, tách `RGBA` nhân vật/đạo cụ (nếu cần) ghép lên **TikZ 2.5D phân lớp tuyệt đối** (ống nối 2 chiều tách **2 làn 1 chiều song song** có vách ngăn, bóng đổ mềm, xóa file hình cũ xung đột). **Cấm nhúng công thức lộ đáp án vào file hình đề dùng chung.**
   - **Đặt ảnh Lớp A bên phải ngay cạnh câu hỏi** (trên cả 2 PDF, kèm `keepaspectratio`): vuông/đứng (`w/h ≈ 0.8–1.25`) trái `61–64%` / phải **`33–36%`**, `height=4.5–5.0cm`; ngang (`w/h ≥ 1.6`) trái `57–59%` / phải **`38–40%`**, `height=3.6–4.0cm`. Hình toán học đặt **bên dưới**.
7. **Sơ đồ cây xác suất:** TikZ trái → phải (tổng nhánh cùng nút = `1`), nhãn mũi tên **`fill=none` + `sloped, above/below=3pt`** (không cắt mũi tên), khớp màu bi (`Đen ≠ Xanh`) và ký hiệu biến cố (`T_1, T_2, R_1, R_2, E, T\cap D`) với lời giải.
8. **CASIO fx-580VNX đủ 4 phần:** (1) phân tích bản chất → (2) thao tác phím (`MENU`, `D`/`R`, `M`, `\ckey{...}`; **`MENU 5`: dùng `VctAns` `OPTN ↓ 1`, cấm `Ans`**; hồi quy **`MENU 6 → 2`**, đủ `STO A/B`) → (3) đọc LCD (`\casioPair`) → (4) cảnh báo bẫy.
9. **Hình 3D/Oxyz (`luadraw 3.8`) & CĐ3.5:** **cấm** `g:Dpoly(..., {mode=2, twoside=true})`; dùng `Dfacet(..., {mode=5})` + `audit_3d_visibility.py`, **cạnh khuất `dashed` (`0.65pt`) trước – cạnh thấy `solid` (`0.92pt`) sau**. **Khối cầu & mp song song:** mọi đoạn nội cầu (`BN, OM, HM, OE, B*N, HK, B*A, AE_KC, B*E_BC`) đều **nét đứt**, chấm rỗng (`fill=white`) tại giao điểm xuyên mặt cầu/mp (`E_BC, E_KC`); với **khối cầu vĩ tuyến** nâng `phi` (`76°–80°`) để vĩ tuyến trước tách trên `O` và xoay kinh tuyến `BME` về trước (`dα ≈ 45°–55°`) mở rộng `∠EOM`, tách rõ nhãn `R` với góc; dùng **ray-sphere occlusion trong Lua** cắt cạnh sau `(P)` bị cầu che & nâng `phi` (`78°–82°`) để `(Q)` phẳng trên đỉnh `K`. **Quét chọn `viewdir` bằng Python** (`th∈[0,360), ph∈[52,82]`): tách cột dọc (`BB'` xa `GG'`), tách đỉnh phụ khỏi cạnh khung, **điểm ngoài cầu phải chiếu ngoài đường bao (`|C_2d| ≥ 1.18R`)**, mở mặt cắt (`0.28 ≤ |cam·n_P| ≤ 0.65`). Kiểm **barycentric chân $H$** (ngoài mặt → vẽ phần mở rộng mp nét đứt), cấm điểm phụ "ma", đủ góc vuông đáy (`∠BAD`), vectơ dọc `SO` khuất tách lệch; nới `window` `0.8–1.0` đơn vị cho nhãn biên, kéo nhãn vùng dày kèm đường gióng `dotted`, đồng bộ 100% chú thích & `HÌNH X.Y`.
10. **Kiểm toán tự động & bẫy Toán học (`static_pdf_audit.py`):** bắt buộc thoát `\%` trong văn bản, đếm Ma trận `NB/TH/VD/VDC` trực tiếp từ `.tex`, quét rò rỉ đề trắng (loại trừ `TRANG X/Y`), gom trang đuôi thưa (`<45%`), kiểm tra `A_3` (vùng phủ 3 lần), loại tứ giác tự cắt, ĐKXĐ $\forall y$, đủ 2 TH $V_1/V_2$, và **không tin mù quáng bản vá hay lời giải mạng** (luôn đối chiếu đề gốc & Python).
11. **Bìa Hero thu gọn & 5 chủ đề:** `-94mm` trái → `-80mm` phải (~30% A4), chọn qua `\magsetcovertheme{hsa|geometry3d|probability|calculus|logic}`.
12. **Phối hợp skill `ponytail`:** Dùng `ponytail` (`full` mặc định) xuyên suốt khi chỉnh `.tex`/hình/script (sửa nhỏ nhất trọn gốc rễ, kèm kiểm tra tối thiểu, chốt 1–2 dòng bỏ qua/rủi ro); `ponytail-review` sau đợt vá; `ponytail-audit` khi rà toàn repo trước đợt xuất bản lớn.

---

## 4. Tương thích 3 Tier (Đa nền tảng — chi tiết tại `PORTABILITY.md`)

- **Tier A (Full — Local Win/Mac/Linux, TeX Live 2026):** `lualatex` + `luadraw 3.8` + `Lora` HarfBuzz + `pdftoppm` + ảnh `Nano Banana 2` → **2 PDF hoàn chỉnh**.
- **Tier B (Local rút gọn — CLI IDE / TeX cũ):** `xelatex`/`pdflatex` + `TikZ`/`tikz-3dplot` + `fitz`/`pypdfium2` render PNG → **2 PDF (ghi chú Tier B)**.
- **Tier C (Web Sandbox — ChatGPT / Claude.ai / Gemini Spark):** Python verify + `Matplotlib` + sinh `.tex` chuẩn Overleaf → **gói `.zip` sẵn upload Overleaf** + `01_loigiai_chuan.md` + `01_bang_dap_an.md`.

---

## 5. 13 Tiêu chí Vàng QA (B5 / CĐ5)

1. Font tiếng Việt (`Inter` + `Lora Bold` HarfBuzz), cỡ chữ `11pt` dễ đọc & ký hiệu SGK VN đúng chuẩn.
2. Chống tràn lề tuyệt đối (`0 Overfull \hbox` / `vbox`).
3. Hình 3D/Oxyz rõ trên trang thật, đúng thấy–khuất từng cạnh & góc vuông 3D (**CĐ3.5 PASS 100%**).
4. Sơ đồ cây xác suất đủ nhánh, đúng tổng xác suất = `1`.
5. Minh họa thực tế 2 lớp: ảnh Lớp A bên phải đề (0 chữ rác, đúng tỉ lệ) + hình toán Lớp B bên dưới.
6. CASIO fx-580VNX đủ 4 bước giải thích & LCD song song đúng chế độ `D`/`R`.
7. Bố trí hình tối ưu tầm mắt, không dùng float `[htbp]` gây trôi hình.
8. Ngắt trang Phần mới rõ ràng (`\clearpage`), không đặt trước Phần đầu đề trắng & **0 trang trắng thừa**.
9. Chặn thò đầu câu mới (`\needspace` hợp lý).
10. Chặn rớt đuôi câu cũ / tách lẻ `\pullquote` khỏi `\cachmot`.
11. Cân bằng khoảng trắng, footer không chạm nhau, thẻ KPI (`28–29mm`) / 4 thẻ đáy bìa không cắt chữ, sticker `RGBA` đồng đều theo `height=`, không còn trang đuôi thưa (`<45%`).
12. `De_Thi_Trang.pdf` sạch 100% (0 lộ đáp án/lời giải/CASIO/**chữ lộ công thức trong hình TikZ**; **đồng bộ nhãn mức độ & dấu `*` `\flagdeloi`**; 0 nhãn phiên bản / `"3 Lớp"` / `"Python"`).
13. Khớp chéo 100% bảng đáp án, ma trận `NB/TH/VD/VDC` (đếm tự động từ `.tex`), danh sách `*`, số liệu bìa & script kiểm chứng Python nội bộ.

---

## 6. Tài nguyên đóng gói kèm trong skill

- `HUONG_DAN_SU_DUNG_NHANH.md` — cẩm nang nhanh cho người dùng.
- `PORTABILITY.md` — hướng dẫn gắn đa nền tảng (Antigravity, Claude Code, Cursor, Gemini CLI, Web Sandbox) & bảng 3 Tier.
- `QUICKSTART_PROMPT.txt` — đoạn prompt copy–paste mở chat mới.
- `references/` — `AGENTS_RULES.md`, `Master_Prompt_AI_Agent_Toan_THPT_VN-v2.docx`, `Huong_Dan_Cai_Dat_Moi_Truong_AI_Agent.md`, `02_visual_manifest_mau.md`.
- `templates/` — `03_main_template.tex`, `template_mau_11_pro_v2.tex`, `luadraw_examples/` (5 mẫu chuẩn `F01, F03, F07, C01, C07`).
- `assets/` — `stickers/` (10 sticker `RGBA`), `tikz_examples/` (`B01, D01, D04`).
- `scripts/` — `check_env.py`, `check_env.ps1`, `smoke_test.py`, `init_project.py`, `audit_3d_visibility.py`, `verify_3d_template.py`, `static_pdf_audit.py`.
