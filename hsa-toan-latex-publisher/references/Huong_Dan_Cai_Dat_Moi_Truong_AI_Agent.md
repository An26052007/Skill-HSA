# HƯỚNG DẪN CÀI ĐẶT MÔI TRƯỜNG & CÔNG CỤ CHUẨN CHO AI AGENT
*(Dành cho quy trình 6 công đoạn `0 → 5`: Giải & Xuất bản tài liệu Toán THCS–THPT Việt Nam bằng LaTeX)*

Tài liệu này là danh sách cấu hình tiêu chuẩn để AI Agent (trên Gemini Spark, Gemini CLI, Cursor, hoặc Docker container) tự kiểm tra, cài đặt và vận hành trơn tru toàn bộ quy trình từ đọc đề gốc → kiểm chứng toán học 100% → dựng hình 3D/Oxyz & Sơ đồ cây → biên dịch 2 bản PDF → kiểm thử thị giác đa vòng.

---

## 1. Kiến trúc Stack 5 Lớp (Tối giản & Hiệu năng cao)

| Công đoạn | Công cụ / Thư viện lõi | Mục đích chính |
| :--- | :--- | :--- |
| **1. Đọc đề gốc (PDF/Ảnh → MD)** | `MinerU` (ưu tiên) hoặc `Marker` | Bóc tách công thức toán LaTeX, bảng biểu và tự động tách ảnh gốc từ đề thi. |
| **2. Kiểm chứng Toán & Tính 3D** | `Python 3.10+`, `SymPy`, `NumPy`, `SciPy` | Kiểm chứng độc lập 100% đáp án, số liệu CASIO fx-580VNX và tính tọa độ 3D/Oxyz. |
| **3. Dựng hình & Biên dịch LaTeX** | `TeX Live` (Full), `luadraw`, `Asymptote`, `TikZ` | Vẽ hình học không gian/Oxyz tự xử lý nét khuất, sơ đồ cây xác suất, khung LCD CASIO. |
| **4. Xử lý ảnh & Render QA** | `Poppler` (`pdftoppm`), `Pillow`, `PyMuPDF` (`fitz`) | Cắt sạch ảnh đề gốc, tách bộ 10 sticker RGBA, chuyển PDF sang PNG 150–200 DPI để soi lỗi. |
| **5. Bộ Agent Skills chuẩn hóa** | `mineru`, `tikz-diagrams`, `latex-document`, `math-paper` | Khóa quy trình biên dịch đa vòng, chống đè nhãn TikZ và bắt buộc duyệt mắt thật. |

---

## 2. Cài đặt Gói Hệ thống (Linux / Ubuntu / WSL / Docker)

Chạy lệnh sau để cài đầy đủ trình biên dịch LaTeX, công cụ đồ họa vector 3D và bộ render PDF sang ảnh PNG:

```bash
sudo apt-get update && sudo apt-get install -y \
  texlive-full \
  asymptote \
  poppler-utils \
  ghostscript \
  imagemagick \
  pdfcrop \
  python3-pip \
  python3-venv \
  git \
  curl
```

> **Lưu ý tiết kiệm dung lượng (nếu không dùng `texlive-full`):**
> Tối thiểu phải có các gói: `texlive-latex-extra`, `texlive-luatex`, `texlive-xetex`, `texlive-lang-other` (tiếng Việt), `texlive-pictures`, `texlive-science`, `texlive-fonts-recommended`, `texlive-fonts-extra`, `latexmk`.

### Cập nhật gói vẽ 3D chuyên sâu trên TeX Live (`tlmgr`)
Đảm bảo các gói toán học & hình học không gian mới nhất đã có sẵn:

```bash
tlmgr update --self
tlmgr install luadraw tkz-elements tkz-euclide tkz-tab tikz-3dplot pgfplots tcolorbox adjustbox needspace booktabs caption tabularx
```

---

## 3. Cài đặt Môi trường Python (Kiểm chứng Toán + Xử lý ảnh + OCR)

Khởi tạo môi trường ảo riêng để tránh xung đột thư viện:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
```

### 3.1. Nhóm lõi bắt buộc (Toán học 100% + Tọa độ 3D + Xử lý ảnh/PDF)
```bash
pip install sympy numpy scipy pillow pymupdf opencv-python-headless matplotlib
```
* **`sympy`, `numpy`, `scipy`:** Chạy script kiểm chứng độc lập cho Công đoạn 2 (nghiệm, cực trị, tích phân, xác suất Bayes, tọa độ Oxyz) và thuật toán tối ưu góc chiếu 3D → 2D ở Công đoạn 3.
* **`pymupdf` (`fitz`), `pillow`, `opencv-python-headless`:** Cắt hình từ đề gốc, khử nền xám thành nền trắng tinh `#FFFFFF`, cắt tách bộ 10 sticker RGBA từ Character Sheet.

### 3.2. Nhóm đọc đề PDF/Ảnh sang Markdown (Chọn 1 trong 2)
* **Lựa chọn 1 — `MinerU` (Khuyên dùng cho đề nhiều công thức & bảng phức tạp):**
  ```bash
  pip install -U "mineru[core]"
  ```
* **Lựa chọn 2 — `Marker` (Nhẹ, tốc độ nhanh trên CPU/GPU tầm trung):**
  ```bash
  pip install marker-pdf
  ```

