# Script report · Vòng 1 & Cổng QC Vòng 2 · Nhóm T045

## 1. Kết quả Vòng 1 (đánh giá `checks.py` trên 10 snapshot T/K1 vòng 1)

Đã chạy 6 luật trên 10 snapshot T/K1 của L1–L5, gồm **926 lượt hộp** trong 50 m. Không dùng K2, r0 hoặc Gold làm đầu vào suy luận.

- Recall đối chiếu audit vòng 1: **7/31 = 22,58%**.
- Precision tối thiểu theo audit vòng 1: **7/137 = 5,11%**.
- Audit vòng 1 có 34 dòng; 31 dòng có hộp trong snapshot trước kiểm. Ba E5 không có hộp/ID trước kiểm nên được `script_eval.py` ghi `audit_ngoai_mau={"E5":3}`, không đưa vào mẫu số recall.
- 137 cờ là các khóa `(snapshot, frame, ID, mã lỗi)` duy nhất; không phải 137 hộp hoặc 137 lỗi thật. Một lỗi xuất hiện ở T và K1 được xem là hai cơ hội kiểm riêng.

## 2. Các luật trong `ket-qua/checks.py` (6 luật: 3 starter + 3 luật mới)

| Luật | Căn cứ | Mã | Điều kiện và giới hạn |
| --- | --- | --- | --- |
| `R_DAY` | R-T045-04 | E2 | Đáy lệch nền ước lượng `> 0,30 m`; cần kiểm Side. |
| `R_SIZE` | Bảng 4.3/E3 | E3 | Một chiều ngoài khoảng lớp với dung sai `±15%`. |
| `R_PTS` | R-T045-02 | E6 | Ít hơn `5` điểm trong hộp; kiểm camera trước khi kết luận hộp ma. |
| `R_CLASS_CAR_TRUCK` *(mới)* | R-T045-05 | E4 | `Car` dài `> 5,3 m` hoặc cao `> 2,1 m`; đối chiếu lớp/kích thước. |
| `R_DUPLICATE` *(mới)* | E6; ví dụ T4 | E6 | Hai hộp cùng lớp có BEV-IoU `> 0,30` và chồng cao `≥ 50%`; gắn cờ hộp yếu hơn. |
| `R_AXIS` *(mới)* | R-T045-03 | E1 | Trục điểm PCA lệch yaw `> 30°`; không phân biệt đầu/đuôi 180°. |

Ba luật đầu giữ logic starter. Ba luật mới là `R_CLASS_CAR_TRUCK`, `R_DUPLICATE`, `R_AXIS`. Ngưỡng PCA (`≥ 20` điểm, tỉ số trị riêng `≥ 4`), chồng chiều cao và tie-break chỉ là cơ chế gắn cờ để kiểm; không thay tiêu chí nghiệm thu của guideline.

Các luật chỉ nhận hộp và LiDAR của snapshot đang kiểm. Audit chỉ được dùng sau suy luận để đo. Không hard-code frame, ID, mã lỗi từ audit hoặc nhãn sửa ở K2.

## 3. Chi tiết Vòng 1 theo mã lỗi, theo luật và theo snapshot

### Theo mã lỗi (Vòng 1)

| Mã | Audit đo được | Cờ duy nhất | Khớp | Recall | Precision tối thiểu |
| --- | ---: | ---: | ---: | --- | --- |
| E1 | 3 | 18 | 1 | `1/3 = 33,33%` | `1/18 = 5,56%` |
| E2 | 0 | 86 | 0 | `0/0 = null` | `0/86 = 0,00%` |
| E3 | 5 | 22 | 5 | `5/5 = 100,00%` | `5/22 = 22,73%` |
| E4 | 0 | 2 | 0 | `0/0 = null` | `0/2 = 0,00%` |
| E6 | 9 | 9 | 1 | `1/9 = 11,11%` | `1/9 = 11,11%` |
| E8 | 14 | 0 | 0 | `0/14 = 0,00%` | `0/0 = null` |
| **Tổng** | **31** | **137** | **7** | **`7/31 = 22,58%`** | **`7/137 = 5,11%`** |

`null` giữ đúng nghĩa mẫu số bằng 0: E2/E4 chưa có dòng audit xác nhận ở vòng 1; E8 không có cờ vì script không suy tỷ lệ che khuất từ CSV. E5 nằm ngoài mẫu đối chiếu theo hộp (`3` dòng).

