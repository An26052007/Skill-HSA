# Bảng Ánh xạ Hình ảnh & Kiểm định 3D/Oxyz (CĐ3.5) — HSA601 (`02_visual_manifest.md`)

> **Tổng cộng:** **25 hình** gồm **11 hình 3D/Oxyz (`luadraw 3.8`)**, **8 hình vector 2D (`TikZ`/`pgfplots`/Sơ đồ cây)**, **6 ảnh bối cảnh thực tế (`Nano Banana 2`)**, kèm **2 ảnh gốc cắt sạch** (`cau_A02_goc.png`, `cau_A03_goc.png`) và **10 sticker `RGBA` tách nền**. **0 ảnh AI sinh hình Toán/CASIO.**

## 1. Bảng ánh xạ toàn bộ tài nguyên hình

| Câu | File tài nguyên | Loại | Vị trí | Kiểm định |
| :-: | :--- | :--- | :--- | :---: |
| **A2** | `03_hinh_anh_assets/cropped/cau_A02_goc.png` | Ảnh gốc cắt sạch | Trong đề (Đề + LG) | **PASS** |
| **A2** | `03_hinh_anh_assets/tikz/cau_A02_magic.tex` | TikZ bảng ma phương 3×3 | Dưới lời giải | **PASS** |
| **A3** | `03_hinh_anh_assets/cropped/cau_A03_goc.png` | Ảnh gốc cắt sạch | Trong đề (Đề + LG) | **PASS** |
| **A3** | `03_hinh_anh_assets/tikz/cau_A03_latin.tex` | TikZ bảng Latin 5×5 | Dưới lời giải | **PASS** |
| **B1** | `03_hinh_anh_assets/illustrations/ill_B01_tea.png` | `Nano Banana 2` bối cảnh | **Bên phải câu hỏi** (Đề + LG) | **PASS** |
| **B1** | `03_hinh_anh_assets/tikz/cau_B01_cooling.tex` | `pgfplots` hàm mũ nguội | Dưới lời giải | **PASS** |
| **B3** | `03_hinh_anh_assets/illustrations/ill_B03_pipe.png` | `Nano Banana 2` bối cảnh | **Bên phải câu hỏi** (Đề + LG) | **PASS** |
| **B3** | `03_hinh_anh_assets/tikz/cau_B03_pipe.tex` | TikZ mô hình ống chữ L | Dưới lời giải | **PASS** |
| **B6** | `03_hinh_anh_assets/tikz/cau_B06_extremes.tex` | `pgfplots` $f(|x|)$ 5 cực trị | Dưới lời giải | **PASS** |
| **D1** | `03_hinh_anh_assets/illustrations/ill_D01_circuit.png` | `Nano Banana 2` bối cảnh | **Bên phải câu hỏi** (Đề + LG) | **PASS** |
| **D1** | `03_hinh_anh_assets/tikz/cau_D01_circuit.tex` | TikZ mạch điện $(A\text{ nt }B)\parallel C$ | Dưới lời giải | **PASS** |
| **D2** | `03_hinh_anh_assets/illustrations/ill_D02_tickets.png` | `Nano Banana 2` bối cảnh | **Bên phải câu hỏi** (Đề + LG) | **PASS** |
| **D4** | `03_hinh_anh_assets/illustrations/ill_D04_twins.png` | `Nano Banana 2` bối cảnh | **Bên phải câu hỏi** (Đề + LG) | **PASS** |
| **D4** | `03_hinh_anh_assets/tikz/cau_D04_tree.tex` | TikZ sơ đồ cây Bayes (tổng=1) | Dưới lời giải | **PASS** |
| **D11** | `03_hinh_anh_assets/illustrations/ill_D11_home.png` | `Nano Banana 2` bối cảnh | **Bên phải câu hỏi** (Đề + LG) | **PASS** |
| **D11** | `03_hinh_anh_assets/tikz/cau_D11_tree.tex` | TikZ sơ đồ cây TV/MT (tổng=1) | Dưới lời giải | **PASS** |
| **All** | `03_hinh_anh_assets/stickers/sticker_*.png` (10 file) | Sticker linh vật `RGBA` | Bìa + Box | **10/10 PASS** |

## 2. Kiểm định CĐ3.5 bắt buộc cho 11 hình 3D / Oxyz (`audit_3d_visibility.py` + soi mắt thật)

*Đã bỏ `Dpoly(..., twoside=true)` mặc định (nguyên nhân vẽ nhầm cạnh khuất thành nét liền); toàn bộ 11 hình được tính pháp tuyến mặt chắn theo `viewdir` và tách tường minh `solid` (`0.92pt`) / `dashed` (`0.65pt`).*

| Hình | Mặt chắn trước (`FRONT`) | Cạnh / đoạn **NÉT LIỀN** (`SOLID`) | Cạnh / đoạn **NÉT ĐỨT** (`DASHED`) | CĐ3.5 |
| :-: | :--- | :--- | :--- | :---: |
| **C1** | `ABC` | `AB, BC, CA` + tia trục ngoài `A, B, C` | `OA, OB, OC`, `OK`, hai cung `60°` *(chấm `AK, BK`)* | **PASS** |
| **C2** | `(P)` nhìn nghiêng | Viền `(P)`, `GM`, vectơ `n` | `GM'`, `MM'` | **PASS** |
| **C4** | Không gian mở `Oxyz` | Hệ trục `Oxyz`, `Δ`, `d`, vectơ `u_d` | `d' ∥ d` *(chấm gióng tọa độ `A`)* | **PASS** |
| **C7** | `ABC` | `AB, BC, CA`, 3 đường cao trên `(ABC)`, tia ngoài `A, B, C` | `OA, OB, OC`, `OM`, góc vuông tại `O` | **PASS** |
| **F1** | `ABS, BCS` | `SA, SB, SC, AB, BC`, `BM` | `SD, AD, CD`, `MN, AN` | **PASS** |
| **F2** | `BCS, CDS` | `SB, SC, SD, BC, CD`, `SE, EC` | `SA, AB, AD`, `AC, AE` | **PASS** |
| **F3** | `A'B'C'D', ABB'A', BCC'B'` | `AA', AB, A'B', A'D', BB', BC, B'C', CC', C'D'`, `AB', B'D'` | `AD, CD, DD'`, `AD'` | **PASS** |
| **F4** | `BCS, CDS` | `SB, SD, SC, BC, CD`, `MN, NP` | `SA, AB, AD`, `AM, AP` *(chấm `AN`)* | **PASS** |
| **F5** | `BCS, CDS` | `SB, SD, SC, BC, CD`, `MN, NP` | `SA, AB, AD`, `AM, AP`, `AC, BD`, `OA, OM, ON, OP` | **PASS** |
| **F6** | `ABS, DAS` | `SA, SB, SD, AB, AD`, `SH` | `SC, CD, BC`, `AC`, cung `30°` | **PASS** |
| **F7** | `ABD, CAD` | `AB, AC, AD, BD, CD` | `BC` + cả 6 cạnh tứ diện trong `MNPQ` | **PASS** |

**Kết quả kiểm định CĐ3.5:** **11 / 11 PASS** (khớp 100% giữa mã vẽ, ảnh preview `300 DPI`, ảnh trang PDF thật và chú thích hình).
