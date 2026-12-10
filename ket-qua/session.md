# Session · Nhóm T045 · Day 24

- **Ngày lab:** 10/12/2026, giờ Việt Nam (UTC+7).
- **Mã nhóm:** T045, theo `guideline_v0.md` hiện có.
- **Lớp:** K5-L2, theo tên repo.
- **Thành viên:** 5 người; dùng bí danh `L1`, `L2`, `L3`, `L4`, `L5` nhất quán trong lịch và audit.
- **SEED do coach cấp:** **CHƯA CUNG CẤP — cần điền giá trị thật.**
- **Nguồn hồ sơ:** các snapshot đã lưu trong `ket-qua/snapshots/`, lịch `schedule.csv` và trao đổi phân vai của nhóm.

## Dấu vết danh sách frame

Nhóm có **30 frame duy nhất**, chia thành 5 phần việc, mỗi phần việc 6 frame. Danh sách dưới đây được **khôi phục từ snapshot**, theo thứ tự L1 → L5; trong từng phần việc, sắp tăng theo mã frame. Chưa có bản danh sách ban đầu theo thứ tự coach giao để đối chiếu.

- Tệp danh sách khôi phục: `local/frames_nhom_tu_snapshots.txt` (lưu local, không nộp dữ liệu VF).
- Chuẩn băm: mã frame, mỗi dòng một mã, dấu xuống dòng LF và có LF ở cuối tệp; UTF-8.
- **SHA256:** `65a26b86797bfd84f335d4758bc0398914aea30301f00a8cb731ccbeba5900dd`.

Mã băm này xác nhận danh sách được khôi phục; **không thay thế SEED hoặc mã băm danh sách gốc của coach**. Nếu nhóm nhận được bản gốc có thứ tự khác, lưu dấu vết của cả hai và giải thích sự khác biệt.

## Vòng 1 — phần việc, frame và lịch kiểm

T là tác giả; K1 và K2 là hai người kiểm khác nhau và đều khác tác giả. Người kiểm sang máy tác giả; task không chuyển sang máy khác. Lịch tương ứng với [`schedule.csv`](schedule.csv).

| Phần việc | 6 frame | T | K1 | K2 | Task ID trên máy tác giả |
| --- | --- | --- | --- | --- | --- |
| L1 | s01f15 s01f19 s01f30 s01f35 s01f53 s01f56 | L1 | L2 | L3 | Chưa cung cấp |
| L2 | s02f00 s02f10 s02f20 s02f30 s02f40 s02f50 | L2 | L3 | L4 | Chưa cung cấp |
| L3 | s03f06 s03f17 s03f32 s03f39 s03f55 s03f58 | L3 | L4 | L5 | 55 |
| L4 | s04f13 s04f14 s04f18 s04f27 s04f37 s04f55 | L4 | L5 | L1 | Chưa cung cấp |
| L5 | s05f10 s05f14 s05f17 s05f37 s05f51 s05f56 | L5 | L1 | L2 | Chưa cung cấp |

Task L3 đã xác nhận: `D14-DAY24-T045-L3-A`, task 55, job 51 trên máy tác giả L3. Task ID là ID local của từng máy, không suy ra ID của phần việc khác từ số 55.

## Hồ sơ và phiên bản nhãn

- Guideline áp dụng vòng 1: [`guideline_v0.md`](guideline_v0.md), 5 Rule ID R-T045-01…R-T045-05 và mã lỗi E1–E8.
- Snapshot gốc: `snapshots/r0_L<n>.csv`, giữ nguyên để đối chiếu.
- Sau tác giả: `snapshots/r1_L<n>_T.csv`.
- Sau K1: `snapshots/r1_L<n>_K1.csv`.
- Sau K2: `snapshots/r1_L<n>_K2.csv`; tập 5 bản K2 là **nhãn v0**.
- Nhật ký tổng hợp: [`audit_log_r1.csv`](audit_log_r1.csv). Lượt 2 nối ID với bản T; lượt 3 nối ID với bản K1. E5 chưa có hộp trước kiểm để trống `box_id`, ghi ID mới trong chú thích.