---

## 4. Cài đặt Bộ Agent Skills Cốt lõi

Các skill sau giúp AI Agent tự động tuân thủ kỷ luật biên dịch, chống lỗi hình vẽ và đọc tài liệu chuẩn (tương thích `npx skills` / chuẩn `agentskills.io`):

```bash
# 1. Skill đọc tài liệu PDF/Ảnh chứa công thức toán (MinerU)
npx skills add opendatalab/MinerU --skill mineru

# 2. Skill vẽ TikZ kèm vòng lặp render PNG & tự soi lỗi đè nhãn
npx skills add Patrick-Healy/tikz-diagrams-skill

# 3. Skill biên dịch LaTeX đa engine & tự xuất ảnh preview 200 DPI
npx skills add ndpvt-web/latex-document-skill

# 4. Skill chuẩn hóa viết Toán & bắt buộc kiểm tra PDF thật
npx skills add amelieloher/math-paper-skills

# 5. Bộ Document Skills chuẩn (xử lý thêm Word/PDF/PPTX nếu cần)
npx skills add anthropics/skills
```

*(Tùy chọn mở rộng)* Nếu muốn dựng hình học tương tác bằng cú pháp GeoGebra rồi xuất sang TikZ/Asymptote:
```bash
# Tham khảo cấu trúc SKILL.md từ repo YZDame/GeoGebra-Studio
git clone https://github.com/YZDame/GeoGebra-Studio.git ./skills/geogebra-studio
```

---

## 5. Cấu trúc Thư mục Workspace Chuẩn theo Công đoạn (v2.3 — Chống lag & Dễ bảo trì)

AI Agent bắt buộc tách rõ file xuất của từng công đoạn vào 7 thư mục đánh số `00` → `06`, không để file rời lộn xộn ở gốc dự án:

```text
projects/<TEN_DU_AN>/
├── 00_dau_vao/                        # Đầu vào gốc & thông số môi trường (CĐ0–1)
│   ├── inputs/                        # File đề thi gốc & bản sao template LaTeX
│   ├── inputs_clean/                  # Ảnh đã tiền xử lý EXIF, deskew, khử bóng
│   ├── 00_env_status.md               # Báo cáo công cụ/engine 3D khả dụng (CĐ0)
│   └── 00_template_spec.md            # Thông số kỹ thuật & mã màu của mẫu LaTeX
├── 01_de_goc/                         # Bóc tách đề gốc (CĐ1)
│   └── 00_de_goc.md                   # Đề sạch (có 5 thẻ 3D/Oxyz, Sơ đồ cây, Thực tế...)
├── 02_loi_giai_va_kiem_chung/         # Lời giải, đáp án & kiểm chứng Python (CĐ2)
│   ├── 01_loigiai_chuan.md            # Tự luận + CASIO 580 (4 bước) + dữ liệu LCD
│   ├── 01_bang_dap_an.md              # Bảng đáp án nhanh + Ma trận phân tích đề
│   └── verify_*.py                    # Script Python kiểm chứng độc lập (SymPy/NumPy/SciPy)
├── 03_hinh_anh_assets/                # Toàn bộ tài nguyên hình ảnh & mã vẽ (CĐ3)
│   ├── 02_visual_manifest.md          # Bản đồ ánh xạ toàn bộ hình & trạng thái soi 8/8
│   ├── cropped/                       # Hình cắt sạch nền trắng từ đề gốc (300 DPI)
│   ├── illustrations/                 # Ảnh bối cảnh bài toán thực tế (Nano Banana 2)
│   ├── stickers/                      # Bộ 10 sticker linh vật RGBA tách nền trong suốt
│   ├── luadraw/                       # Mã nguồn hình 3D/Oxyz luadraw 3.8 (.tex)
│   ├── asy/                           # Mã nguồn Asymptote (.asy → PDF vector)
│   ├── casio/                         # (Tùy chọn Hybrid) Ảnh chụp màn hình CASIO thật
│   └── tikz/                          # Mã nguồn rời từng hình TikZ / Đồ thị / Sơ đồ cây
│       ├── *.tex                      # Mã nguồn từng hình TikZ/pgfplots
│       ├── scripts/                   # Script Python tọa độ hóa 3D (verify_3d.py) + render test
│       └── preview/                   # Ảnh PNG preview 300 DPI soi từng hình trước khi ghép
├── 04_xuat_ban_latex/                 # Mã nguồn LaTeX & file biên dịch (CĐ4)
│   ├── 03_main.tex                    # File tổng (công tắc \loigiaitrue / \loigiaifalse)
│   ├── sections/                      # Nội dung tách từng Phần (part_A..G, bang_dap_an.tex)
│   └── _luadraw/                      # Bộ đệm .tkz tự sinh khi chạy luadraw 3.8
├── 05_kiem_thu_qa/                    # Kiểm thử thị giác đa vòng (CĐ5)
│   ├── 04_qa_report.md                # Nhật ký kiểm thử 13 Tiêu chí Vàng
│   └── qa_pages/                      # Ảnh PNG 200 DPI từng vòng (vong_1, vong_2, vong_3...)
└── 06_pdf_thanh_pham/                 # 2 Ấn bản PDF xuất bản cuối cùng (sạch sẽ, dễ gửi)
    ├── De_Thi_Loi_Giai_Chi_Tiet.pdf   # Sản phẩm Lời giải chi tiết (\loigiaitrue)
    └── De_Thi_Trang.pdf               # Sản phẩm Đề thi trắng (\loigiaifalse)
```

