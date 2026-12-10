# Báo cáo Đánh giá Bản nhãn v1 & Đối chiếu Chuẩn · Nhóm T045 · Day 24

- **Ngày lập:** `2026-12-10` (UTC+7)
- **Người phụ trách:** `L5` (Nghiệm thu QC 5 & Báo cáo đánh giá v1)
- **Bộ nhãn v1 đã khóa:** Tập 5 snapshot `r2_L1_K2.csv` … `r2_L5_K2.csv` (commit `1b839c4`, SHA256 rút gọn `047ecc8247b76aab`, tổng **455 cuboid ≤ 50 m** trên 30 frame).
- **Cơ sở đo lường:** Tệp Gold ẩn của Coach không lưu trong máy học viên và không được đưa vào fork Public (theo `SUBMISSION.md`). Báo cáo dưới đây tổng hợp đầy đủ **kết quả tự đánh giá định lượng nội bộ** trên toàn bộ 455 cuboid v1 (đối chiếu 6 luật `ket-qua/checks.py` với LiDAR `Data-VF`, mẫu kiểm mặt cắt Side 60 cuboid của QC 5, và chuỗi chuyển tiếp `r0 → r1 → r2` qua `scripts/prelabel.py cost`). Khi Coach chấm trên tệp Gold ẩn, kết quả chính thức sẽ dùng đúng bộ snapshot v1 đã khóa này.

---

## 1. Thống kê theo lớp & Độ sạch hình học trên toàn lô v1 (455 cuboid ≤ 50 m)

### 1.1. Phân bổ theo lớp: Pre-label (`r0`) → Bản khóa (`v1`) và tỷ lệ đạt 6 luật tự động

| Lớp | Pre-label `r0` (≤ 50 m) | Bản khóa `v1` (≤ 50 m) | Đạt cả 6 luật `checks.py` | Tỷ lệ sạch 6 luật | Cờ còn lại (`R_SIZE` / `R_CLASS` / `R_PTS` / `R_DAY` / `R_AXIS`) |
| --- | ---: | ---: | ---: | ---: | --- |
| Car | 548 | 350 | 318 | 90,9% | `2 / 2 / 2 / 24 / 6` |
| Cyclist | 200 | 72 | 67 | 93,1% | `1 / 0 / 0 / 4 / 0` |
| Pedestrian | 50 | 19 | 17 | 89,5% | `0 / 0 / 0 / 2 / 0` |
| Truck | 0 | 7 | 5 | 71,4% | `2 / 0 / 0 / 2 / 1` |
| Bus | 0 | 7 | 7 | 100,0% | `0 / 0 / 0 / 0 / 0` |
| **Tổng toàn lô** | **798** | **455** | **414** | **91,0%** | **`5 / 2 / 2 / 32 / 7` (tổng 48 cờ trên 41 hộp)** |

### 1.2. Chỉ số hình học & chất lượng tổng hợp đo trên bộ v1 (tự kiểm trước Gold ẩn)

| Chỉ tiêu đánh giá | Ngưỡng mục tiêu Rubric | Giá trị đo thực tế trên v1 | Đánh giá & Nguồn đo |
| --- | --- | --- | --- |
| Tỷ lệ hộp đạt mẫu QC 5 (60 hộp) | Lỗi chính `≤ 5%`, lỗi nặng `= 0` | **56/60 đạt (93,33%)** · 4 lỗi chính (`6,67%`) · 0 lỗi nặng | Vượt ngưỡng lỗi chính `> 5%` → quyết định **`Rework`** (`qc5.csv`) |
| Hướng đầu ngược `> 90°` (E1 nặng) | `0` ca | **0 ca xác minh** trong 60 mẫu QC 5 (còn `7` cờ `R_AXIS` lệch trục PCA cần kiểm camera) | Đã sửa 3 ca E1 nặng ở `L1 s01f56` từ vòng 1 |
| Độ lệch đáy trung bình `|dz|` | `≤ 0,20 m` | **`0,103 m`** (trung vị `0,055 m`, `n = 423` hộp có nền LiDAR) | Trung bình đạt ngưỡng, nhưng còn các ca lơ lửng cục bộ `> 0,50 m` (`#2809`, `#2845`) |
| Độ vượt kích thước ngoài Bảng 4.3 | `≤ 15%` | **Trung bình `1,40%`** (`n = 455`); chỉ **`5/455` hộp (`1,10%`)** vượt `> 15%` | Cả 5 hộp vượt `> 15%` đều tập trung ở phần việc `L1` |
| Độ phủ quét vật thiếu E5 (10 frame) | `0` E5 nặng ≤ 30 m | **`0/10` frame** có E5 xác minh mới | Đã quét 2 frame/phần việc (`qc5-frames.csv`) |