Đã có đủ 20 snapshot chuẩn r0/T/K1/K2 của L1–L5. Audit có 34 dòng đã xác nhận: 29 lỗi đã sửa và 5 E3 chưa sửa. Các mục chưa đủ bằng chứng được giữ riêng trong `ket-qua/audit_r1_pending.csv (bản chia sẻ cho nhóm; không tính vào audit xác nhận)`; không tính chúng vào số lỗi xác nhận hoặc precision/recall. Các dòng rà soát bổ sung sau K2 đã ghi rõ nguồn và thời điểm rà soát trong chú thích audit.

## Phân công trách nhiệm chung

Lịch tác giả/người kiểm ở trên đã được dùng để tổ chức hồ sơ. **Người phụ trách bốn đầu việc chung chưa được cung cấp**; nhóm cần điền mã thành viên vào [`TEAM.md`](TEAM.md). Không suy người giữ vai phụ trách chỉ từ người tạo file hoặc người dùng tài khoản CVAT.

| Đầu việc | Thành viên phụ trách |
| --- | --- |
| Guideline và mã lỗi | Chưa chốt |
| Gom audit và snapshot | Chưa chốt |
| Sprint script | Chưa chốt |
| Nghiệm thu QC5 | Chưa chốt |

## Script và phép đo vòng 1

Đã có [`checks.py`](checks.py) với 6 luật và [`script_report.md`](script_report.md). Phép đo dùng `script_eval.py` trên 10 snapshot **T/K1**, theo `schedule.csv`; không dùng bản K2 hoặc Gold làm đầu vào suy luận. Dấu vết đầu vào nằm trong `script_run_manifest_r1.json`.

Một phần hồ sơ và luật kiểm được soạn với hỗ trợ AI trong chat. Đã kiểm lại luật bằng 10 ca kiểm thử tự tạo, đối chiếu số đo bằng khóa snapshot/frame/ID/mã lỗi, và mở các ví dụ BEV/Side. Các ca tự tạo không đưa vào audit hoặc mẫu số đo; các cờ chưa khớp vẫn cần người kiểm xác minh. Nhóm đối chiếu việc sử dụng AI với quy định coach đã thông báo.

## Kế hoạch vòng 2 — chưa thực hiện

- Giữ tác giả và 6 frame của từng phần việc, đổi chỗ K1/K2 như bảng vòng 2 trong `TEAM.md`.
- **Đơn đổi yêu cầu A/B của coach:** chưa cung cấp; chưa tự chọn đơn hoặc coi thay đổi guideline là đã được duyệt.
- Lưu đề xuất trong `cr_form.csv`; chỉ áp dụng thay đổi đã được duyệt vào `guideline_v1.md` và ghi changelog.
- Trước khi chạy, tạo `schedule_r2.csv`, chốt chỉ số/mục tiêu của từng người và chạy script trước mỗi lần bàn giao.
- Xuất riêng `r2_L<n>_T.csv`, `r2_L<n>_K1.csv`, `r2_L<n>_K2.csv`; không ghi đè snapshot vòng 1.

## Thông tin cần bổ sung trước khi nộp

- [ ] SEED thật do coach cấp và dấu vết danh sách frame gốc.
- [ ] Task ID local của L1, L2, L4, L5.
- [ ] Người phụ trách guideline, gom audit/snapshot, script và QC5.
- [ ] Tự đánh giá và mục tiêu vòng 2 của từng thành viên.
- [ ] Đơn đổi yêu cầu, đề xuất được duyệt và các phiên bản hồ sơ vòng 2 khi đã thực hiện.

Chỉ đưa số liệu nhãn, bảng và văn bản vào fork Public. Dữ liệu VF, ảnh camera/BEV, thông tin đăng nhập và Gold được giữ ngoài hồ sơ công khai theo `RULES.md`.