> **Lưu ý biên dịch:** Chạy `lualatex` từ bên trong `04_xuat_ban_latex/`; mọi đường dẫn hình ảnh/sticker/`luadraw`/`TikZ` trỏ qua `../03_hinh_anh_assets/...` (còn `\input{sections/...}` giữ nguyên). Sau khi biên dịch 2 lượt đạt 0 lỗi, chuyển 2 PDF sạch vào `06_pdf_thanh_pham/` và dọn `*.aux`, `*.log`, `*.out`, `*.toc`, `_tmp_blank.*`.

---

## 6. Quy tắc Chọn Công cụ Vẽ Hình theo Trình biên dịch LaTeX

AI Agent đọc `00_template_spec.md` ở Công đoạn 1 để tự động chọn nhánh tối ưu nhất:

1. **Nếu mẫu LaTeX dùng `lualatex` (Khuyên dùng nhất):**
   * Hình học Không gian & Oxyz: Ưu tiên **`luadraw`** (tự xử lý mặt khuất, nét đứt, thiết diện, góc vuông 3D).
   * Hình học phẳng THCS–THPT: Dùng **`tkz-elements` + `tkz-euclide`**.
   * Sơ đồ cây Xác suất & Đồ thị: Dùng **`TikZ` + `pgfplots` + `tkz-tab`**.
2. **Nếu mẫu LaTeX bắt buộc dùng `xelatex` hoặc `pdflatex`:**
   * Hình học Không gian & Oxyz cơ bản: Dùng **Python tính tọa độ 3D + tối ưu góc chiếu** → xuất code **`TikZ` / `tikz-3dplot`**.
   * Khối tròn xoay / mặt cầu / thiết diện phức tạp: Dùng **`Asymptote`** (`solids.asy`) biên dịch ra PDF vector rồi nhúng bằng `\includegraphics`.

---

## 7. Script Kiểm tra Sức khỏe Môi trường (Chạy trước Công đoạn 1)

AI Agent chạy nhanh đoạn script sau để xác nhận 100% công cụ đã sẵn sàng trước khi bắt đầu xử lý đề:

```bash
#!/usr/bin/env bash
echo "=== KIỂM TRA MÔI TRƯỜNG AI AGENT ==="

for cmd in pdflatex xelatex lualatex latexmk asy pdftoppm pdfcrop python3; do
  if command -v "$cmd" >/dev/null 2>&1; then
    echo "[OK] $cmd: $(command -v "$cmd")"
  else
    echo "[THIẾU] $cmd"
  fi
done

echo "--- Kiểm tra gói Python ---"
python3 -c "
for pkg in ['sympy', 'numpy', 'scipy', 'PIL', 'fitz', 'cv2']:
    try:
        __import__(pkg)
        print(f'[OK] Python package: {pkg}')
    except ImportError:
        print(f'[THIẾU] Python package: {pkg}')
"

echo "--- Kiểm tra gói LaTeX lõi ---"
for tex_pkg in tikz.sty tcolorbox.sty tkz-tab.sty tkz-euclide.sty adjustbox.sty needspace.sty luadraw.sty; do
  if kpsewhich "$tex_pkg" >/dev/null 2>&1; then
    echo "[OK] LaTeX package: $tex_pkg"
  else
    echo "[CẢNH BÁO] Chưa thấy $tex_pkg (chạy tlmgr install nếu cần)"
  fi
done
```

### Quy chuẩn Render PNG phục vụ QA Thị giác (Công đoạn 3 & 5)
```bash
# Chuyển toàn bộ trang PDF sang PNG độ phân giải 200 DPI để Agent Vision soi lỗi
pdftoppm -png -r 200 06_pdf_thanh_pham/De_Thi_Loi_Giai_Chi_Tiet.pdf 05_kiem_thu_qa/qa_pages/vong_1/loigiai/page
pdftoppm -png -r 200 06_pdf_thanh_pham/De_Thi_Trang.pdf 05_kiem_thu_qa/qa_pages/vong_1/detrang/page
```

---

## 8. Quy tắc Bổ sung Bắt buộc (Cập nhật v2.1)

1. **Xử lý đề bài thiếu dữ kiện, chưa đầy đủ hoặc sai đề:**
   - Phải ghi chú rõ trong hộp cảnh báo: **sai/thiếu ở đâu**, **sai/thiếu như thế nào** (chỉ rõ biến chưa xác định, mâu thuẫn hoặc vô số nghiệm) và **cần bổ sung/sửa điều gì** để đề chuẩn xác.
   - Bắt buộc tạo **1 phiên bản đề mới đúng chuẩn logic** (`[PHIÊN BẢN ĐỀ ĐÃ CHUẨN HÓA]`, bám sát ý đồ & số liệu gốc) và **giải đầy đủ ngay bên dưới câu gốc** (giữ nguyên câu gốc để đối chiếu).
