# Session · Nhóm T045 · Day 24

- **Ngày lab:** 10/12/2026, giờ Việt Nam (UTC+7).
- **Mã nhóm:** `T045`.
- **Lớp:** `K5-L2`.
- **Thành viên:** 5 người; dùng bí danh `L1`, `L2`, `L3`, `L4`, `L5` nhất quán trong lịch, audit, báo cáo và slide.
- **SEED / dữ liệu đầu vào từ Coach:** Trong phiên làm bài này, Coach không cấp mã SEED, đơn đổi yêu cầu A/B hay bảng Gold riêng; nhóm làm việc trực tiếp trên 30 frame của bộ `Data-VF` (5 sequence, mỗi phần việc 6 frame) và lưu đầy đủ dấu vết mã băm danh sách frame cũng như mã băm bộ snapshot v1 bên dưới.

## 1. Dấu vết danh sách frame

Nhóm xử lý **30 frame duy nhất**, chia đều thành 5 phần việc (`L1–L5`), mỗi phần việc 6 frame không trùng lặp (đã qua kiểm tra `labkit`):

- Chuẩn băm: 30 mã frame sắp thứ tự `L1 → L5` (mỗi phần việc tăng dần theo mã frame), mỗi dòng một mã, dấu xuống dòng LF và có LF cuối tệp, mã hóa UTF-8.
- **SHA256 danh sách 30 frame:** `65a26b86797bfd84f335d4758bc0398914aea30301f00a8cb731ccbeba5900dd`.

## 2. Phân phần việc, frame và lịch chuyền 2 vòng

T là tác giả; K1 và K2 là hai người kiểm khác nhau và đều khác T. Người kiểm sang máy tác giả trên cùng task CVAT local. Vòng 1 theo [`schedule.csv`](schedule.csv); vòng 2 theo [`schedule_r2.csv`](schedule_r2.csv) (giữ tác giả và 6 frame, đổi chỗ K1 ↔ K2).

| Phần việc | 6 frame | T | Vòng 1 (`K1 → K2`) | Vòng 2 (`K1 → K2`) | Task CVAT local trên máy tác giả |
| --- | --- | --- | --- | --- | --- |
| L1 | `s01f15 s01f19 s01f30 s01f35 s01f53 s01f56` | L1 | `L2 → L3` | `L3 → L2` | Task local máy L1 (xuất đủ 7 snapshot `r0/r1/r2`) |
| L2 | `s02f00 s02f10 s02f20 s02f30 s02f40 s02f50` | L2 | `L3 → L4` | `L4 → L3` | Task local máy L2 (xuất đủ 7 snapshot `r0/r1/r2`) |
| L3 | `s03f06 s03f17 s03f32 s03f39 s03f55 s03f58` | L3 | `L4 → L5` | `L5 → L4` | `D14-DAY24-T045-L3-A` (task 55, job 51) |
| L4 | `s04f13 s04f14 s04f18 s04f27 s04f37 s04f55` | L4 | `L5 → L1` | `L1 → L5` | Task local máy L4 (xuất đủ 7 snapshot `r0/r1/r2`) |
| L5 | `s05f10 s05f14 s05f17 s05f37 s05f51 s05f56` | L5 | `L1 → L2` | `L2 → L1` | Task local máy L5 (xuất đủ 7 snapshot `r0/r1/r2`) |

## 3. Phân công trách nhiệm chung (khớp [`TEAM.md`](TEAM.md) và Slide 2 `present.pdf`)

| Đầu việc | Thành viên phụ trách | Sản phẩm chính |
| --- | --- | --- |
| Điều phối nhóm, Git & Slide | **L1** | Điều phối lịch, quản lý fork Public, `present.pdf` |
| Guideline và mã lỗi | **L2** | `guideline_v0.md`, `guideline_v1.md`, `cr_form.csv` |
| Gom audit, snapshot & `labkit` | **L3** | `audit_log_r1.csv`, `audit_log_r2.csv`, 35 snapshot, `session.md` |
| Sprint script & Cổng QC | **L4** | `checks.py` (6 luật), đo `script_eval.py`, `script_report.md` |
| Nghiệm thu QC 5 & Báo cáo | **L5** | `qc5.csv`, `qc5-frames.csv`, `decision.md`, `gold_report.md` |

## 4. Tóm tắt tiến độ 2 vòng, Cổng QC, QC 5 và khóa phiên bản

### Vòng 1 (nhãn v0)
- Guideline áp dụng: [`guideline_v0.md`](guideline_v0.md) (5 Rule ID `R-T045-01`…`R-T045-05`, Bảng 4.3 ±15%, mã lỗi E1–E8).
- Đã xuất đủ **20 snapshot vòng 1** (`r0_L<n>.csv`, `r1_L<n>_T.csv`, `r1_L<n>_K1.csv`, `r1_L<n>_K2.csv`, 5 bản K2 = **nhãn v0**, 460 hộp).
- [`audit_log_r1.csv`](audit_log_r1.csv): **34 dòng đã xác nhận** (29 đã sửa, 5 E3 chưa sửa; 29 nguồn PL, 5 nguồn T).
- [`checks.py`](checks.py) (6 luật: 3 starter + 3 luật mới `R_CLASS_CAR_TRUCK`, `R_DUPLICATE`, `R_AXIS`) đo trên 10 snapshot `r1_*_T/K1` (926 lượt hộp): **Recall `7/31 = 22,58%`**, **Precision cận dưới `7/137 = 5,11%`**, chi tiết trong [`script_report.md`](script_report.md).
- [`member_report_v0.md`](member_report_v0.md) và [`cr_form.csv`](cr_form.csv): đã chốt điểm yếu/mục tiêu cho đủ 5 thành viên và lập 5 đề xuất `DX-01`…`DX-05`.