### 1.3. Chuỗi chuyển tiếp và chi phí sửa qua 2 vòng (`scripts/prelabel.py cost`, toàn bộ 30 frame)

| Chặng chuyển tiếp | Đầu vào → Đầu ra | Giữ nguyên | Sửa | Xóa | Thêm | Chi phí sửa |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| `r0 → r1_T` (Tác giả vòng 1) | `798 → 466` | 323 | 122 | 353 | 21 | **187,9** |
| `r1_T → r1_K1` (Kiểm 1 vòng 1) | `466 → 460` | 459 | 0 | 7 | 1 | **3,1** |
| `r1_K1 → r1_K2` (Kiểm 2 vòng 1) | `460 → 460` | 454 | 3 | 3 | 3 | **5,4** |
| `r1_K2 → r2_T` (Tác giả vòng 2) | `460 → 457` | 442 | 15 | 3 | 0 | **8,4** |
| `r2_T → r2_K1` (Kiểm 1 vòng 2) | `457 → 456` | 452 | 4 | 1 | 0 | **2,3** |
| `r2_K1 → r2_K2` (Kiểm 2 vòng 2) | `456 → 455` | 449 | 6 | 1 | 0 | **3,3** |
| **Tổng cộng `r0 → r2_K2`** | **`798 → 455`** | **296** | **134** | **368** | **25** | **202,4** |

*(Chi phí sửa giảm từ `187,9` ở bước tác giả lọc pre-label xuống còn `2,3` ở lượt K1 vòng 2 và `3,3` ở lượt K2 vòng 2; toàn bộ 14 hộp `Truck`/`Bus` đều được nhóm bổ sung/chuyển lớp vì PointPillars `r0` tạo ra `0` hộp `Truck` và `0` hộp `Bus`.)*

---

## 2. Ba nhận xét có số liệu (tổng kết kỹ thuật theo yêu cầu T8)

1. **Lỗi còn sót lại sau bản v1 (phân bố tập trung, không dàn đều):**
   - Toàn lô v1 còn **48 cờ trên 41/455 hộp** (`L1=24`, `L2=11`, `L3=0`, `L4=8`, `L5=5`). Lỗi tập trung nặng nhất ở **L1** (chứa đủ **5/5 lỗi kích thước `R_SIZE`**: `s01f15 #7549` Truck `W=3,03 m`, `s01f19 #7550` Truck `W=3,82 m`, `s01f30 #7416` Car `W=2,68 m`, `s01f30 #7423` Car `H=2,48 m`, `s01f53 #7489` Cyclist `L=1,33 m`, cùng **2/2 lỗi ranh giới lớp `R_CLASS_CAR_TRUCK`**: `#7423` `H=2,48 m` và `#7524` `H=2,13 m`) và **L2** (lỗi đáy lơ lửng E2 đã xác minh trên view Side ở `#2809` `+0,52–0,66 m` và `#2845` `+0,52 m`).
   - Kết quả mẫu QC 5 xác nhận **4/60 lỗi chính (`6,67% > 5%`)**, dẫn đến quyết định **`Rework`** trước khi bàn giao; đồng thời cho thấy **phần việc L3 đạt 0/63 cờ** (100% sạch cả 6 luật).