2. **Chuẩn vẽ Hình học không gian (3D / Oxyz):**
   - Mô tả và thể hiện rõ ràng cả trong `[HÌNH_3D_SPEC]`, chú thích hình (khi cần) lẫn mã nguồn vẽ: **nét liền** (`solid`, `0.85–1.0pt` — cạnh/đường nhìn thấy trực tiếp) và **nét đứt** (`dashed`, `0.60–0.70pt` — cạnh/đường khuất, đường cao khuất, đường chéo đáy khuất, nửa sau elip/mặt cầu, đoạn xuyên bên trong khối).
   - Tuân thủ đầy đủ quy tắc vẽ chuẩn SGK Việt Nam: tách đoạn tại giao điểm xuyên khối; góc nhìn chuẩn (`35°–45°`, co `0.45–0.65`, trục đứng `90°`; Oxyz `Ox` chéo xuống trái, `Oy` sang phải, `Oz` thẳng đứng lên); góc vuông 3D bằng **hình bình hành** (cấm ô vuông 2D phẳng); khối tròn xoay vẽ elip chuẩn tiếp tuyến đúng cực trị; mặt cắt tô `opacity=0.12–0.18`; nhãn né cạnh đệm nền trắng; vượt 4 ngưỡng Anti-Degeneracy & 8/8 lỗi chí mạng ở `300 DPI`.
   - Khi dùng `luadraw 3.8` trên TeX Live 2026: nạp `\usepackage[3d]{luadraw}`, dùng namespace `luadraw.graph3d` / `luadraw.pt3d.M`, không pha màu `!` trực tiếp trong `Dpoly`/`Dfacet`, tách file `.tex` rời khi nhúng qua `\input{...}`.
3. **Minh họa bài toán có yếu tố thực tế bằng `Nano Banana 2`:**
   - Với **mọi bài toán có yếu tố thực tế** (xác suất thực tế, vật lý, chuyển động, nhiệt độ, tài chính/lãi suất, xây dựng, tối ưu hóa đời sống, ...), ưu tiên dùng **`Nano Banana 2`** để vẽ ảnh minh họa bối cảnh sinh động (Lớp A, nền trắng `#FFFFFF`, **0 chữ/số/công thức rác**).
   - Vẫn **giữ nguyên ranh giới an toàn Toán học**: hình toán, đồ thị, BBT, sơ đồ cây xác suất, mô hình hóa toán (Lớp B) và màn hình LCD CASIO bắt buộc vẽ bằng vector (`luadraw`/`TikZ`/`pgfplots`/`asy`).
4. **Giải thích chi tiết mẹo bấm CASIO fx-580VNX:**
   - Cấm chỉ liệt kê chuỗi phím máy móc. Mọi mục `Cách 2: CASIO fx-580VNX` bắt buộc trình bày đủ 4 phần:
     1. **Phân tích từ đề bài → vì sao bấm được như vậy:** chỉ dấu hiệu nhận biết trong đề và giải thích **bản chất Toán học** vì sao thao tác/chức năng đó cho kết quả đúng.
     2. **Các bước thao tác cụ thể:** chế độ máy (`MENU`, `D`/`R`, `M`), từng phím `\ckey{...}` và lý do chọn giá trị thử / `Start–End–Step`.
     3. **Đọc & diễn giải màn hình LCD (`\casioPair`):** chỉ rõ mỗi con số trên màn hình tương ứng đại lượng nào của bài toán.
     4. **Cảnh báo bẫy bấm máy:** nhầm `D`/`R`, `Step` quá lớn sót cực trị, `SHIFT CALC` chỉ trả 1 nghiệm, sai số làm tròn.
5. **Quy tắc thiết kế trang bìa Hero thu gọn & linh hoạt chủ đề (Cập nhật v2.2):**
   - **Tỷ lệ nền xanh gọn gàng:** Phần Hero gradient phía trên chỉ chiếm khoảng **~28–32% chiều cao trang A4** (`left=-94mm`, `right=-80mm`), không tràn gần nửa trang (`142mm`), giúp phần trắng phía dưới chứa cân đối 3 thẻ KPI, Mục lục, dải hướng dẫn và chân trang.
   - **Đổi chủ đề hình minh họa linh hoạt qua `\magsetcovertheme{<tên>}`:** Tùy nội dung bộ tài liệu mà chọn đúng bộ họa tiết vector phong phú ở nửa phải Hero:
     - `hsa` (mặc định): tổ hợp đa phân môn (chóp 3D Oxyz + đồ thị/tích phân + cây xác suất mini + Venn + cung hình học + công thức mờ).
     - `geometry3d`: khối chóp, cầu/elip, thiết diện, hệ trục `Oxyz`, góc vuông 3D, nét liền–đứt rõ ràng.
     - `probability`: sơ đồ cây xác suất, đường cong phân phối chuẩn/biểu đồ cột, biểu đồ Venn, khung xúc xắc wireframe, ký hiệu `P(A|B)`.
     - `calculus`: đồ thị bậc ba/hàm mũ, miền tô tích phân, đường tiếp tuyến, tiệm cận, điểm cực trị, ký hiệu `∫`, `lim`, `f'(x)`.
     - `logic`: lưới ma phương/Latin, khối lập phương đẳng cự, mạng đồ thị/nút liên kết, dãy số/xoắn ốc tỷ lệ vàng.
   - Giữ nền chữ bên trái sạch và tương phản cao, các họa tiết phụ phân lớp opacity thấp–trung bình (`0.08–0.85`) cân đối thẩm mỹ.
