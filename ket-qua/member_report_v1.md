# Báo cáo điểm yếu v1 · Nhóm T045

Ngày lập: 10/12/2026 (UTC+7). Bản v1 nối tiếp `member_report_v0.md`: giữ nguyên điểm yếu, hành động, định nghĩa chỉ số và mục tiêu đã chốt trước vòng 2, thêm cột **Kết quả vòng 2**. Dùng mã thành viên L1–L5 theo `TEAM.md`.

Nguồn vòng 2: snapshot `r2_L<n>_T.csv`, `r2_L<n>_K1.csv`, `r2_L<n>_K2.csv`, `schedule_r2` (giữ tác giả và frame, đổi chỗ K1/K2), `audit_log_r2.csv` và cờ `checks.py` ở cổng QC. Chi phí sửa đo bằng `scripts/prelabel.py cost` (0,3 × xóa + 1 × thêm + 0,5 × sửa).

## Kết quả theo thành viên

Tỷ lệ đạt mục tiêu = (vòng 2 − vòng 1) / (mục tiêu − vòng 1), chặn trong [0; 1], theo `RUBRIC.md`. Giữ nguyên, xấu đi hoặc thiếu số liệu so sánh được tính 0.

| Thành viên | Điểm yếu (v0) | Hành động vòng 2 | Chỉ số | Vòng 1 | Mục tiêu | Kết quả vòng 2 | Tỷ lệ đạt |
|---|---|---|---|---:|---:|---:|---:|
| L1 | 3 E3 nguồn T còn qua K2 | Kiểm kích thước theo đúng lớp và camera trước Save | E3/10 hộp T | 0,4110 | 0 | *chờ số liệu L1* | — |
| L2 | 2 vật E5 nặng trong 30 m bị bỏ sót sau T (s02f10: Cyclist #2893, Bus #2894) | Quét BEV toàn frame trong 30 m; cụm ≥ 50 điểm chưa có hộp phải gán hoặc ghi lý do; cụm dài > 5,3 m xét Truck/Bus | Vật thiếu đã xác minh trên 6 frame sau T, /frame | 0,3333 (2/6) | 0 | **0,0000 (0/6)** | **1,00** |
| L3 | 4 E6 nguồn PL còn trong bản T | Xác minh vật thật trên camera/LiDAR trước Save | E6/10 hộp T | 0,5797 | 0 | *chờ số liệu L3* | — |
| L4 | 2 E3 nguồn T ở Cyclist #1092/#1094 | Căn đủ kích thước Cyclist, chạy R_SIZE trước Save | E3/10 hộp T | 0,2469 | 0 | *chờ số liệu L4* | — |
| L5 | 14 occluded từ PL chưa sửa ở bản T | Kiểm camera và ngưỡng che khuất 15–20% trước khi chốt occluded | E8/10 hộp T | 0,7692 | 0 | *chờ số liệu L5* | — |

Điểm cải thiện nhóm = 7 × trung bình tỷ lệ đạt của đủ 5 thành viên; tính khi cả 5 dòng có số vòng 2.

## Chi tiết L2

**Chuyền tay vòng 2 (giữ tác giả L2, K1 = L4, K2 = L3).** Điểm xuất phát là bản K2 vòng 1 (63 hộp).

| Lượt | Từ → đến | Số hộp | Giữ | Sửa | Xóa | Thêm | Chi phí sửa |
|---|---|---:|---:|---:|---:|---:|---:|
| T (L2) | r1_L2_K2 → r2_L2_T | 63 → 63 | 63 | 0 | 0 | 0 | 0,0 |
| K1 (L4) | r2_L2_T → r2_L2_K1 | 63 → 63 | 60 | 3 | 0 | 0 | 1,5 |
| K2 (L3) | r2_L2_K1 → r2_L2_K2 | 63 → 63 | 63 | 0 | 0 | 0 | 0,0 |
| Cả phần việc | r0_L2 → r2_L2_K2 | 103 → 63 | 49 | 7 | 47 | 7 | 24,6 |

Vòng 1 để so: T 22,1; K1 1,0 (thêm 1 vật thiếu); K2 1,0 (thêm 1 vật thiếu).

**Thay đổi của người kiểm ở vòng 2** (đo từ snapshot; nhật ký và bằng chứng trong `audit_log_r2.csv`):

| Lượt | Frame | Hộp | Thay đổi | Cờ cổng QC ở bản T |
|---|---|---|---|---|
| K1 | s02f10 | #2891, 32,8 m | Car → Truck (dài 5,93 m, cao 2,35 m; R-T045-05) | E4 · R_CLASS_CAR_TRUCK |
| K1 | s02f00 | #2890 Bus, 10,6 m | Rộng 3,63 → 3,14 m; hạ đáy 0,52 m | E3 · R_SIZE, E2 · R_DAY |
| K1 | s02f10 | #2801 Car, 12,2 m | Cao 1,62 → 1,91 m; hạ đáy 0,20 m | E2 · R_DAY |
| K2 | s02f40 | #2853 Car, 35,5 m | Hạ đáy 0,13 m (dưới ngưỡng tính "sửa" 0,20 m) | E2 · R_DAY |

**Đọc kết quả L2.**

1. Chỉ số đã chốt đạt mục tiêu: không có vật thiếu nào được K1 hoặc K2 thêm trên 6 frame (0/6, vòng 1 là 2/6), tỷ lệ đạt 1,00.
2. Kết quả này cần đọc thận trọng: lượt T vòng 2 không thay đổi hộp nào (chi phí 0,0), và 2 vật thiếu của vòng 1 đã được thêm từ bản K2 vòng 1, tức là đã có sẵn trong điểm xuất phát. Số 0/6 cho thấy không còn vật thiếu mới được người kiểm tìm ra, nhưng chưa đủ để chứng minh riêng tác dụng của bước quét BEV. Gold (T8) là căn cứ độc lập để xác nhận còn E5 hay không.
3. Điểm yếu mới lộ ra ở vòng 2: bản T chuyền đi còn **2 lỗi do cổng QC gắn cờ đúng** (E4 #2891, E3 #2890), K1 phải sửa. 4/16 cờ ở bản T (trên 3 hộp #2890, #2891, #2801) dẫn đến sửa; 12/16 cờ R_DAY còn lại không dẫn đến sửa vượt ngưỡng, kể cả 4 hộp lệch lớn (#2787 chìm 0,83 m, #2809 hở 0,66 m, #2845 hở 0,52 m, #2835 hở 0,45 m) cần ghi lý do giữ trong audit. Hành động đề xuất cho lần sau: xử lý hết cờ E3/E4 trước khi chuyền và ghi lý do cho từng cờ R_DAY được giữ.

## Kết luận có số

1. L2: vật thiếu sau T giảm từ 2/6 xuống 0/6 frame, đạt 100% mục tiêu; chi phí sửa của K1 + K2 ở L2 giảm từ 2,0 (vòng 1) xuống 1,5 (vòng 2).
2. L2: 4/16 cờ ở bản T dẫn đến sửa (E4 #2891, E3 và E2 #2890, E2 #2801), đều do K1 sửa; 12/16 cờ R_DAY không dẫn đến sửa, khớp nhận định vòng 1 rằng luật đáy dùng nền ước lượng còn nhiều cờ nhầm (DX-04).
3. *(Nhóm bổ sung kết luận cho L1, L3, L4, L5 khi có số vòng 2.)*

Báo cáo này là phản hồi nghề nghiệp theo bằng chứng; không dùng để xếp hạng thành viên.
