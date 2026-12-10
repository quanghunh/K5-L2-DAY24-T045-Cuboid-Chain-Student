# Báo cáo điểm yếu v1 · Nhóm T045

Ngày lập: 10/12/2026 (UTC+7). Bản v1 nối tiếp `member_report_v0.md`: giữ nguyên điểm yếu, hành động, định nghĩa chỉ số và mục tiêu đã chốt trước vòng 2, bổ sung đầy đủ **Kết quả vòng 2** cho cả 5 thành viên `L1–L5` theo `ket-qua/TEAM.md`.

Nguồn vòng 2: 15 snapshot `r2_L<n>_T.csv`, `r2_L<n>_K1.csv`, `r2_L<n>_K2.csv`, lịch `schedule_r2.csv` (giữ tác giả và frame, đổi chỗ K1/K2), `audit_log_r2.csv` (18 dòng đã xác nhận), `script_eval.py --round 2` và `scripts/prelabel.py cost` (0,3 × xóa + 1 × thêm + 0,5 × sửa). Do Coach không phát Đơn đổi yêu cầu A/B trong phiên, phạm vi (50 m), 5 lớp cố định và ngưỡng đo giữ nguyên như vòng 1, bảo đảm cùng cơ sở so sánh trước/sau.

## 1. Kết quả cải thiện theo đủ 5 thành viên

Tỷ lệ đạt mục tiêu = `(vòng 2 − vòng 1) / (mục tiêu − vòng 1)`, chặn trong `[0; 1]`, theo `RUBRIC.md`. Giữ nguyên, xấu đi hoặc thiếu số liệu so sánh tính `0`.

| Thành viên | Điểm yếu (v0) | Hành động vòng 2 | Chỉ số & đơn vị | Vòng 1 (Baseline) | Mục tiêu | Kết quả vòng 2 | Tỷ lệ đạt |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| **L1** | 3 E3 nguồn T tồn qua K2 (`#7549`, `#7550`, `#7489`) | Kiểm kích thước theo đúng lớp (Bảng 4.3 ±15%) và camera trước Save | E3 vượt Bảng 4.3 / 10 hộp T | `0,4110` (`3/73`) | `0` | **`0,4412` (`3/68`)** | **`0,00` (0%)** |
| **L2** | 2 vật E5 nặng ≤30 m bỏ sót sau T (`s02f10`: Cyclist `#2893`, Bus `#2894`) | Quét BEV toàn frame ≤30 m; cụm ≥50 điểm chưa có hộp phải gán hoặc ghi lý do; cụm dài >5,3 m xét Truck/Bus | Vật thiếu E5 xác minh sau T / frame (trên 6 frame) | `0,3333` (`2/6`) | `0` | **`0,0000` (`0/6`)** | **`1,00` (100%)** |
| **L3** | 4 E6 nguồn PL còn trong bản T (K1 xóa 2, K2 xóa 2) | Xác minh vật thật trên camera/LiDAR trước Save, chủ động xóa hộp ma ở lượt T | E6 bị K1/K2 xóa / 10 hộp T | `0,5797` (`4/69`) | `0` | **`0,0000` (`0/63`)** | **`1,00` (100%)** |
| **L4** | 2 E3 nguồn T ở Cyclist (`#1092`, `#1094`) vượt Bảng 4.3 ±15% | Căn đủ kích thước Cyclist trong khoảng Bảng 4.3 ±15%, chạy `R_SIZE` trước Save | E3 vượt Bảng 4.3 (`R_SIZE`) / 10 hộp T | `0,2469` (`2/81`) | `0` | **`0,0000` (`0/81`)**\* | **`1,00` (100%)**\* |
| **L5** | 14 `occluded=0` nguồn PL chưa sửa ở bản T (K1 sửa) | Kiểm camera và ngưỡng che khuất 15–20% trước khi chốt `occluded` | E8 bị K1/K2 sửa / 10 hộp T | `0,7692` (`14/182`) | `0` | **`0,0000` (`0/182`)** | **`1,00` (100%)** |

