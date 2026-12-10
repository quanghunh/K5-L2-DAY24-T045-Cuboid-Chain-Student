# TEAM · Nhóm T045 · Day 24

- **Mã nhóm:** T045
- **Lớp:** K5-L2
- **Ngày lab:** 10/12/2026 (UTC+7)
- **Số thành viên:** 5
- **Bí danh dùng trong hồ sơ:** `L1`, `L2`, `L3`, `L4`, `L5`. Mỗi mã là một thành viên khác nhau; `L<n>` đồng thời là mã phần việc do người đó làm tác giả, dùng thống nhất trong lịch, audit, báo cáo và slide.

## Lịch tác giả và người kiểm (Vòng 1 & Vòng 2)

T là tác giả. K1 và K2 là hai người kiểm khác nhau và đều khác T. Vòng 1 đã thực hiện theo `ket-qua/schedule.csv`; vòng 2 đã thực hiện theo `ket-qua/schedule_r2.csv` (giữ tác giả và 6 frame, đổi chỗ K1 ↔ K2).

| Phần việc | T | K1 vòng 1 | K2 vòng 1 | K1 vòng 2 | K2 vòng 2 |
| --- | --- | --- | --- | --- | --- |
| L1 | L1 | L2 | L3 | L3 | L2 |
| L2 | L2 | L3 | L4 | L4 | L3 |
| L3 | L3 | L4 | L5 | L5 | L4 |
| L4 | L4 | L5 | L1 | L1 | L5 |
| L5 | L5 | L1 | L2 | L2 | L1 |

Mỗi lượt kiểm thực hiện trên máy tác giả của phần việc, dùng cùng task CVAT local.

## Phân công trách nhiệm chung (khớp Slide 2 `present.pdf`)

| Trách nhiệm | Thành viên | Sản phẩm phụ trách |
| --- | --- | --- |
| Điều phối nhóm · Git & Slide | **L1** | Điều phối lịch chuyền, kiểm tra Git/fork Public, `present.pdf` |
| Guideline và mã lỗi | **L2** | `guideline_v0.md`, `guideline_v1.md`, `cr_form.csv` và changelog |
| Gom audit, snapshot & `labkit` | **L3** | `audit_log_r1.csv`, `audit_log_r2.csv`, 35 snapshot, `schedule*.csv`, `session.md` |
| Sprint script & Cổng QC | **L4** | `checks.py` (6 luật), đo `script_eval.py` r1/r2 và `script_report.md` |
| Nghiệm thu QC 5 & Báo cáo | **L5** | `qc5.csv`, `qc5-frames.csv`, `decision.md`, `gold_report.md` |

## Tự đánh giá và mục tiêu vòng 2 của 5 thành viên

Mỗi người chốt một việc đã làm, một hành động đo được ở vòng 2 và một chỉ số trên phần việc làm tác giả (giữ nguyên định nghĩa, đơn vị và cơ sở so sánh ở cả hai vòng; chi tiết kết quả vòng 2 xem `ket-qua/member_report_v1.md`).

| Thành viên | Một việc đã làm (vòng 1) | Một thay đổi thử ở vòng 2 | Chỉ số & mục tiêu (vòng 1 → vòng 2) |
| --- | --- | --- | --- |
| **L1** | Tác giả L1 (lọc pre-label `214 → 73` hộp); K2 của L4; K1 của L5 (sửa 14 E8 `occluded`); điều phối Git & slide. | Trước Save, kiểm kích thước từng hộp theo đúng lớp (Bảng 4.3 ±15%) và đối chiếu camera khi lớp/kích thước mâu thuẫn. | E3 vượt Bảng 4.3 / 10 hộp T: `3/73 = 0,4110` → mục tiêu `0`. |
| **L2** | Tác giả L2 (lọc pre-label `103 → 61` hộp); K1 của L1 (xóa 5 hộp ma E6); viết `guideline_v0.md`, `guideline_v1.md`, `cr_form.csv`. | Sau khi kiểm danh sách Objects, quét BEV toàn frame trong 30 m; cụm `≥ 50` điểm chưa có hộp phải gán hoặc ghi lý do; cụm dài `> 5,3 m` xét Truck/Bus. | Vật thiếu E5 trên 6 frame sau lượt T: `2/6 = 0,3333/frame` → mục tiêu `0/frame`. |
| **L3** | Tác giả L3 (lọc pre-label `198 → 69` hộp); K1 của L2 (thêm Cyclist `#2893`); K2 của L1 (sửa 3 E1 ngược đầu); gom audit & snapshot. | Xác minh vật thật trên camera/LiDAR cho từng hộp trước Save, không chỉ dựa số điểm; chủ động xóa hộp ma ở lượt T. | E6 bị K1/K2 xóa / 10 hộp T: `4/69 = 0,5797` → mục tiêu `0`. |
| **L4** | Tác giả L4 (81 hộp); K1 của L3 (xóa 2 hộp ma); K2 của L2 (thêm Bus `#2894`); triển khai `checks.py` 6 luật & `script_report.md`. | Căn đủ kích thước Cyclist theo Bảng 4.3 ±15% và chạy `R_SIZE` trước Save. | E3 vượt Bảng 4.3 (`R_SIZE`) / 10 hộp T: `2/81 = 0,2469` → mục tiêu `0`. |
| **L5** | Tác giả L5 (lọc pre-label `202 → 182` hộp); K1 của L4; K2 của L3 (thêm `#4107`, xóa 2 hộp ma); phụ trách QC 5 & `gold_report.md`. | Kiểm camera và ngưỡng che khuất 15–20% trước khi chốt thuộc tính `occluded` cho từng hộp ở lượt T. | E8 bị K1/K2 sửa / 10 hộp T: `14/182 = 0,7692` → mục tiêu `0`. |

## Vị trí hồ sơ

- Bản nộp của tệp này: `ket-qua/TEAM.md`.
- Mã phiên, dấu vết frame, lịch hai vòng và mốc khóa v1: `ket-qua/session.md`.
- Kết quả cải thiện vòng 2 của đủ 5 thành viên: `ket-qua/member_report_v1.md`.