6. **Quy tắc Cỡ chữ, Không ghi Phiên bản, "2 Lớp" trên PDF & Vị trí Ảnh Thực tế (Bổ sung mới):**
   - **Tăng cỡ chữ dễ đọc toàn bộ tài liệu:** phóng to các dòng chữ nhỏ trên trang bìa (4 thẻ quy chuẩn, nhãn phụ KPI, chip, badge, chân trang — hạn chế/tránh `\tiny`) và nâng cỡ chữ nội dung các trang sau (**`11pt`**, tăng cỡ chữ đề bài, phương án A/B/C/D, lời giải, bảng biểu, mẹo CASIO, hộp sticker, chú thích hình) để dễ đọc khi in A4 lẫn xem trên điện thoại.
   - **Không ghi phiên bản vào file xuất:** tuyệt đối không ghi các nhãn kỹ thuật như `Phiên bản V2`, `CHUẨN V2.1`, `V2.2`, `Editorial V2`, `Mẫu 11 Pro V2` vào trang bìa, header/footer hay tên file PDF xuất bản (`De_Thi_Loi_Giai_Chi_Tiet.pdf`, `De_Thi_Trang.pdf`, không gắn hậu tố `_v2`/`_v21`/`_v22`).
   - **Hiển thị `"2 Lớp: Tự luận + CASIO"` trên PDF cuối:** trên file PDF xuất bản **không** ghi `"3 Lớp"` hay `"Python"` (đổi thẻ KPI/chip/mô tả bìa sang **`2 Lớp` — Tự luận + CASIO fx-580VNX**). Tuy nhiên trong quy trình nội bộ (CĐ2), AI Agent **vẫn bắt buộc kiểm chứng bằng Python** (`Solver ↔ Python Code Verifier ↔ Critic`).
   - **Bố trí vị trí ảnh `Nano Banana 2` vs hình toán học:**
     - **Ảnh bối cảnh thực tế tạo bằng `Nano Banana 2` (Lớp A):** ưu tiên **đặt bên phải ngay cạnh câu hỏi** (bố cục 2 cột trong khung đề bài, nền trắng `#FFFFFF`, căn giữa dọc, luôn kèm `keepaspectratio`): **ảnh vuông/đứng** trái ~`61–64%` / phải ~`33–36%` (`height=4.5–5.0cm`); **ảnh ngang** trái ~`57–59%` / phải ~`38–40%` (`height=3.6–4.0cm`) để hình lớn, rõ nét và cân xứng với đoạn đề bài.
     - **Đồ thị, BBT, hình học không gian 3D / Oxyz, sơ đồ cây xác suất, mạch điện, bảng ma phương... (Lớp B):** tiếp tục **đặt bên dưới** đề bài hoặc lời giải (căn giữa rộng rãi).
7. **Quy tắc Hình gốc 3D nét đứt đúng chuẩn & Bước kiểm định riêng cho Hình học không gian / Oxyz:**
   - **Mọi cạnh/vùng bị khuất của hình gốc từ dữ kiện đề bài** (hình chóp, hình hộp, lăng trụ, tứ diện, nón, trụ, cầu...) **bắt buộc kẻ nét đứt (`dashed`, `0.60–0.70pt`)**, **TUYỆT ĐỐI KHÔNG kẻ nét liền** (ví dụ điển hình: hình chóp `S.ABCD` nhìn từ trước vào hai mặt `SAB`, `SBC` thì `SD`, `DA`, `DC` bị che khuất nên phải là nét đứt; các cạnh thiết diện nằm trên mặt khuất như `AN`, `MN` cũng phải đúng nét đứt). Không ỷ lại mặc định `luadraw` — phải tường minh hoặc kiểm tra che khuất theo đúng góc nhìn `(theta, phi)`.
   - **Bổ sung Bước kiểm định riêng (CĐ3.5 — Kiểm tra Hình học không gian / Oxyz):** sau khi xuất từng ảnh PNG `300 DPI` (và soát lại sau khi ghép lên PDF ở CĐ5), bắt buộc kiểm tra độc lập từng hình 3D/Oxyz theo 3 hạng mục:
     1. **Thấy – khuất từng cạnh (Edge-by-edge Visibility Audit):** lập danh sách rõ cạnh nhìn thấy (`solid`) và cạnh bị khuất (`dashed`) theo đúng mặt chắn phía trước — sai dù 1 cạnh là **FAIL** và phải sửa ngay.
     2. **Độ hợp lý & chính xác theo đề bài:** số đỉnh, vị trí trung điểm/tỷ số đoạn thẳng, quan hệ song song/vuông góc, chân đường cao, giao tuyến/thiết diện khép kín đúng mặt phẳng, hệ trục & tọa độ `Oxyz`.
     3. **Thẩm mỹ & nhãn:** góc vuông 3D đúng hình bình hành, mặt tô bán trong suốt không che nét đứt, nhãn thoáng không đè lên cạnh/giao điểm, tách đoạn xuyên khối chuẩn tại giao điểm.
     - Ghi trạng thái **`PASS/FAIL`** của từng hình vào `03_hinh_anh_assets/02_visual_manifest.md` và đối chiếu ở tiêu chí QA #3 trong `05_kiem_thu_qa/04_qa_report.md`.