### Theo luật (Vòng 1)

| Luật | Cờ | Khớp | Recall trên audit cùng mã | Precision tối thiểu |
| --- | ---: | ---: | --- | --- |
| `R_DAY` | 86 | 0 | `0/0 = null` | `0/86 = 0,00%` |
| `R_SIZE` | 22 | 5 | `5/5 = 100,00%` | `5/22 = 22,73%` |
| `R_PTS` | 9 | 1 | `1/9 = 11,11%` | `1/9 = 11,11%` |
| `R_CLASS_CAR_TRUCK` | 2 | 0 | `0/0 = null` | `0/2 = 0,00%` |
| `R_DUPLICATE` | 0 | 0 | `0/9 = 0,00%` | `0/0 = null` |
| `R_AXIS` | 18 | 1 | `1/3 = 33,33%` | `1/18 = 5,56%` |

`R_DUPLICATE` không có cờ trên bộ đo thật nên precision là `null`, không phải `0%`. Ca dương tính của luật này được kiểm bằng dữ liệu tự tạo, tách khỏi precision/recall.

### Phạm vi từng snapshot (Vòng 1)

| Snapshot | Lượt hộp | Cờ | Khớp audit |
| --- | ---: | ---: | ---: |
| `r1_L1_T.csv` / `r1_L1_K1.csv` | 73 / 68 | 25 / 22 | 1 / 4 |
| `r1_L2_T.csv` / `r1_L2_K1.csv` | 61 / 62 | 16 / 16 | 0 / 0 |
| `r1_L3_T.csv` / `r1_L3_K1.csv` | 69 / 67 | 14 / 14 | 0 / 0 |
| `r1_L4_T.csv` / `r1_L4_K1.csv` | 81 / 81 | 10 / 10 | 0 / 2 |
| `r1_L5_T.csv` / `r1_L5_K1.csv` | 182 / 182 | 5 / 5 | 0 / 0 |

---

## 4. Cổng QC & Kết quả đo Vòng 2 (`script_eval.py --round 2`)

Ở chặng T6, `ket-qua/checks.py` được dùng làm **Cổng QC trước mỗi lượt chuyền tay** trên 10 snapshot `r2_L<n>_T.csv` và `r2_L<n>_K1.csv` (**913 lượt hộp** ≤ 50 m), đối chiếu với `ket-qua/audit_log_r2.csv` (18 dòng đã xác nhận, `audit_ngoai_mau = {}`) và lịch `ket-qua/schedule_r2.csv`.

- **Tổng cờ Vòng 2 (10 snapshot T/K1):** **99 cờ** (giảm `38` cờ, tương đương **−27,7%** so với `137` cờ vòng 1).
- **Recall đối chiếu audit Vòng 2:** **`9/18 = 50,00%`** (tăng mạnh từ `7/31 = 22,58%` ở vòng 1).
- **Precision tối thiểu Vòng 2:** **`9/99 = 9,09%`** (tăng từ `7/137 = 5,11%` ở vòng 1).

### Theo mã lỗi (Vòng 2)

| Mã | Audit đo được | Cờ duy nhất | Khớp | Recall | Precision tối thiểu |
| --- | ---: | ---: | ---: | --- | --- |
| E1 | 0 | 18 | 0 | `0/0 = null` | `0/18 = 0,00%` |
| E2 | 8 | 69 | 4 | `4/8 = 50,00%` | `4/69 = 5,80%` |
| E3 | 6 | 7 | 4 | `4/6 = 66,67%` | `4/7 = 57,14%` |
| E4 | 1 | 1 | 1 | `1/1 = 100,00%` | `1/1 = 100,00%` |
| E6 | 2 | 4 | 0 | `0/2 = 0,00%` | `0/4 = 0,00%` |
| E8 | 1 | 0 | 0 | `0/1 = 0,00%` | `0/0 = null` |
| **Tổng** | **18** | **99** | **9** | **`9/18 = 50,00%`** | **`9/99 = 9,09%`** |

`null` giữ đúng nghĩa mẫu số bằng 0: `E1` không có ca xác nhận trong `audit_log_r2.csv` nên recall là `null`; `E8` không có luật tự động nên precision là `null`.

