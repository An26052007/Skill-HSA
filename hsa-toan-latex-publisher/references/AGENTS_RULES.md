# Quy tắc làm việc cho Workspace HSA

> **Nguồn chuẩn:** [Master_Prompt_AI_Agent_Toan_THPT_VN-v2.docx](materials/Master_Prompt_AI_Agent_Toan_THPT_VN-v2.docx) · [Huong_Dan_Cai_Dat_Moi_Truong_AI_Agent.md](04_Tai_Lieu_Cong_Cu_AI/Huong_Dan_Cai_Dat_Moi_Truong_AI_Agent.md)
> **Template sẵn dùng:** [template_mau_11_pro_v2.tex](templates/template_mau_11_pro_v2.tex) (10 sticker RGBA tách nền tại `templates/assets/stickers/`).
> Áp dụng mặc định cho quy trình **6 công đoạn (`0 → 5`)** & **2 Pha (`A1–A3`, `B0–B7`)**: **Giải & Xuất bản tài liệu Toán THCS–THPT VN / HSA bằng LaTeX**.

---

## 1. 12 Nguyên tắc Vàng & Quy tắc Chống lag khung chat

1. **Khóa phạm vi CT GDPT 2018 (THCS–THPT VN):** Chỉ dùng kiến thức phổ thông (Ta-lét, Pytago, hệ thức lượng, Vi-ét, hàm số, mũ–logarit, tích phân, HHKG cổ điển, Oxyz, thống kê ghép nhóm, xác suất có điều kiện/toàn phần/Bayes). **CẤM TUYỆT ĐỐI** kiến thức Đại học (L'Hôpital, Taylor/Maclaurin, định thức/ma trận nghịch đảo, tích phân suy rộng, PTVP, Lagrange/Cauchy). Ký hiệu chuẩn SGK VN ($C_n^k$, $A_n^k$, tọa độ `;`, khoảng đơn điệu nối **"và"**, cấm `\cup`).
2. **Kiểm chứng 3 lớp bắt buộc & kiểm định độc lập:** `Solver ↔ Python (SymPy/NumPy/SciPy) ↔ Critic`. **Không tin mù quáng** lời giải trôi nổi lẫn phản biện ngoài — luôn đối chiếu trực tiếp đề gốc & Python (vd: bác bỏ góc `45°/60°` khi đề ghi `21°B`). Cảnh giác bẫy: **vùng phủ $\ge 3$ lần ($A_3$)** khi tính chồng lấn (kiểm `dblquad`/Monte Carlo); **loại tứ giác tự cắt** (kiểm giao điểm cạnh bên vs đường chéo); **ĐKXĐ đúng với $\forall y$** (không chỉ $\Delta'_y \le 0$); **xét đủ 2 trường hợp** khi tỉ số $V_1/V_2$ không nêu rõ khối trên/dưới; chứng minh **nghiệm duy nhất** thay vì đoán thử.
3. **Chọn lọc, phân tầng 4 nhóm đề gốc & đồng bộ dấu `*`:** Cấm bịa dữ liệu mờ. Phân rõ: **(A) Thiếu/mâu thuẫn/lỗi AI hình gốc (`*`)** — bắt buộc đủ 3 ý ngay tại câu: chẩn đoán trong `\boxcanhbao` (sai ở đâu, thế nào, chỉ rõ lỗi từng nguồn mạng nếu có, cần sửa gì) → `[PHIÊN BẢN ĐỀ ĐÃ CHUẨN HÓA]` sát nhất đề gốc → giải & kiểm chứng Python ngay bên dưới (giữ nguyên câu gốc); **(B) Diễn đạt mơ hồ/lệch lượng từ/lệch tên/dữ kiện nhiễu** — ghi rõ 2 cách hiểu & giả thiết ngầm; **(C) Câu trùng lặp nội bộ / lặp từ đề trước** — ghi rõ cặp trùng và **vẫn viết lời giải tự thân đầy đủ 3–5 dòng** (cấm chỉ ghi *"Lặp từ đề cũ"*); **(D) Câu lệch chuyên đề** — giữ nguyên mã câu, gắn đúng thẻ thể loại (vd `[Số học]`). Danh sách câu `*` phải **khớp 100%** giữa `part_*.tex`, `\flagdeloi`, `BẢNG 1`, `01_bang_dap_an.md` và **cả 2 trang bìa**.
4. **Minh họa thực tế (`Nano Banana 2`), lai ghép 2.5D & kiểm đếm vật thể:**
   - Bài có yếu tố thực tế ưu tiên **`Nano Banana 2`** vẽ **Lớp A** nền `#FFFFFF`, **0 chữ/số/công thức rác**. Kiểm đếm **đúng số lượng vật thể theo đề** (vd: *5 người thử* → đúng **5 ly**, cấm vẽ 3 ly!). Khi AI gặp `HTTP 503`/`429`, ghép ảnh liền mạch cùng nét hoặc dựng vector flat-editorial tương đương.
   - **Soi pixel 2×–6× (`forensic crop`) trước khi vẽ lại hình có đường giao/cầu vượt/mũi tên.** Mọi hình mang ràng buộc **topo nghiêm ngặt** (mạng ống/cầu vượt 2 chiều, lưới ô, đồ thị, BBT, sơ đồ cây, mạch điện, LCD CASIO) **CẤM giao toàn bộ cho AI** — **bắt buộc dựng bằng TikZ/`luadraw`/`pgfplots`/`asy` phân lớp tuyệt đối** (`bg → back → back-arrows → halo/shadow → front-bridge → front-arrows → badges → props`). Với tranh truyện có nhân vật/đạo cụ đẹp, tách nền `RGBA` (flood-fill giữ nguyên lông trắng) ghép lên khung TikZ 2.5D. Đường nối 2 chiều phải tách **2 làn 1 chiều song song có vách ngăn** (cấm mũi tên đâm đầu hoặc đè xuyên thành ống trước). **Xóa ngay file hình cũ mâu thuẫn topo.**
5. **Sơ đồ cây xác suất & chống cắt mũi tên:** Mọi bài xác suất có điều kiện/toàn phần/Bayes phải có sơ đồ cây TikZ trái → phải (tổng nhánh cùng nút = `1`). Dùng **`fill=none` + `sloped, above/below=3pt`** cho nhãn trên mũi tên xiên (cấm `fill=white` cắt đứt mũi tên ở `300 DPI`). Đối chiếu **từng màu/biến cố** với đề (cấm nhầm `Đen` thành `Xanh`), đồng bộ ký hiệu biến cố (`T_1, T_2`, `R_1, R_2`, `E`, `T\cap D`) giữa chữ và cây.
6. **Quy ước 2 lớp cho bài thực tế & cấm rò rỉ trong hình đề:** Lớp A (đặt **bên phải** câu hỏi) + Lớp B (đặt **bên dưới**). **CẤM** nhúng công thức tổng quát hoặc dòng lộ đáp án vào file TikZ dùng chung cho cả 2 bản PDF (vd: lưới `G1` — chỉ đặt công thức trong `\ifloigiai`).
7. **Chuẩn vẽ Hình học không gian 3D / Oxyz & Kiểm định CĐ3.5 (MỞ RỘNG):**
   - **Thấy–khuất tuyệt đối (đa diện, khối cầu & ray-casting):** nét liền (`solid`, `0.85–1.0pt`) cho cạnh nhìn thấy trực tiếp; nét đứt (`dashed`, `0.60–0.70pt`) cho mọi cạnh/đoạn khuất (`S.ABCD` nhìn `SAB, SBC` thì `SD, DA, DC` đứt; **mọi đoạn bên trong khối cầu đục** gồm trục `BN`, bán kính `OM, HM, OE, B*N`, đường kính `HK`, dây cung `B*A, AE_KC, B*E_BC` đều **nét đứt**, kể cả đoạn đỏ cực trị!). Khi đoạn thẳng xuyên mặt cầu/mặt phẳng cắt, **đánh dấu chấm rỗng (`fill=white`)** đúng tại giao điểm đổi nét `dashed ↔ solid`. Với **khối cầu vĩ tuyến** (`B.1`), nâng `phi` (`76°–80°`) để vĩ tuyến trước nằm tách hẳn trên tâm `O` và xoay kinh tuyến `BME` về trước (`dα ≈ 45°–55°`) mở rộng `∠EOM`, tách nhãn `R` với số đo góc. Với **mặt cầu kẹp giữa 2 mặt phẳng song song `(P),(Q)`**, **dùng giao điểm tia–cầu (`ray-sphere occlusion`) trong Lua** tự động chuyển phần cạnh sau `(P)` bị cầu che sang `dashed`, và nâng `phi` (`78°–82°`) để `(Q)` nằm phẳng trên đỉnh `K`. Cấm ỷ lại `Dpoly(..., twoside=true)`; dùng `Dfacet(mode=5)` + `audit_3d_visibility.py`.
   - **Quét chọn góc nhìn `viewdir` tối ưu bằng Python (cấm dùng góc mặc định cứng nhắc):** quét `th ∈ [0°,360°), ph ∈ [52°,82°]` đảm bảo: **(1) tách rõ các cột dọc/trục nội khối** (vd lăng trụ đều `F.1`: `BB'` không đè `GG'`); **(2) tách đỉnh phụ khỏi cạnh khung** (`min dist_2d(v_phụ, edge)`); **(3) đúng quan hệ trong/ngoài 3D** (điểm **ngoài** mặt cầu như `B*C=3√3>√6` bắt buộc chiếu **ra ngoài** đường bao `|C_2d| ≥ 1.18R`!); **(4) mở rộng mặt cắt/đa diện** (`0.28 ≤ |cam·n_P| ≤ 0.65` tránh dẹt/chồng).
   - **Chân đường vuông góc ngoài mặt đa giác & điểm phụ:** kiểm **barycentric** của $H$ trong tam giác mặt — nếu âm thì **cấm để $H$ lơ lửng**, vẽ **phần mở rộng mặt phẳng** bán trong suốt viền nét đứt kèm đoạn gióng chứa $H$ (hoặc đổi sang đường vuông góc nằm trong mặt). **Mọi điểm phụ vẽ trên hình phải định nghĩa trong chữ.**
   - **Ký hiệu, nhãn & CĐ3.5 bắt buộc:** HHKG đáy ngang, cạnh xiên `35°–45°` (co `0.45–0.65`), trục đứng `90°`; Oxyz `Ox` chéo xuống trái, `Oy` sang phải, `Oz` thẳng đứng. Góc vuông 3D (`Dangle3d` — đủ cả góc đáy `∠BAD`, tâm khuất dùng `dashed`). Vectơ dọc `SO` khuất: giữ `SO` nét đứt mờ, tách lệch mũi tên đỏ kèm ghi chú tỉ lệ. Chừa `window` rộng `0.8–1.0` đơn vị cho nhãn biên dài; kéo nhãn vùng dày ra ngoài kèm đường gióng `dotted` mảnh; ghi rõ `viewdir` + danh sách `SOLID/DASHED` đầu file `.tex`. Soi PNG `300 DPI` **và trang PDF thật** kiểm thấy–khuất, khớp đề, đánh số `HÌNH X.Y` và đồng bộ 100% chú thích. Ghi `PASS/FAIL` vào `02_visual_manifest.md`.
8. **Giải thích dễ hiểu mẹo bấm CASIO fx-580VNX:** Đủ 4 phần: **(1) Phân tích bản chất** vì sao bấm thế → **(2) Thao tác phím** đúng chế độ (`MENU`, `D`/`R`, `M`, `\ckey{...}` — nhớ **`MENU 5`: tích có hướng lưu ở `VctAns` (`OPTN ↓ 1`), CẤM dùng `Ans` vô hướng!**; hồi quy tuyến tính **`MENU 6 → 2`**, ghi đủ `[=]`, `STO A/B` và công thức bấm lại) → **(3) Đọc LCD (`\casioPair`)** → **(4) Cảnh báo bẫy bấm máy**.
9. **Ngắt trang, 2 ấn bản sạch & đồng bộ tuyệt đối:** `\clearpage` giữa các Phần lớn (cấm đặt trước Phần đầu đề trắng). Bản `\loigiaifalse` sạch 100% đáp án/lời giải/CASIO/hình giải, **đồng bộ** nhãn mức độ (`NB/TH/VD/VDC`) và dấu `*` + `\flagdeloi` không lộ đáp án.
10. **Ưu tiên vector thay ảnh cắt mờ & soi mắt thật 100%:** Lưới ô, ma phương, bảng Latin, sơ đồ hình học, đồ thị, vùng tích phân cắt từ đề gốc phải ưu tiên vẽ lại bằng vector. *"Compiling is not checking"*: bắt buộc duyệt mắt thật PNG.
11. **Kiểm toán tự động `.tex` + PDF (`static_pdf_audit.py`) & tính trung thực trên bìa:** Trước khi chốt phải chạy script kiểm tra: **(a) thoát `\%` trong văn bản** (cấm `100%` trần gây cụt dòng!); **(b) cân bằng `\ifloigiai/\fi` & ngoặc**; **(c) đếm trực tiếp Ma trận `NB/TH/VD/VDC` từ `\begin{baitap}[...]`** (cấm đếm tay!); **(d) quét rò rỉ `De_Thi_Trang.pdf`** loại trừ chân trang `TRANG X/Y`; **(e) phát hiện trang đuôi thưa (`<45%`)** để gom 2–4 dòng lẻ cuối chuyên đề; **(f) trung thực 100% trên trang bìa** (số hình thật, số câu `*`, phạm vi câu có CASIO, số mẫu sticker thực dùng — cấm phóng đại!).
12. **Kiểm toán đa góc bằng đội agent cho đề lớn (`≥ 40` câu / hậu kiểm cuối):** tách song song 4 góc độc lập không đè file: *(i) Pixel Forensic* (tranh/cắt giao phức tạp) · *(ii) Math & Static-Scan Python* · *(iii) 3D `luadraw` CĐ3.5* · *(iv) 2D TikZ/cây/ảnh minh họa*. Không đổ toàn văn đề/code dài lên chat.

---

## 2. Quy trình 6 Công đoạn (`0 → 5`) & Cấu trúc thư mục chuẩn (v2.3)

```text
projects/<TEN_DU_AN>/
├── 00_dau_vao/                        # Đầu vào gốc & môi trường (CĐ0–1)
│   ├── inputs/                        # Đề gốc (PDF/DOCX/nhiều ảnh rời) & bản sao mẫu .tex
│   ├── inputs_clean/                  # Ảnh đã xoay EXIF, deskew, khử bóng (giữ nguyên gốc)
│   ├── 00_env_status.md               # Đầu ra CĐ0: engine 3D khả dụng, thư viện, skills
│   └── 00_template_spec.md            # Đầu ra CĐ1: engine, font, màu HEX, macro template
├── 01_de_goc/                         # Bóc tách đề gốc (CĐ1)
│   └── 00_de_goc.md                   # Đề sạch + ranh giới Phần + 5 thẻ hình
├── 02_loi_giai_va_kiem_chung/         # Giải, đáp án & kiểm chứng Python (CĐ2)
│   ├── 01_loigiai_chuan.md            # Tự luận + CASIO 580 + LCD + Spec hình
│   ├── 01_bang_dap_an.md              # Đáp án nhanh (I, II a/b/c/d, III) + Ma trận
│   └── verify_*.py                    # Script Python kiểm chứng độc lập (SymPy/NumPy/SciPy)
├── 03_hinh_anh_assets/                # Toàn bộ tài nguyên hình & mã vẽ (CĐ3)
│   ├── 02_visual_manifest.md          # Ánh xạ toàn bộ hình & kết quả soi 8/8
│   ├── cropped/                       # Hình cắt từ đề gốc (300 DPI, nền #FFFFFF)
│   ├── illustrations/                 # Ảnh bối cảnh thực tế Lớp A (ưu tiên Nano Banana 2)
│   ├── stickers/                      # Bộ 10 sticker linh vật RGBA tách nền trong suốt
│   ├── luadraw/                       # Mã nguồn luadraw 3.8 (cau_XX.tex)
│   ├── asy/                           # Mã nguồn Asymptote (cau_XX.asy → PDF vector)
│   ├── casio/                         # (Hybrid) Ảnh chụp màn hình CASIO thật
│   └── tikz/                          # Hình 2D / đồ thị / BBT / sơ đồ cây TikZ
│       ├── *.tex                      # Mã nguồn từng hình TikZ/pgfplots
│       ├── scripts/                   # Script Python tọa độ hóa 3D (verify_3d.py) + render test
│       └── preview/                   # Ảnh PNG preview 300 DPI soi từng hình
├── 04_xuat_ban_latex/                 # Mã nguồn LaTeX & file biên dịch (CĐ4)
│   ├── 03_main.tex                    # Mặc định \loigiaitrue (trỏ tài nguyên: ../03_hinh_anh_assets/)
│   ├── sections/                      # Các file phần tách rời (part_A..G.tex, bang_dap_an.tex)
│   └── _luadraw/                      # Bộ đệm .tkz tự sinh khi chạy luadraw 3.8
├── 05_kiem_thu_qa/                    # Kiểm thử thị giác đa vòng (CĐ5)
│   ├── 04_qa_report.md                # Nhật ký kiểm thử 13 Tiêu chí Vàng
│   └── qa_pages/vong_1/{loigiai,detrang}/  # Ảnh PNG 200 DPI (tăng lên vong_2, vong_3)
└── 06_pdf_thanh_pham/                 # 2 Ấn bản PDF xuất bản cuối cùng (không để file rác)
    ├── De_Thi_Loi_Giai_Chi_Tiet.pdf   # Ấn bản Lời giải chi tiết (\loigiaitrue)
    └── De_Thi_Trang.pdf               # Ấn bản Đề thi trắng (\loigiaifalse)
```

> **Quy ước đường dẫn tương đối trong `04_xuat_ban_latex/`:** Khi biên dịch `lualatex` từ trong `04_xuat_ban_latex/`, mọi đường dẫn tới hình/sticker/mã `luadraw`/`TikZ` phải dùng tiền tố `../03_hinh_anh_assets/...` (giữ `\input{sections/...}` tại chỗ). Biên dịch xong di chuyển 2 PDF sạch sang `06_pdf_thanh_pham/` và dọn `*.aux`, `*.log`, `*.out`, `*.toc`, `_tmp_blank.*`. Không để trùng bản PDF cũ có hậu tố phiên bản ở gốc dự án.

- **Công đoạn 0 (`00_dau_vao/00_env_status.md`):** Tạo đủ 7 thư mục `00_dau_vao/` → `06_pdf_thanh_pham/`; kiểm tra `lualatex`/`xelatex`/`pdflatex`/`latexmk`/`asy`/`pdftoppm`/`pdfcrop`/Python (`sympy`, `numpy`, `scipy`, `PIL`, `cv2`, `fitz`, `pypdf`, `pdfplumber`, `pypdfium2`), OCR (`marker_single`/`mineru`), gói LaTeX lõi và `.agents/skills/`.
- **Công đoạn 1 (`00_dau_vao/00_template_spec.md`, `01_de_goc/00_de_goc.md`):** Hỗ trợ `.png/.jpg/.jpeg/.webp/.heic`, PDF text/scan, `.docx`. Tiền xử lý EXIF/`deskew`, sắp thứ tự logic (không tin tên file), ghép câu vắt trang, đối chiếu chéo OCR + Vision. Gắn đủ 5 thẻ: `[CÓ HÌNH ĐỀ GỐC]`, `[BẮT BUỘC HÌNH 3D / OXYZ]`, `[BẮT BUỘC SƠ ĐỒ CÂY]`, `[BẮT BUỘC MINH HỌA THỰC TẾ]`, `[CẦN HÌNH 2D / ĐỒ THỊ / BBT]`. Phát hiện sớm câu thiếu dữ kiện/sai đề.
- **Công đoạn 2 (`02_loi_giai_va_kiem_chung/`):** Đề **> 15 câu** chia lô **8–12 câu/lượt**. Lưu `01_loigiai_chuan.md`, `01_bang_dap_an.md` và script `verify_*.py`. Từng câu đủ: `Đáp án chốt` → `Cách 1: Tự luận` → `Cách 2: CASIO fx-580VNX` (đủ 4 phần giải thích *vì sao bấm thế*) → `[CASIO_LCD]` → `[HÌNH_3D_SPEC]` (ghi rõ nét liền/nét đứt!) / `[TREE_SPEC]` → `[BOX_CHIENTHUAT]` → `[BOX_BIENTHE]` (2–3 câu VDC). Câu sai/thiếu đề thêm: **chẩn đoán sai ở đâu/thiếu gì → `[PHIÊN BẢN ĐỀ ĐÃ CHUẨN HÓA]` → lời giải chuẩn hóa ngay bên dưới**.
- **Công đoạn 3 (`03_hinh_anh_assets/`):** Lưu `02_visual_manifest.md` và toàn bộ `cropped/`, `illustrations/`, `stickers/`, `luadraw/`, `asy/`, `casio/`, `tikz/{*.tex,scripts/,preview/}`.
  - **Chọn engine 3D:** (1) `lualatex` + `luadraw 3.8` (`[3d]`) → (2) `Asymptote` (`solids.asy`) → (3) Python 3D Projection + `TikZ`/`tikz-3dplot`.
  - **Giao thức 7 Lớp 3D/Oxyz:** (1) Python tọa độ hóa + `assert` vuông góc (`abs(dot(u,v)) < 1e-9`) → (2) Chọn engine → (3) 4 ngưỡng Anti-Degeneracy (đỉnh-đỉnh `>12%`, đỉnh-cạnh `>6%`, góc 2 đoạn phụ `>10°`, tỷ lệ đáy `0.22–0.42`) → (4) Nét liền/đứt & tách đoạn xuyên khối (`0.85–1.0pt` vs `0.60–0.70pt`) → (5) Góc vuông hình bình hành 3D & tô mặt `opacity=0.12–0.18` → (6) Chống đè nhãn → (7) Soi PNG **300 DPI** đạt đủ **8/8 lỗi chí mạng**.
  - **Minh họa thực tế:** ưu tiên **`Nano Banana 2`** tạo ảnh Lớp A nền `#FFFFFF`, 0 chữ/số rác; luôn ghép kèm Lớp B vector khi có yếu tố toán/xác suất/mô hình hóa.
- **Công đoạn 4 (`04_xuat_ban_latex/` → `06_pdf_thanh_pham/`):** Biên dịch tối thiểu 2 lượt từ `04_xuat_ban_latex/`, 0 lỗi. **4 Luật phân trang:** `\clearpage` giữa các Phần lớn (không đặt trước Phần đầu đề trắng); cấm float `[htbp]`; `\needspace{9\baselineskip}` (chữ) / `13–16\baselineskip` (có hình); `\widowpenalty=\clubpenalty=\displaywidowpenalty=10000`.
- **Công đoạn 5 (`05_kiem_thu_qa/`):** Render **150–200 DPI (ưu tiên 200 DPI vòng chốt)** cả 2 PDF từ `06_pdf_thanh_pham/` vào `05_kiem_thu_qa/qa_pages/vong_X/{loigiai,detrang}/`, lặp tối đa 3 vòng theo **13 Tiêu chí Vàng**: (1) font/dấu/ký hiệu VN; (2) chống tràn lề; (3) hình 3D/Oxyz rõ trên trang thật (đủ nét liền/đứt, góc vuông 3D); (4) sơ đồ cây đủ & đúng tổng=1; (5) thực tế 2 lớp (`Nano Banana 2` + vector) sạch chữ rác; (6) LCD CASIO song song đúng `D`/`R` & giải thích đủ *vì sao bấm thế*; (7) bố trí hình tối ưu tầm mắt; (8) ngắt trang Phần mới & không trang trắng thừa; (9) chặn thò đầu câu mới; (10) chặn rớt đuôi câu cũ; (11) cân bằng khoảng trắng & đồng bộ sticker; (12) đề trắng sạch 100%; (13) khớp chéo 100% bảng đáp án với lời giải.

---

## 3. Lưu ý Kỹ thuật Môi trường Windows & Template Mẫu 11 Pro

- **TeX Live 2026 (`C:\texlive\2026\bin\windows\`):** `lualatex` (LuaHBTeX 1.24.0), `xelatex`, `pdflatex`, `latexmk`, `tlmgr`, `kpsewhich`, `pdfcrop`, `asy` (3.09), `rungs` (`tlgs\bin\gswin64c.exe`). Đủ 13/13 gói lõi (`luadraw 3.8`, `tkz-elements`, `tkz-euclide`, `tkz-tab`, `tikz-3dplot`, `pgfplots`, `tcolorbox`, `adjustbox`, `needspace`, `booktabs`, `caption`, `tabularx`, `tikz`).
- **`luadraw 3.8`:** Bắt buộc `\usepackage[3d]{luadraw}`, dùng namespace `luadraw.graph3d` & `luadraw.pt3d.M`, **không** dùng pha màu `!` trực tiếp trong `Dpoly`/`Dfacet`, luôn tách file `.tex` rời khi nhúng qua `\input{...}` trong `\magfigure`.
- **Poppler 26.09.0 (`pdftoppm`) & ImageMagick 7.1.2.38 (`magick`):** đã cài qua `winget`.
- **Python `.venv` (`c:\Users\HP\Downloads\HSA\.venv\Scripts\python.exe`):** `sympy`, `numpy`, `scipy`, `PIL`, `fitz`, `cv2`, `matplotlib`, `torch` (CPU), `marker-pdf`, `pypdf`, `pdfplumber 0.11.9`, `pypdfium2 5.10.1`.
- **Mã hóa UTF-8 (`_tmp_blank.tex`):** **CẤM** PS 5.1 `Get-Content`/`Set-Content`/redirection (UTF-8→Windows-1252 vỡ font `Báº¢N Ä€á»€`, `\x00` trên `De_Thi_Trang.pdf`); **bắt buộc** dùng Python `encoding="utf-8", newline="\n"` + `static_pdf_audit.py`.
- **Fix `Lora Bold` trên TeX Live 2026:** Bắt buộc `Renderer = HarfBuzz` kèm `axis={wght=400/700}` (có sẵn trong `templates/template_mau_11_pro_v2.tex`).
- **Quy tắc Thiết kế Bìa Hero Thu gọn & Chủ đề Linh hoạt (MỞ RỘNG v2.2):**
  - **Thu hẹp nền xanh:** Banner Hero trên cùng chỉ chiếm khoảng **~28–32% chiều cao trang A4** (`yshift=-94mm` trái → `-80mm` phải, tuyệt đối không tràn gần nửa trang `142mm`!), chừa phần trắng rộng rãi bên dưới cho 3 thẻ KPI, Mục lục, dải hướng dẫn và chân trang cân đối.
  - **Minh họa vector đa hình & đổi chủ đề linh hoạt:** Chọn qua `\magsetcovertheme{<tên>}` (hỗ trợ sẵn 5 chủ đề: `hsa` tổng hợp đa phân môn · `geometry3d` HHKG 3D/Oxyz · `probability` xác suất/cây/chuông · `calculus` hàm số/tích phân/tiếp tuyến · `logic` logic/ma phương/mạng đồ thị). Luôn vẽ phong phú nhiều họa tiết toán học mảnh hài hòa bên nửa phải Hero (giữ vùng chữ bên trái thoáng, độ tương phản cao).
- **Quy tắc Trình bày Chữ, Nhãn Phiên bản, "2 Lớp" & Vị trí Ảnh Thực tế (BỔ SUNG MỚI):**
  - **Kiểm thẻ KPI & dòng phụ trên bìa:** tăng chiều cao thẻ KPI lên **`28–29mm`** (tránh cắt dòng 2 của nhãn phụ); không dùng `\tiny` cho chữ học sinh.
  - **Không ghi phiên bản vào file xuất:** cấm đưa nhãn phiên bản kỹ thuật (`Phiên bản V2`, `CHUẨN V2.1`, `V2.2`, `Editorial V2`, `Mẫu 11 Pro V2`...) vào nội dung PDF, bìa, header/footer hay hậu tố tên file PDF (`De_Thi_Loi_Giai_Chi_Tiet.pdf`, `De_Thi_Trang.pdf`).
  - **Hiển thị PDF là "2 Lớp: Tự luận + CASIO" & cấm từ khóa AI/công cụ nội bộ:** trên PDF cuối **không** ghi `"3 Lớp"`, `"Python"`, `"AI"`, `"lỗi AI"`, `"watermark"`, `"Nano Banana"`, `"2,5D"`, `"SymPy/NumPy/SciPy"`, `"GPT/Gemini/Claude/LLM"` (diễn đạt tự nhiên: *"lỗi nét vẽ trong hình minh họa gốc"*, *"vẽ lại rõ ràng"*). Đổi KPI/chip/hướng dẫn sang **`2 Lớp` — Tự luận + CASIO fx-580VNX**; **nội bộ vẫn kiểm chứng 3 lớp `Solver ↔ Python ↔ Critic`**.
  - **Vị trí & kích thước ảnh `Nano Banana 2` vs hình toán học:** mọi bài có ảnh minh họa thực tế tạo bằng **`Nano Banana 2` (Lớp A)** ưu tiên **đặt bên phải câu hỏi** (bố cục 2 cột trong khung đề bài: ảnh vuông/đứng dùng trái ~`61–64%` / phải ~`33–36%`, `height=4.5–5.0cm`; ảnh ngang dùng trái ~`57–59%` / phải ~`38–40%`, `height=3.6–4.0cm`, luôn kèm `keepaspectratio`, nền `#FFFFFF`). Các hình toán học (**đồ thị, BBT, HHKG 3D / Oxyz, sơ đồ cây, mạch điện, bảng ma phương...**) **giữ ở bên dưới** đề bài hoặc lời giải.
- **Bộ 10 Sticker (`assets/stickers/`):** Dùng bản `RGBA` tách nền trong suốt (`templates/assets/stickers/`), luôn chốt theo **`height=`**: `0.75–1.0cm` (icon tiêu đề), `1.2–1.8cm` (lề/góc box), `2.2–3.0cm` (đầu/cuối đề). Ánh xạ 1-1: `think`→`\boxchienthuat`, `casio`→`\boxcasio`, `alert`→`\boxcanhbao`, `levelup`→`\boxbienthe`, `cheer`→`\boxtongket`, `formula`→`\boxcongthuc`, `speed`→`\boxgiainhanh`, `geometry`→`\boxhinhhoc`, `check`→`\boxkiemtra`, `note`→`\boxghinho`.
- **Phối hợp skill `ponytail`:** Mặc định bật `ponytail` (`full`) khi sửa `.tex`/mã hình/script (sửa nhỏ nhất giải trọn gốc rễ, kèm kiểm tra tối thiểu, chốt 1–2 dòng bỏ qua/rủi ro). Dùng `ponytail-review` sau đợt vá mã/script, và `ponytail-audit` khi rà toàn repo trước đợt xuất bản lớn.
