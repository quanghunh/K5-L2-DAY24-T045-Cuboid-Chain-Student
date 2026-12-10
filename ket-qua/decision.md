# Phiếu Quyết Định Nghiệm Thu QC 5 · Nhóm T045

## 1. Thông tin lô đã khóa

| Trường | Giá trị |
| --- | --- |
| **Mã lô và nhóm** | `LOT-DAY24-T045-v1` · Nhóm `T045` (Lớp `K5-L2`) |
| **Task/job và nguồn manifest** | 5 phần việc `L1–L5` (30 frame, 6 frame/phần việc) theo `ket-qua/schedule_r2.csv` và `ket-qua/session.md` (SHA256 danh sách frame: `65a26b86797bfd84f335d4758bc0398914aea30301f00a8cb731ccbeba5900dd`) |
| **Mốc commit & mã băm bộ snapshot v1** | Commit `1b839c4` · Bộ 5 tệp `r2_L1_K2.csv` … `r2_L5_K2.csv` (455 cuboid ≤ 50 m) · SHA256 rút gọn: `047ecc8247b76aab` |
| **Phiên bản guideline** | `guideline_v1.md` (áp dụng chuẩn định lượng 5 Rule ID `R-T045-01`…`R-T045-05` và Bảng 4.3 ±15%) |
| **Người ký và thời điểm** | `L5` (Phụ trách Nghiệm thu QC 5) · `2026-12-10 22:52 (UTC+7)` |
| **Tổng số frame trong lô** | `30` frame (`L1–L5`, mỗi phần việc 6 frame) |
| **Đã đối chiếu đúng phiên bản và phạm vi?** | **Đã đối chiếu** (`yes`) — 455/455 hộp nằm trong bán kính ngang ≤ 50 m |

---

## 2. Kết quả lấy mẫu cuboid (`ket-qua/qc5.csv`)

- **Phương pháp lấy mẫu:** Bốc ngẫu nhiên phân tầng có seed cố định (`seed = 24045`) từ bộ 5 snapshot v1 (`r2_L1..5_K2.csv`, tổng 455 cuboid ≤ 50 m), bảo đảm hạn ngạch 12 cuboid mỗi phần việc, phủ lớp `Truck`/`Bus`, dải khoảng cách `30–50 m` và các frame bẫy có lịch sử lỗi vòng 1 (`s01f30`, `s01f56`, `s02f10`, `s03f06`, `s04f18`, `s05f37`). Các ca có độ lệch đáy lớn (`|dz| > 0,50 m`) đã được kiểm trực tiếp bằng đồ thị BEV + mặt cắt Side trên point cloud LiDAR thực tế.
- **Phân bổ theo phần việc:** `L1 = 12`, `L2 = 12`, `L3 = 12`, `L4 = 12`, `L5 = 12` (tổng **60 cuboid duy nhất**, phần việc ít nhất = **12 ≥ 10**).
- **Phân bổ theo lớp:** `Car = 44`, `Bus = 5`, `Cyclist = 5`, `Truck = 3`, `Pedestrian = 3` (**8 Truck/Bus**, đủ 5/5 lớp).
- **Độ phủ khoảng cách & frame bẫy:** **26/60** cuboid trong dải `30–50 m` (43,3%); **23/60** cuboid thuộc frame bẫy (`≥ 6`).

| Chỉ tiêu mẫu cuboid (nhập `docs/qc5.html`) | Giá trị | Yêu cầu / Ghi chú |
| --- | ---: | --- |
| Số cuboid duy nhất đã kiểm (`boxes`) | **60** | Đạt (`≥ 60`) |
| Lỗi nặng (`severeBoxes`) | **0** | Đạt (`0`) |
| Lỗi chính (`majorBoxes`) | **4** | **6,67%** (`4/60`, khoảng tin cậy Wilson 95%: **2,6–16,0%**) — **VƯỢT ngưỡng 5%** |
| Lỗi nhẹ (`minorBoxes`) | **0** | — |
| Cuboid chờ phân xử (`pendingBoxes`) | **0** | Đã phân xử xong toàn bộ trên view Side |
| Phần việc ít mẫu nhất (`minPart`) | **12** | Đạt (`≥ 10`) |
| Cuboid trong frame bẫy (`traps`) | **23** | Đạt (`≥ 6`) |
| Phủ Truck/Bus và dải 30–50 m (`coverage`) | **Đủ** (`yes`) | 8 Truck/Bus, 26 hộp 30–50 m |

### Danh sách 4 lỗi chính đã xác minh (và 1 ca phân xử đạt) trong mẫu 60 cuboid