- **Tỷ lệ đạt mục tiêu trung bình toàn nhóm (5/5 thành viên):** `(0 + 1 + 1 + 1 + 1) / 5 = 0,80` (**80,0%**).
- **Điểm cải thiện ước tính theo Rubric (tối đa 7,00 điểm):** `7 × 0,80 =` **`5,60 / 7,00`** (khớp Slide 3 `present.pdf`).

> **\*Ghi chú minh bạch về định nghĩa đo của L4:** Ở vòng 1, 2 lỗi E3 của L4 (`#1092`, `#1094`) là vi phạm giới hạn Bảng 4.3 ±15% (`R_SIZE = 2`). Sang lượt T vòng 2 (`r2_L4_T.csv`), L4 đã sửa cả 2 hộp vào đúng khoảng Cyclist ±15% (`#1092`: `l=1,385 m`, `h=1,210 m`; `#1094`: `w=0,460 m`, `h=1,220 m`), đưa số cờ `R_SIZE` về **`0/81`** (đạt 100% theo tiêu chí `R_SIZE`). Tuy nhiên, trong `audit_log_r2.csv`, K1 (`L1`) vẫn nới `w` của `#1094` (`0,46 → 0,56 m`, +21,7%) và K2 (`L5`) siết `w` của `#1092` (`1,00 → 0,72 m`, −28,0%) để ôm khít cụm điểm hơn. Nếu tính gộp cả 2 ca tinh chỉnh ôm cụm điểm trong Bảng 4.3 này là E3 sau lượt T thì chỉ số L4 giữ nguyên (`2/81 → 2/81`, tỷ lệ đạt `0,00`), khi đó trung bình nhóm là `60,0%` (`4,20 / 7,00`).

---

## 2. Chuyển tiếp và chi phí sửa vòng 2 theo từng phần việc (`scripts/prelabel.py cost`)

Xuất phát của vòng 2 là tập bản nhãn v0 (`r1_L<n>_K2.csv`, 460 hộp). Lịch vòng 2 theo `schedule_r2.csv`: giữ tác giả & 6 frame, đổi chỗ K1 ↔ K2.

| Phần việc (T / K1 / K2) | `r1_K2 → r2_T` (giữ / sửa / xóa / thêm · chi phí) | `r2_T → r2_K1` (giữ / sửa / xóa / thêm · chi phí) | `r2_K1 → r2_K2` (giữ / sửa / xóa / thêm · chi phí) | Tổng hộp v1 (`r2_K2`) | Dòng `audit_log_r2` (khớp script) |
| --- | --- | --- | --- | ---: | ---: |
| **L1** (`L1` / `L3` / `L2`) | `68 → 68` (68/0/0/0 · **0,0**) | `68 → 67` (67/0/1/0 · **0,3**) | `67 → 66` (61/5/1/0 · **2,8**) | 66 | 10 (4 khớp) |
| **L2** (`L2` / `L4` / `L3`) | `63 → 63` (63/0/0/0 · **0,0**)\*\* | `63 → 63` (60/3/0/0 · **1,5**) | `63 → 63` (63/0/0/0 · **0,0**) | 63 | 6 (5 khớp) |
| **L3** (`L3` / `L5` / `L4`) | `66 → 63` (56/7/3/0 · **4,4**) | `63 → 63` (63/0/0/0 · **0,0**) | `63 → 63` (63/0/0/0 · **0,0**) | 63 | 0 (0) |
| **L4** (`L4` / `L1` / `L5`) | `81 → 81` (79/2/0/0 · **1,0**) | `81 → 81` (80/1/0/0 · **0,5**) | `81 → 81` (80/1/0/0 · **0,5**) | 81 | 2 (0) |
| **L5** (`L5` / `L2` / `L1`) | `182 → 182` (176/6/0/0 · **3,0**) | `182 → 182` (182/0/0/0 · **0,0**) | `182 → 182` (182/0/0/0 · **0,0**) | 182 | 0 (0) |
| **Toàn nhóm (30 frame)** | **`460 → 457` (442/15/3/0 · 8,4)** | **`457 → 456` (452/4/1/0 · 2,3)** | **`456 → 455` (449/6/1/0 · 3,3)** | **455** | **18 (9 khớp)** |