### Chuyển tiếp v0 → v1 & Vòng 2 (nhãn v1)
- Do Coach không công bố Đơn đổi yêu cầu A/B và chưa phê duyệt 5 đề xuất `DX-01`…`DX-05` trong phiên, nhóm tuân thủ quy trình mục 8.4: giữ nguyên chuẩn định lượng v0 trong [`guideline_v1.md`](guideline_v1.md) (ghi đầy đủ changelog `DX-01`…`DX-05` ở trạng thái `cho_duyet`), đổi chỗ K1/K2 theo [`schedule_r2.csv`](schedule_r2.csv) và chạy `checks.py` làm cổng QC bắt buộc ở chặng T6.
- Đã xuất đủ **15 snapshot vòng 2** (`r2_L<n>_T.csv`, `r2_L<n>_K1.csv`, `r2_L<n>_K2.csv`). Tập 5 bản `r2_L<n>_K2.csv` là **nhãn v1** gồm **455 cuboid ≤ 50 m**, khóa tại commit `1b839c4` (SHA256 rút gọn bộ 5 tệp v1: `047ecc8247b76aab`).
- [`audit_log_r2.csv`](audit_log_r2.csv): **18 dòng đã xác nhận** (15 đã sửa, 3 E3 chưa sửa ở L1), đủ 14 cột gồm `co_bi_script_co`. Đo lại `script_eval.py --round 2` trên 10 snapshot `r2_*_T/K1` (913 lượt hộp): **99 cờ**, **Recall `9/18 = 50,00%`**, **Precision cận dưới `9/99 = 9,09%`**.
- [`member_report_v1.md`](member_report_v1.md): đã tổng hợp đủ 5 thành viên (`4/5` đạt 100%, `L1` đạt 0%, trung bình `80,0%` → điểm cải thiện ước tính `5,60 / 7,00`, kèm ghi chú minh bạch cho ca tinh chỉnh L4).

### Nghiệm thu QC 5, Đối chiếu chuẩn và Trình bày
- [`qc5.csv`](qc5.csv) (60 cuboid duy nhất, seed `24045`, đủ 12/phần việc, 23 frame bẫy, 8 Truck/Bus, 26 hộp 30–50 m) và [`qc5-frames.csv`](qc5-frames.csv) (10 frame quét, 2/phần việc, `0` E5 nặng).
- [`decision.md`](decision.md): ký quyết định **`Rework`** do tỷ lệ lỗi chính `4/60 = 6,67%` (Wilson 95%: `2,6–16,0%`) vượt ngưỡng `5%` (`QC-01`, `QC-11`, `QC-16`, `QC-20`; `0` lỗi nặng; `0` ca chờ phân xử).
- [`gold_report.md`](gold_report.md): tổng hợp tự đánh giá định lượng trên toàn bộ 455 cuboid v1, hiệu suất dây chuyền (`321,2` cuboid/giờ toàn nhóm) và 3 nhận xét có số liệu (Gold ẩn do Coach giữ riêng khi chấm).
- [`present.pdf`](present.pdf): đủ 5 slide, chỉ dùng bảng, biểu đồ và sơ đồ (không có ảnh VF, ảnh CVAT hay ảnh BEV).

## 5. Minh bạch sử dụng AI & Bảo mật hồ sơ công khai

Một phần luật kiểm và biên tập hồ sơ được hỗ trợ bởi AI; mọi luật đã được kiểm lại bằng 10 ca kiểm thử tự tạo và đối chiếu trực tiếp với snapshot/LiDAR thực tế bằng `scripts/script_eval.py`, `scripts/audit_report.py`, `scripts/prelabel.py cost` và `python -m labkit --checkpoint submit`.

Chỉ đưa số liệu nhãn, bảng, biểu đồ và văn bản vào fork Public. Dữ liệu VF (`data/`), bản nháp riêng (`local/`), ảnh camera/BEV, thông tin đăng nhập CVAT và Gold đều được giữ ngoài hồ sơ công khai theo `RULES.md`.

## 6. Danh sách tự kiểm trước khi nộp

- [x] Đủ 35 snapshot (`r0` + vòng 1 + vòng 2) đúng mã frame theo phần việc, không ghi đè v0/v1.
- [x] Khóa bộ v1 (`r2_L1..5_K2.csv`, commit `1b839c4`, SHA256 `047ecc8247b76aab`) trước khi chạy QC 5.
- [x] Đủ hai vòng nhật ký (`audit_log_r1.csv`, `audit_log_r2.csv`) và hai lịch chuyền (`schedule.csv`, `schedule_r2.csv`).
- [x] Đồng bộ 1-1 `cr_form.csv` (`DX-01`…`DX-05`) với `guideline_v1.md` (không đổi quy tắc ngoài quy trình).
- [x] Hoàn tất `TEAM.md`, `script_report.md` (r1 + r2), `member_report_v0.md`, `member_report_v1.md` (đủ 5 người), `qc5.csv`, `qc5-frames.csv`, `decision.md`, `gold_report.md` và `present.pdf` (5 slide).
- [x] Đạt `python -m labkit --checkpoint submit`.