2. **Thao tác kiểm có nguy cơ gây thêm lỗi và cách phòng tránh:**
   - Hộp `L1 s01f56 #7518` (`Car`, cách 22,95 m) sau thao tác xoay chỉnh `yaw` ở vòng 1 bị trượt khỏi cụm điểm nên chỉ còn **0 điểm LiDAR bên trong hộp** trên cả bản `r1_L1_K2.csv` và `r2_L1_K2.csv`. Ngoài ra, trong vòng 1 có **5 lần** K2 phải hoàn tác chỉnh sửa nhỏ không đạt ngưỡng của K1 trên phần việc `L4`.
   - **Cách phòng tránh:** (a) chỉ sửa khi có Rule ID và bằng chứng vượt ngưỡng rõ ràng; (b) sau mọi thao tác xoay `yaw` ở view Top, bắt buộc kiểm lại vị trí tâm trên 3 góc nhìn Top–Side–Front và chạy cổng QC `R_PTS` để bảo đảm hộp không bị trượt ra khỏi cụm điểm (`n_pts ≥ 5`).

3. **Lỗi pre-label mà nhiều lượt giữ nguyên ("đồng thuận giữa các lượt không đồng nghĩa với đúng"):**
   - PointPillars `r0` xuất **0 hộp `Truck`** và **0 hộp `Bus`** trên cả 30 frame (798 hộp ban đầu gồm 548 Car, 200 Cyclist, 50 Pedestrian; nhóm phải xóa **368 hộp ma/dư** và thêm **25 vật thiếu**). Tuy nhiên, một số hộp pre-label sai vẫn lọt qua nhiều lượt mà không được sửa dù độ đồng thuận `T → K1 → K2` cao: điển hình là 2 xe cao `> 2,10 m` ở L1 (`#7423` `H=2,48 m`, `#7524` `H=2,13 m`) vẫn giữ nhãn `Car` qua cả 2 vòng; 2 hộp Car ở L2 (`#2809`, `#2845`) lơ lửng `> 0,50 m` so với mặt đường được giữ nguyên qua cả T, K1, K2; và 5 hộp Car ở L5 (`#19067`, `#19070`, `#19087`, `#19123`, `#19134`) vẫn giữ nguyên góc `yaw` lệch trục PCA (`R_AXIS`) ở cả 3 snapshot vòng 2.
   - Bài học rút ra: khi `r2_T`, `r2_K1`, `r2_K2` giống hệt nhau (chi phí sửa = `0,0` như L5 vòng 2), điều đó chỉ phản ánh sự đồng thuận nội bộ, bắt buộc phải kết hợp **cổng QC tự động + soi mặt cắt Side/camera độc lập** như bước QC 5 để phát hiện lỗi lọt lưới.

---

## 3. Hiệu suất dây chuyền (mục 9.3)

- **Tổng số cuboid bản v1 (≤ 50 m):** `455` cuboid (`L1=66`, `L2=63`, `L3=63`, `L4=81`, `L5=182`).
- **Phân bổ theo khoảng cách (bản v1):** `≤ 30 m`: **311/455** cuboid (`68,4%`); `> 30 đến 50 m`: **144/455** cuboid (`31,6%`).
- **Tỷ lệ lọc từ pre-label (`r0` → `v1`):** từ `798` hộp gốc xuống `455` hộp (xóa `368` hộp, sửa `134` hộp, thêm `25` hộp; tổng chi phí sửa `202,4` so với `455` nếu vẽ từ đầu, tiết kiệm ~**55,5%** công sức toàn lô).
- **Hiệu suất ước tính (85 phút gán & kiểm ở T3 + T6):** `455 × 60 / 85 ≈ 321,2 cuboid/giờ` toàn nhóm 5 người (`≈ 64,2 cuboid/giờ/người`).