*\*\*Ở `r1_L2_K2 → r2_L2_T`, L2 cập nhật thuộc tính `occluded = 0 → 1` trên 14 hộp (không đổi hình học nên chi phí hình học của `prelabel.py cost` là `0,0`). Ở `L5`, K1 chỉnh nhẹ độ rộng/dài 5 Cyclist (`< 9%`) và K2 tinh chỉnh z 11 hộp (`0,024–0,049 m`, dưới ngưỡng sửa `0,20 m`), nên chi phí sửa đều là `0,0`.*

---

## 3. Tổng hợp `audit_log_r2.csv` (18 dòng đã xác nhận)

Chạy `scripts/audit_report.py ket-qua/audit_log_r2.csv --schedule ket-qua/schedule_r2.csv`:

- **Tổng 18 dòng lỗi xác nhận vòng 2:** 15 đã sửa (`da_sua = co`) và 3 E3 chưa sửa ở L1 (`#7549`, `#7550`, `#7489`).
- **Theo mã lỗi:** `E2 = 8`, `E3 = 6`, `E6 = 2`, `E4 = 1`, `E8 = 1`, `E1 = 0`, `E5 = 0`, `E7 = 0`.
- **Theo nguồn lỗi:** `PL = 9`, `T = 9`, `K1 = 0` (chưa có lỗi nguồn K1 xác nhận trong audit vòng 2; tuy nhiên thao tác K2 ở L1 trên `#7416`, `#7423`, `#7524` đã phát sinh cờ `R_SIZE`/`R_CLASS_CAR_TRUCK` ở bản v1 và được ghi rõ vào kế hoạch Rework).
- **Lỗi còn tồn sau K1 (ghi ở lượt 3):** `L3` (K1 của L1): 9 dòng (`5 E2, 3 E3, 1 E6`); `L4` (K1 của L2): 2 dòng (`1 E2, 1 E8`); `L1` (K1 của L4): 1 dòng (`1 E3`). Tổng 12 dòng lượt 3.
- **Đối chiếu Cổng QC (`script_eval.py --round 2`):** **9/18 dòng (`50,00%`)** được `checks.py` gắn đúng cờ trước lượt kiểm (tăng mạnh so với `7/31 = 22,58%` ở vòng 1).

---

## 4. Phân tích chi tiết từng thành viên & lưu ý diễn giải