8. **Tái tạo vector thay ảnh cắt mờ & Đồng bộ Bản Đề thi trắng với Bảng đáp án:**
   - **Ưu tiên tái tạo vector:** Mọi hình lưới ô, ma phương, bảng Latin, sơ đồ hình học, đồ thị, vùng tích phân cắt từ đề gốc (`cropped/*.png`) bắt buộc ưu tiên dựng lại bằng vector `TikZ`/`pgfplots`/`luadraw` cho sắc nét tuyệt đối khi in/zoom. Chỉ giữ ảnh cắt gốc khi là tranh vẽ phức tạp không vector hóa gọn.
   - **Đồng bộ `De_Thi_Trang.pdf` (`\loigiaifalse`):** Bản đề thi trắng vẫn sạch `100%` đáp án, lời giải, CASIO và hình giải, nhưng **bắt buộc hiển thị đồng bộ** với Bản Lời giải & `01_bang_dap_an.md`: (a) **nhãn mức độ (`NB/TH/VD/VDC`)** cạnh tiêu đề từng câu và (b) **dấu `*` + hộp lưu ý ngắn không lộ đáp án (`\flagdeloi`)** tại mọi câu đề gốc thiếu hoặc mâu thuẫn dữ kiện.

9. **Kiểm toán Toán học, CASIO thực chiến & Quét tự động `.tex` + PDF (`static_pdf_audit.py`):**
   - **Đối chiếu độc lập — không tin mù quáng bản vá hay lời giải mạng:** luôn kiểm tra chéo trực tiếp với **đề gốc**, **mã nguồn `.tex`**, và **script Python (`SymPy/NumPy/SciPy`)** (tránh đổi sai dữ kiện gốc như `21°B` sang `45°/60°`).
   - **5 bẫy Toán học bắt buộc kiểm tra:**
     1. **Bao hàm–loại trừ hình phẳng:** kiểm tra **vùng phủ $\ge 3$ lần ($A_3$)** bằng `dblquad` / Monte Carlo / tích phân 1D đối xứng — cấm áp công thức `∑S_i − S_bao` nếu chưa chứng minh `A_3 = 0`.
     2. **Hình thang / tứ giác lồi:** kiểm tra tham số giao điểm **2 cạnh bên** vs **2 đường chéo** ($s,t \in (0;1)$) để loại tứ giác tự cắt ("hình nơ").
     3. **Lượng từ & ĐKXĐ:** với nhánh $\forall y \in \mathbb{R}$, kiểm tra **ĐKXĐ đúng với mọi $y$** (tránh bẫy $\log(0)$ dù $\Delta'_y \le 0$).
     4. **Đủ trường hợp vị trí hình học:** khi đề cho tỉ số $V_1/V_2$ mà không nói rõ khối nào trên/dưới, bắt buộc giải đủ cả 2 trường hợp và đồng bộ bảng đáp án.
     5. **Chứng minh nghiệm duy nhất:** dùng ẩn phụ đối xứng / tính đơn điệu trong CT GDPT 2018 thay vì chỉ thử cặp nghiệm đẹp.
   - **CASIO fx-580VNX thực chiến:** trong `MENU 5 (VECTOR)`, tích có hướng nằm trong **`VctAns` (`OPTN ↓ 1`)**, **CẤM** gọi `Ans` vô hướng; hồi quy tuyến tính dùng **`MENU 6 → 2`** kèm `[=]`, `STO A`, `STO B` và công thức tính lại; tọa độ vectơ dùng dấu `;`.
   - **Chạy bắt buộc `static_pdf_audit.py --project <TEN_DU_AN>` trước khi chốt:**
     - Quét ký tự **`%` chưa thoát** trong văn bản (bắt buộc `100\%`, cấm `100%` trần làm nuốt chữ cuối dòng).
     - Kiểm cân bằng `\ifloigiai / \fi`, ngoặc `{}` và môi trường.
     - **Đếm trực tiếp Ma trận `NB/TH/VD/VDC` từ `\begin{baitap}[...]`** (cấm đếm tay!), khớp 100% danh sách câu `*`, số hình thực tế, số hộp `\boxcasio` và số mẫu sticker thực dùng (**cấm phóng đại trên bìa**).
     - Quét rò rỉ `De_Thi_Trang.pdf` (loại trừ chân trang `TRANG X/Y`), gồm cả chữ/công thức bên trong hình TikZ đề bài.
     - Phát hiện trang đuôi thưa (`<45%` chiều cao) để gom dòng lẻ; thẻ KPI bìa dùng chiều cao **`28–29mm`** khi nhãn phụ xuống 2 dòng để không cắt viền dưới.

10. **Mở rộng Quy tắc Vẽ Hình học không gian 3D / Oxyz & Sơ đồ cây:**
    - **Chân đường vuông góc nằm ngoài mặt đa giác:** bắt buộc kiểm **tọa độ trọng tâm (barycentric)** của chân $H$ trong tam giác mặt (vd $\triangle SCD$). Nếu có tọa độ âm, **cấm để $H$ lơ lửng giữa không trung** — phải vẽ **phần mở rộng mặt phẳng** bán trong suốt viền nét đứt kèm đoạn gióng chứa $H$, hoặc đổi sang đường vuông góc nằm bên trong tam giác ($O \to E$, $M \to H_M$). **Mọi điểm phụ vẽ trên hình (`K, E, H`) phải được định nghĩa trong lời giải chữ** (cấm điểm "ma").
    - **Kiểm khoảng cách chiếu 2D thật (`dist_2d`):** đảm bảo điểm cực trị/giao điểm (vd $N$) không chiếu đè lên cạnh đối diện ($AC$); nếu `< 0.25` đơn vị hình chiếu phải xoay `viewdir`.
    - **Đủ góc vuông đáy & vectơ trên trục khuất:** kiểm đủ các góc vuông cơ bản của đáy (vd `∠BAD`), góc vuông tại tâm khuất dùng `dashed`. Khi vẽ vectơ dọc đoạn khuất (`SO`), giữ `SO` nét đứt mờ và tách lệch mũi tên đỏ kèm chú thích vẽ minh họa tỉ lệ.
    - **Đồng bộ 100% chú thích & đánh số `HÌNH X.Y`:** cấm ghi `"đường tròn tiếp xúc"` khi chỉ có điểm tiếp xúc, `"chấm đỏ AN"` khi thực tế là `"đoạn nét đứt đỏ AN"`, `"phần tô chéo"` khi tô màu đặc, `"chuyển dê"` khi đề không nhắc dê; mọi hình trong tài liệu đều đánh số `HÌNH X.Y` rõ ràng.
    - **Sơ đồ cây TikZ không cắt mũi tên & đúng màu:** bỏ `fill=white` ở `plbl` (`fill=none`, `sloped, above/below=3pt`) để không đứt mũi tên ở `300 DPI`; kiểm từng màu bi (`Đen ≠ Xanh`, dùng xám/đen thay xanh lam) và đồng bộ ký hiệu biến cố (`T_1, T_2, R_1, R_2, E, T\cap D`) giữa chữ và cây.

11. **Quy tắc Tạo lại Minh họa Đề thi (Soi pixel 2×–6×, Lai ghép 2.5D & Kiểm đếm vật thể):**
    - **Soi pixel cận cảnh 2×–6× (`forensic crop`)** trước khi vẽ lại mọi hình có đường cắt nhau, cầu vượt, đường ống hoặc mũi tên: xác định tường minh nét nào **ở trước** (viền liền liên tục) và nét nào **ở sau** (viền dừng + bóng đổ), phát hiện lỗi AI đè mũi tên xuyên thành ống hoặc đâm đầu nhau.
    - **Mô hình lai ghép 2.5D khi AI hay sai topo:** chỉ dùng `Nano Banana 2` cho nhân vật/đạo cụ/bối cảnh thẩm mỹ. Mọi mạng đường giao/cầu vượt/mũi tên có chiều **bắt buộc dựng bằng TikZ phân lớp tuyệt đối** (`bg → back → back-arrows → halo/shadow → front-bridge → front-arrows → badges → props`): tách nền `RGBA` nhân vật + đạo cụ bằng exterior flood-fill (giữ nguyên lông/màu trắng) ghép lên khung TikZ. **Đường nối 2 chiều bắt buộc tách 2 làn 1 chiều song song có vách ngăn** — cấm mũi tên đâm đầu nhau. Xóa ngay file hình cũ mâu thuẫn topo sau khi chuyển đổi.
    - **Kiểm đếm đúng số lượng vật thể theo đề:** đề nói *"5 người thử"* thì ảnh bắt buộc có **đúng 5 ly** (khi AI gặp `HTTP 503`/`429`, mở rộng/ghép liền mạch bằng Python cùng nét gốc hoặc dựng vector flat-editorial tương đương).
    - **Cấm rò rỉ đáp án bên trong file hình đề dùng chung:** mọi dòng công thức tổng quát (`3n+1`, `2n²`) hoặc kết quả chỉ được nằm trong `\ifloigiai`, cấm nhúng cứng vào file TikZ dùng cho cả `De_Thi_Trang.pdf`.

12. **Phân tầng 4 Nhóm Đề bài gốc & Quy trình Hậu kiểm 4 Agent song song:**
    - **Nhóm A (`*` — Thiếu/mâu thuẫn/lỗi AI hình gốc):** giữ nguyên câu gốc + `\boxcanhbao` (chỉ rõ cả lỗi từng lời giải trôi nổi trên mạng nếu có) + `[PHIÊN BẢN ĐỀ ĐÃ CHUẨN HÓA]` + lời giải Python; đồng bộ `\flagdeloi` ở đề trắng.
    - **Nhóm B (Diễn đạt mơ hồ / lệch lượng từ / lệch tên / dữ kiện nhiễu):** ghi chú rõ 2 cách hiểu & giả thiết ngầm (vd `∃y` vs `∀y`, `đồng khả năng`, `không hoàn lại`, `d=0`, dữ kiện thừa).
    - **Nhóm C (Câu trùng nội bộ / lặp đề cũ):** ghi rõ cặp trùng và **vẫn viết lời giải tự thân đầy đủ 3–5 dòng** cho câu lặp từ đề trước (cấm chỉ ghi *"Lặp từ đề cũ"*).
    - **Nhóm D (Lệch chuyên đề):** giữ nguyên mã câu khớp đề gốc, gắn thẻ thể loại đúng thực chất bên cạnh tiêu đề (vd `[Số học]`).
    - **Đề lớn (`≥ 40` câu) / hậu kiểm cuối:** tách 4 góc độc lập chạy song song (*Pixel Forensic* · *Math/Static-Scan Python* · *3D `luadraw` CĐ3.5* · *2D TikZ/cây/ảnh minh họa*), sau đó mới giao builder sửa theo phân vùng file không đè nhau.

13. **Cẩm nang Chuyên sâu Hình học Không gian & Oxyz (Khối cầu, Ray-casting & Quét `viewdir`):**
    - **Quy tắc tuyệt đối Nét đứt / Nét liền cho Khối cầu & Mặt phẳng song song:**
      1. **Mọi đoạn nằm bên trong khối cầu đục bắt buộc vẽ `dashed`** — gồm trục Bắc–Nam (`BN`), các bán kính nội cầu (`OM, HM, OE, B*N`), đường kính tiếp xúc (`HK`), dây cung và đoạn xuyên nội cầu (`B*A, AK, KE_KC, B*E_BC`), **kể cả đoạn vuông góc cực trị màu đỏ**! Chỉ vẽ `solid` cho đường bao mặt cầu, nửa trước đường tròn lớn/xích đạo/vĩ tuyến, phần trục nhô ngoài và phần đoạn thẳng **nhô ra ngoài mặt cầu** (`E_KC→C`, `E_BC→C`).
      2. **Đánh dấu điểm xuyên bề mặt / đổi nét:** tại giao điểm đường thẳng xuyên mặt cầu (`E_BC`, `E_KC`) hoặc xuyên mặt phẳng cắt (`K = AC ∩ (P)`), đặt **chấm rỗng (`fill=white`)** hoặc chấm phân biệt để người đọc thấy rõ *tại sao* nét chuyển từ `dashed ↔ solid`.
      3. **Ray-casting tia–cầu trong Lua (bài mặt cầu tiếp xúc 2 mặt phẳng song song `(P), (Q)`):** với mỗi cạnh của mặt phẳng đáy `(P)`, kiểm tra `b = dot(P, cam)`, `c = |P|² - R²`, `disc = b² - c > 0` và `-b + √disc > 0` để **tự động cắt tách** đoạn bị cầu `(S)` che sang `dashed` và đoạn lộ ngoài cầu giữ `solid`. Nâng góc nhìn **`phi = 78°–82°`** để mặt phẳng trên `(Q)` nằm phẳng gọn trên đỉnh `K`, không cắt chéo thân cầu.
    - **Giao thức Quét chọn `viewdir` tối ưu bằng Python (cấm dùng góc cố định cứng nhắc):** quét `th ∈ [0°,360°), ph ∈ [52°,82°]` chấm điểm theo 4 tiêu chí cứng:
      1. **Tách các cột dọc / trục nội khối:** lăng trụ đều (`BB'` xa `GG'`, vd `F.1`: `{306,56}` thay `{332,66}`), mở rộng đáy trên để đường chéo phụ (`B'M`) hiện rõ góc xiên.
      2. **Tách đỉnh phụ khỏi cạnh khung:** tối đa hóa `min dist_2d(v_phụ, edge_khung)` (vd hình hộp `ABCD.MNPQ` `F.2`: `{310,60}` tăng `0.39 → 0.73`).
      3. **Bảo toàn quan hệ trong/ngoài 3D:** nếu điểm nằm **ngoài** mặt cầu/đa diện (vd `B*C = 3√3 > √6`), bắt buộc chọn `viewdir` sao cho hình chiếu **nằm hẳn ra ngoài đường bao** (`|C_2d| ≥ 1.18R`, vd `C.1`: `{295,66}` → `1.88R`).
      4. **Mở rộng mặt cắt & tứ diện con:** tránh góc quá phẳng hoặc dẹt (`0.28 ≤ |cam·n_P| ≤ 0.65`, vd tứ diện `AICD` `F.3`: `{245,70}` đưa trọng tâm `I` vào vùng thoáng giữa khối).
    - **Chi tiết thẩm mỹ giúp hình dễ đọc tuyệt đối trên PDF thật:**
      - Chừa **đệm `window` ít nhất `0.8–1.0` đơn vị** cho các nhãn công thức dài gần biên (`(P) ⊥ AC`, `d_max = √6`, `r = R cos 21°`) — tuyệt đối không để chữ bị cắt mép!
      - Khi nhãn nằm ở vùng dày nét, **kéo nhãn ra vùng trời trống** và nối bằng **1 đường gióng `dotted` mảnh** cùng màu (vd `r = R cos 21°` ở `B.1`, `d_max = √6` ở `C.1`, `\vec{u} = 7\overrightarrow{SO}` ở `C.2`).
      - Ghi tường minh `viewdir` + danh sách `SOLID / DASHED` ở phần comment đầu mỗi file `cau_*.tex` và **luôn soi mắt trực tiếp trên trang PDF thật** (không chỉ ảnh standalone).
