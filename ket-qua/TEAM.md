# TEAM · Nhóm T045 · Day 24

- **Mã nhóm:** T045, theo guideline hiện có.
- **Lớp:** K5-L2, theo tên repo.
- **Ngày lab:** 10/12/2026 (UTC+7).
- **Số thành viên:** 5.
- **Bí danh dùng trong hồ sơ:** L1, L2, L3, L4, L5. Mỗi mã là một người khác nhau; L<n> đồng thời là mã phần việc do người đó làm tác giả. Có thể dùng các mã này thay tên thật, miễn thống nhất trong lịch, audit và báo cáo.

## Lịch tác giả và người kiểm

T là tác giả. K1 và K2 là hai người kiểm khác nhau và đều khác T. Vòng 1 theo `ket-qua/schedule.csv`; vòng 2 là **kế hoạch đổi chỗ K1/K2**, chưa được ghi nhận là đã thực hiện.

| Phần việc | T | K1 vòng 1 | K2 vòng 1 | K1 vòng 2 (kế hoạch) | K2 vòng 2 (kế hoạch) |
| --- | --- | --- | --- | --- | --- |
| L1 | L1 | L2 | L3 | L3 | L2 |
| L2 | L2 | L3 | L4 | L4 | L3 |
| L3 | L3 | L4 | L5 | L5 | L4 |
| L4 | L4 | L5 | L1 | L1 | L5 |
| L5 | L5 | L1 | L2 | L2 | L1 |

Mỗi lượt kiểm thực hiện trên máy tác giả của phần việc, dùng cùng task CVAT local. Ví dụ, thành viên L3 kiểm L2 ở vai K1 rồi kiểm L1 ở vai K2 trong vòng 1; phần L3 được L4 và L5 kiểm.

## Trách nhiệm chung cần nhóm chốt

Các vai dưới đây chưa có thông tin phân công được xác nhận. Điền mã L1–L5; một người có thể phụ trách nhiều đầu việc.

| Trách nhiệm | Thành viên | Sản phẩm cần theo dõi |
| --- | --- | --- |
| Guideline và mã lỗi | L2 | Guideline v0/v1, Rule ID, CR và changelog |
| Gom audit và snapshot | **Chưa chốt** | Audit r1/r2, snapshot từng lượt, lịch và dấu vết phiên |
| Sprint script | **Chưa chốt** | checks.py, số đo, ví dụ kiểm lại và script_report.md |
| Nghiệm thu QC5 | **Chưa chốt** | Mẫu cuboid, nhật ký quét frame và quyết định lô |

## Tự đánh giá trước vòng 2

Mỗi người tự xác nhận một việc đã làm, chọn một điểm yếu có số liệu và một hành động sẽ thử. Ghi chỉ số vòng 1 và mục tiêu vòng 2 trong `member_report_v0.md`; không xem số lỗi là bảng xếp hạng thành viên.

| Thành viên | Một việc đã làm (tự xác nhận) | Một thay đổi sẽ thử ở vòng 2 | Chỉ số và mục tiêu |
| --- | --- | --- | --- |
| L1 | Chưa điền | Chưa chốt | Chưa chốt |
| L2 | Tác giả L2: sửa pre-label 103 → 61 hộp (giữ 50, sửa 6, xóa 47, thêm 5; chi phí sửa 22,1). K1 của L1: xóa 5 hộp ma E6. Viết guideline v0 và bản nháp guideline v1, cr_form. | Sau khi kiểm danh sách Objects, quét BEV toàn frame trong 30 m; cụm ≥ 50 điểm chưa có hộp phải gán hoặc ghi lý do; cụm dài > 5,3 m xét Truck/Bus. | Vật thiếu (E5) trên 6 frame L2 sau lượt T: vòng 1 = 2/6 = 0,3333/frame; mục tiêu vòng 2 = 0/frame. |
| L3 | Chưa điền | Chưa chốt | Chưa chốt |
| L4 | Chưa điền | Chưa chốt | Chưa chốt |
| L5 | Chưa điền | Chưa chốt | Chưa chốt |

Giữ cùng định nghĩa, đơn vị và cơ sở so sánh khi đo trước/sau, ví dụ số lỗi trên 10 hộp. Lưu nguyên snapshot vòng 1; chỉ áp dụng thay đổi guideline đã duyệt ở vòng 2.

## Vị trí hồ sơ

- Bản nộp của tệp này: `ket-qua/TEAM.md`.
- Mã phiên, frame, SEED, Task ID và nguồn lịch: `ket-qua/session.md`.
- Vòng 1 đã có đủ snapshot r0/T/K1/K2 của L1–L5. Đây là bằng chứng hồ sơ; tự đánh giá và chủ sở hữu các đầu việc chung vẫn cần nhóm xác nhận.