- **L1 (Chưa đạt mục tiêu — 0%):** Bản `r2_L1_T` không sửa 3 hộp E3 từ vòng 1 (`#7549` Truck `W=3,03 m`, `#7550` Truck `W=3,82 m`, `#7489` Cyclist `L=1,33 m`) dù cả 3 đều bị `R_SIZE` gắn cờ. Ở lượt 2–3, K1 xóa 1 hộp ma (`#7437`), K2 xóa 1 hộp ma (`#7545`) và hạ đáy 5 hộp (`#7399`, `#7416`, `#7423`, `#7519`, `#7524`), nhưng khi nới khung trên `#7416` (`W=2,68 m`), `#7423` (`H=2,48 m`) và `#7524` (`H=2,13 m`) lại làm phát sinh thêm cờ `R_SIZE`/`R_CLASS_CAR_TRUCK` ở bản v1 (dẫn tới 2 lỗi chính `QC-01`, `QC-11` trong mẫu QC 5). Hành động vòng Rework: xử lý sạch 5 cờ `R_SIZE` và 2 cờ `R_CLASS_CAR_TRUCK` trước khi Save.
- **L2 (Đạt mục tiêu — 100%, đọc thận trọng):** Không còn vật thiếu E5 được K1/K2 thêm (0/6 frame so với 2/6 ở vòng 1); chi phí sửa K1+K2 giảm từ `2,0` xuống `1,5`. Cổng QC phát huy hiệu quả rõ rệt ở L2: **5/6 dòng audit L2** (`#2890` E3 & E2, `#2801` E2, `#2891` E4, `#2853` E2) đều khớp cờ `checks.py` và đã được K1 (`L4`) / K2 (`L3`) sửa sạch. Tuy nhiên, cần đọc thận trọng: 2 vật thiếu vòng 1 đã được thêm từ `r1_L2_K2` (điểm xuất phát), và QC 5 độc lập vẫn phát hiện 2 ca lơ lửng E2 bị bỏ lọt qua cả 3 lượt (`#2809` `+0,52–0,66 m`, `#2845` `+0,52 m`).
- **L3 (Đạt mục tiêu — 100%, cải thiện thực chất nhất):** Lượt T chủ động xóa 3 hộp ma (`#4009`, `#4011`, `#4079`) và sửa 7 hộp (`#4107` đổi `Car → Truck`, `#4100` đổi `Pedestrian → Cyclist`, căn đáy/kích thước `#3931`, `#3934`, `#3936`, `#4098`, `#4052`, `#4106`, chi phí `4,4`). Kết quả: **0/63 cờ trên cả 6 luật** ở `r2_T`, `r2_K1`, `r2_K2` và **0 lỗi bị K1/K2 xóa/sửa thêm** (`0/63 = 0,0000 E6/10 hộp T`).
- **L4 (Đạt 100% theo tiêu chí `R_SIZE`):** Lượt T sửa cả 2 Cyclist vi phạm Bảng 4.3 ±15% (`#1092`, `#1094`) đưa số cờ `R_SIZE` từ `2 → 0`. K1 và K2 tiếp tục tinh chỉnh độ rộng 2 hộp này để ôm sát cụm điểm hơn (đã nêu minh bạch ở Ghi chú mục 1).
- **L5 (Đạt mục tiêu — 100%, đọc thận trọng):** Lượt T căn chỉnh lại cao độ/chiều cao trên 36 hộp (`chi_phi_sua = 3,0`), đưa số cờ `R_DAY` về `0` ở toàn bộ 182 hộp. Lượt K1/K2 không phát sinh sửa `occluded` (`0/182 E8`). Tuy nhiên, vì 14 lỗi E8 vòng 1 đã được K1 sửa sẵn ở `r1_L5_K2` và bản v1 vẫn còn 5 cờ `R_AXIS` giữ nguyên qua cả 3 lượt, đồng thuận `0,0` ở K1/K2 không thay thế kiểm độc lập bằng camera/Gold.

---

## 5. Kết luận có số (tổng kết vòng 2)

1. **Mức cải thiện nhóm:** 4/5 thành viên (`L2, L3, L4, L5`) đạt `100%` mục tiêu theo tiêu chí đã chốt từ v0, riêng `L1` chưa đạt (`0%`, còn nguyên 3 E3 `R_SIZE` `#7549/#7550/#7489`, tỷ lệ `0,4412 E3/10 hộp T`); trung bình nhóm đạt **`80,0%`** (`5,60 / 7,00` điểm cải thiện; hoặc `60,0%` = `4,20 / 7,00` nếu tính cả 2 ca tinh chỉnh ôm cụm điểm `#1092/#1094` của L4).
2. **Hiệu quả Cổng QC vòng 2:** Tổng số cờ trên 10 snapshot `T/K1` giảm từ **137 cờ** (vòng 1) xuống **99 cờ** (vòng 2, giảm `27,7%`), đồng thời **Recall của `checks.py` tăng hơn gấp đôi từ `7/31 (22,58%)` lên `9/18 (50,00%)`** và **Precision cận dưới tăng từ `7/137 (5,11%)` lên `9/99 (9,09%)`**; riêng `R_CLASS_CAR_TRUCK` đạt `1/1 (100%)` và `R_SIZE` đạt `4/7 (57,14%)`.
3. **Chuyển tiếp sang QC 5 & Rework:** Chi phí sửa của K1+K2 toàn nhóm giảm từ `8,5` (vòng 1) xuống **`5,6`** (vòng 2: K1 `2,3`, K2 `3,3`), riêng `L3` đạt sạch `0/63` cờ cả 6 luật; tuy nhiên lỗi tập trung tại `L1` (5 `R_SIZE`, 2 `R_CLASS_CAR_TRUCK`) và `L2` (2 lỗi đáy E2 lơ lửng `#2809`, `#2845`) khiến mẫu QC 5 có `4/60 = 6,67% > 5%` lỗi chính → lô ký quyết định **`Rework`** để sửa dứt điểm trước khi giao.

Báo cáo này là phản hồi nghề nghiệp theo bằng chứng; không dùng để xếp hạng thành viên.