### Theo luật (Vòng 2)

| Luật | Cờ (T/K1) | Khớp | Recall trên audit cùng mã | Precision tối thiểu |
| --- | ---: | ---: | --- | --- |
| `R_DAY` | 69 | 4 | `4/8 = 50,00%` | `4/69 = 5,80%` |
| `R_SIZE` | 7 | 4 | `4/6 = 66,67%` | `4/7 = 57,14%` |
| `R_CLASS_CAR_TRUCK` *(mới)* | 1 | 1 | `1/1 = 100,00%` | `1/1 = 100,00%` |
| `R_PTS` | 4 | 0 | `0/2 = 0,00%` | `0/4 = 0,00%` |
| `R_AXIS` *(mới)* | 18 | 0 | `0/0 = null` | `0/18 = 0,00%` |
| `R_DUPLICATE` *(mới)* | 0 | 0 | `0/2 = 0,00%` | `0/0 = null` |

### Diễn biến cờ qua Cổng QC từng phần việc (Vòng 2: `r2_T → r2_K1 → r2_K2`)

| Phần việc | Hộp `r2_T` / `r2_K1` / `r2_K2` | Cờ `r2_T` → `r2_K1` → `r2_K2` | Khớp audit (`T` / `K1`) | Nhận xét xử lý cổng QC |
| --- | ---: | ---: | ---: | --- |
| **L1** | 68 / 67 / 66 | `23 → 22 → 24` | `0 / 4` | K2 xóa `#7545` và hạ đáy 5 hộp (`#7423` khớp `R_DAY`), nhưng 3 cờ `R_SIZE` (`#7549/#7550/#7489`) chưa sửa và thao tác nới ở K2 phát sinh thêm cờ trên `#7416`, `#7423`, `#7524` → chuyển Rework. |
| **L2** | 63 / 63 / 63 | `16 → 12 → 11` | `4 / 1` | K1 xử lý sạch 4 cờ thật (`#2890` E3 & E2, `#2801` E2, `#2891` E4 `Car→Truck`), K2 xử lý `#2853` (`R_DAY`). Còn 11 cờ `R_DAY` giữ lại (QC 5 sau đó xác minh 2 ca `#2809`, `#2845` lơ lửng thật). |
| **L3** | 63 / 63 / 63 | `0 → 0 → 0` | `0 / 0` | T xử lý sạch 100% cờ trước khi chuyền; sạch cả 6 luật qua đủ 3 lượt (`r2_T`, `r2_K1`, `r2_K2`). |
| **L4** | 81 / 81 / 81 | `8 → 8 → 8` | `0 / 0` | T đã xóa sạch 2 cờ `R_SIZE` từ vòng 1 (`#1092`, `#1094`); còn 8 cờ `R_DAY` ở nền ước lượng giữ nguyên cần đối chiếu Side. |
| **L5** | 182 / 182 / 182 | `5 → 5 → 5` | `0 / 0` | T căn đáy sạch `0` cờ `R_DAY`; còn 5 cờ `R_AXIS` (PCA) không đủ căn cứ đảo hướng khi chưa kiểm camera. |
| **Tổng** | **457 / 456 / 455** | **`52 → 47 → 48`** | **`4 / 5` (= 9)** | Trên bản khóa v1 (`r2_*_K2`, 455 hộp): **414/455 hộp sạch cả 6 luật (91,0%)**, còn 48 cờ trên 41 hộp (`5 R_SIZE / 2 R_CLASS / 2 R_PTS / 32 R_DAY / 7 R_AXIS`). |

---

## 5. Ví dụ cờ đúng trên dữ liệu thật và 2 ca báo nhầm tự tạo

### Ví dụ cờ đúng trên dữ liệu thật