| QC ID | Phần việc | Frame | Box ID | Lớp | Khoảng cách | Kết luận | Mã lỗi / Mức | Rule ID | Bằng chứng định lượng & kiểm mặt cắt Side |
| --- | --- | --- | --- | --- | ---: | --- | --- | --- | --- |
| `QC-01` | L1 | `s01f15` | `#7549` | Truck | 28,25 m | **Sai** | `E3` · chính | `R-T045-01/Bang4.3` | `W = 3,03 m > 2,99 m` (vượt khoảng Bảng 4.3 ±15%: `[1,275; 2,99]`); 466 điểm |
| `QC-11` | L1 | `s01f56` | `#7524` | Car | 34,48 m | **Sai** | `E4` · chính | `R-T045-05` | `Car` có `H = 2,13 m > 2,10 m` (`L = 4,82 m, W = 2,31 m`), vi phạm ranh giới `Car/Truck`; 136 điểm |
| `QC-16` | L2 | `s02f10` | `#2809` | Car | 29,07 m | **Sai** | `E2` · chính | `R-T045-04` | Kiểm view Side: xe trên mặt đường phẳng (`-1,75` đến `-1,89 m`, khớp xe cùng làn `#2807/#2810`), đáy hộp `-1,23 m` lơ lửng `+0,52` đến `+0,66 m > 0,30 m`; 40 điểm |
| `QC-20` | L2 | `s02f30` | `#2845` | Car | 42,47 m | **Sai** | `E2` · chính | `R-T045-04` | Kiểm view Side: xe giữa làn đường 42,47 m (mặt đường `-2,07 m`), đáy hộp `-1,56 m` lơ lửng `+0,52 m > 0,30 m`; 11 điểm |
| `QC-12` | L1 | `s01f56` | `#7544` | Pedestrian | 33,22 m | **Đạt** *(đã phân xử)* | — | `R-T045-04` | Kiểm view Side: người đứng trên **vỉa hè cao** `z ≈ -1,45 m`, đáy hộp `-1,69 m` lệch `0,24 m ≤ 0,30 m`; `R_DAY` báo nhầm do lấy điểm lòng đường thấp `-2,36 m` (khớp `DX-04`) |

---

## 3. Kết quả quét frame tìm vật bỏ sót E5 (`ket-qua/qc5-frames.csv`)

- **Kế hoạch quét:** Chọn **10 frame** (2 frame/phần việc `L1–L5`: gồm 1 frame ít hộp nhất và 1 frame bẫy có lịch sử lỗi vòng 1): `s01f35`, `s01f56`, `s02f50`, `s02f10`, `s03f32`, `s03f06`, `s04f55`, `s04f18`, `s05f10`, `s05f37`.

| Chỉ tiêu quét frame (nhập `docs/qc5.html`) | Giá trị | Yêu cầu / Ghi chú |
| --- | ---: | --- |
| Số frame trong danh sách quét (`planned`) | **10** | Đạt (`≥ 1` mỗi phần việc) |
| Số frame đã quét (`scanned`) | **10** | Đạt (`10/10`) |
| Số frame có E5 đã xác minh (`e5Frames`) | **0** | `0/10` frame |
| Phát hiện E5 nặng ≤ 30 m (`severeE5`) | **0** | Đạt (`0`) |
| Phát hiện E5 chính > 30–50 m (`majorE5`) | **0** | — |
| Phát hiện chờ phân xử (`pendingE5`) | **0** | — |
| Có ≥ 1 frame mỗi phần việc (`frameCoverage`) | **Có** (`yes`) | 2 frame/phần việc |
| Hai CSV khớp phạm vi, không trùng (`logs`) | **Có** (`yes`) | Khớp 100% bộ v1 |

---

## 4. Quyết định lô & Căn cứ (khớp 100% `docs/qc5.html`)

> **QUYẾT ĐỊNH: `REWORK` (TRẢ LẠI SỬA VÀ KIỂM LẠI)**
>
> **Kết quả từ công thức `docs/qc5.html`:** `Rework · Tỷ lệ lỗi chính trong mẫu cuboid vượt 5%. Lỗi chính trong mẫu: 4/60 (6,67%) (khoảng tin cậy 95%: 2,6–16,0%). Frame có E5 xác minh: 0/10 frame đã quét.`

### Giải trình theo thứ tự luật quyết định (mục 8.5)
1. **Phạm vi & phiên bản:** Đã khóa bộ v1 (`1b839c4`, SHA256 `047ecc8247b76aab`), toàn bộ 60/60 cuboid mẫu và 10/10 frame quét đều thuộc phạm vi ≤ 50 m.
2. **Lỗi nặng:** `0` lỗi nặng trong mẫu cuboid và `0` E5 nặng trong 10 frame quét.
3. **Hạn ngạch mẫu:** Đủ 60 cuboid (`minPart = 12 ≥ 10`, `traps = 23 ≥ 6`, đủ 8 Truck/Bus & 26 hộp 30–50 m), `0` ca chờ phân xử.
4. **Ngưỡng tỷ lệ lỗi chính (`> 5%`):** Tỷ lệ lỗi chính đã xác minh là **`4/60 = 6,67%`** (vượt ngưỡng tối đa `3/60 = 5,00%`; khoảng tin cậy Wilson 95%: `2,6–16,0%`) → theo luật quyết định `20 * majorBoxes > boxes` (`80 > 60`), lô **bắt buộc `Rework`**.

### Kế hoạch sửa lỗi (Rework) có định lượng
1. **Phần việc `L1` (tâm điểm lỗi E3/E4):** Sửa toàn bộ **5 hộp E3** (`#7549`, `#7550`, `#7416`, `#7423`, `#7489`), **2 hộp E4** (`#7423`, `#7524`) và kiểm tra trực tiếp trên camera **2 hộp ít điểm** (`#7518` 0 điểm, `#7351` 2 điểm).
2. **Phần việc `L2` (lỗi đáy E2):** Hạ nguyên khung hộp chạm mặt đường ở view Side cho các hộp lơ lửng/chìm nặng đã xác minh (`#2809` `+0,66 m`, `#2845` `+0,52 m`, và soát lại `#2787` `-0,83 m`, `#2835` `+0,45 m`).
3. **Kiểm tra lại (Re-QC):** Sau khi sửa, chạy cổng QC `ket-qua/checks.py` bảo đảm `0` cờ `R_SIZE` và `0` cờ `R_CLASS_CAR_TRUCK` chưa giải thích, rồi lấy lại mẫu QC 5 mới với `seed` mới trước khi ký `Release`.