| Snapshot / frame / ID | Quan sát | Kết luận |
| --- | --- | --- |
| `r1_L1_K1` & `r2_L1_K1` / `s01f19` / `#7550` | Truck rộng `3,8225 m > 2,990 m` sau dung sai ±15% | `R_SIZE` / `E3` khớp audit cả 2 vòng |
| `r2_L2_T` / `s02f10` / `#2891` | Car dài `5,926 m > 5,3 m`, cao `2,345 m > 2,1 m`; K1 đổi thành `Truck` | `R_CLASS_CAR_TRUCK` / `E4` khớp audit vòng 2 (`1/1 = 100%`) |
| `r1_L1_T` / `s01f30` / `#7411` | `R_PTS` gắn cờ dưới 5 điểm; audit xác nhận hộp ma và K1 xóa | `R_PTS` / `E6` khớp audit vòng 1 |
| `r1_L1_K1` / `s01f56` / `#7518` | `R_AXIS` gắn E1; audit xác nhận lỗi ngược đầu trên camera | Khớp theo mã; PCA không tự phân biệt đầu/đuôi 180° |

Một ví dụ cờ nhầm đã phân xử bằng view Side ở QC 5: `L1 s01f56 #7544` (`Pedestrian`, `33,22 m`) bị `R_DAY` báo lệch nền do vành ước lượng lấy điểm lòng đường thấp (`−2,36 m`), trong khi người đứng trên vỉa hè cao (`−1,45 m`), đáy hộp `−1,69 m` chỉ lệch `0,24 m ≤ 0,30 m` (khớp nhận định `DX-04`).

### Hai ví dụ báo nhầm tự tạo (không nằm trong số đo)

1. Vật `Car` thật trong ca thiết kế chỉ có 3 điểm sensor: `R_PTS` báo `E6` dù vật tồn tại → chứng minh `< 5` điểm chỉ là tín hiệu cần kiểm camera, không tự động xóa hộp.
2. Xe đúng `yaw = 0` chỉ có điểm ở mặt đầu: trục chính PCA quay theo bề rộng mặt đầu nên `R_AXIS` báo `E1` nhầm → cần ảnh camera đầu/đuôi hoặc cụm điểm đầy đủ hơn.

Các ca tự tạo (gồm 3 ca dương tính cho 3 luật mới `R_CLASS_CAR_TRUCK`, `R_DUPLICATE`, `R_AXIS` và 2 ca báo nhầm trên) được tách riêng khỏi audit và không cộng vào tử/mẫu số recall/precision.

---

## 6. Giới hạn và hành động cải thiện

- **Precision là cận dưới:** ở vòng 1 là `7/137` và vòng 2 là `9/99`; các cờ chưa khớp không đồng nghĩa báo nhầm. Bằng chứng thực tế: 2 cờ `R_DAY` trên `L2` (`#2809` `+0,66 m`, `#2845` `+0,52 m`) không khớp audit vòng 2 nhưng đã được QC 5 xác minh là lỗi E2 thật.
- **`R_DAY` nhiều nhiễu ở vỉa hè/đường dốc:** chiếm `86/137` cờ vòng 1 và `69/99` cờ vòng 2 (`69,7%`). Cần kiểm nền ngay cạnh vật ở view Side trước khi kết luận E2 hoặc đề xuất chỉnh thuật toán qua CR.
- **Giới hạn vật lý không thể tự động hóa hoàn toàn:** `R_AXIS` (PCA) không biết dấu đầu/đuôi 180°; `R_PTS` bỏ sót hộp ma có nhiều điểm (tường/cây); `E8` (`occluded`) và `E5` (vật thiếu) bắt buộc kiểm bằng camera và quét frame thủ công. Vì vậy `checks.py` chỉ đóng vai trò **cổng QC hỗ trợ**, không thay thế kiểm tra độc lập QC 5.

## 7. Cách chạy lại

Chạy tại thư mục gốc repo bằng Python 3.11+ đã cài `requirements.txt` (thay `DUONG_DAN_DATA_VF` bằng thư mục `Data-VF` trên máy, ví dụ `data/Data-VF`):

```powershell
$vfData = "data/Data-VF"
python ket-qua/checks.py ket-qua/snapshots/r2_L2_T.csv --data-vf "$vfData"
python scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r1.csv --snapshots ket-qua/snapshots --schedule ket-qua/schedule.csv --data-vf "$vfData" --round 1
python scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r2.csv --snapshots ket-qua/snapshots --schedule ket-qua/schedule_r2.csv --data-vf "$vfData" --round 2
```

*(Các phần trăm trong báo cáo tính trực tiếp từ tử/mẫu số đầy đủ; `script_eval.py` in tỉ lệ làm tròn 3 chữ số thập phân.)*
