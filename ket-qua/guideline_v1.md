# Guideline v1 · Nhóm T045 · Day 24 Dây chuyền cuboid

Phiên bản: v1 (từ v0) · Ngày: 2026-12-10 · Người giữ: L2 (Guideline owner) · Thay đổi quy tắc chỉ áp dụng khi có đề xuất `trang_thai = da_duyet` trong `cr_form.csv`.

**Phạm vi.** Dữ liệu VF, chỉ gán cuboid **Shape** theo từng frame (không track, không nội suy). Gán mọi vật trong bán kính ngang **50 m** tính theo tâm hộp. Trục: x sang trái, y ra sau, z lên. Đơn vị mét, yaw radian tính từ +x ngược chiều kim đồng hồ.

**5 lớp cố định.** `Car` (xe con, SUV, xe 7 chỗ, minivan chở người) · `Truck` (xe có thùng hàng, bán tải, xe tải) · `Bus` · `Cyclist` (người **đang ngồi trên** xe hai bánh, một hộp bao cả người và xe) · `Pedestrian` (người đi bộ, kể cả người **đứng cạnh hoặc dắt** xe).

## Quy tắc có Rule ID (giữ nguyên chuẩn định lượng v0)

Do Coach không phát hành Đơn đổi yêu cầu (Đơn A/B) và chưa duyệt 5 đề xuất `DX-01`…`DX-05` trong phiên làm bài, nhóm tuân thủ mục 8.4 (`RULES.md`): **không tự ý thay đổi ngưỡng hay định nghĩa quy tắc ngoài quy trình**. Vòng 2 giữ nguyên 5 Rule ID định lượng dưới đây, đồng thời áp dụng bắt buộc **Cổng QC tự động (`ket-qua/checks.py`)** trước mỗi lượt bàn giao theo yêu cầu chặng T6.

| Rule ID | Chủ đề | Quy tắc đo được | Lỗi nếu vi phạm |
| --- | --- | --- | --- |
| R-T045-01 | Che khuất | Bật `occluded=1` khi phần vật bị che **> 20%** (theo camera hoặc phần thân thiếu điểm). Tắt khi ≤ 15%. Từ 15–20%: theo camera và ghi chú. Hộp vật bị che vẫn vẽ **đủ kích thước thật** của vật, trong khoảng kích thước lớp ± 15%, không co theo phần điểm nhìn thấy. | E8 (thuộc tính), E3 (kích thước) |
| R-T045-02 | Thưa điểm | Gán khi hộp chứa **≥ 5 điểm LiDAR**. Dưới 5 điểm: chỉ gán nếu camera thấy rõ vật **trong 30 m**, khi đó bật `occluded=1`. Dưới 5 điểm và không xác nhận được trên camera: không gán, xóa hộp pre-label (ghi E6). | E5 (thiếu), E6 (hộp ma) |
| R-T045-03 | Hướng đầu | Mũi tên yaw chỉ về **đầu** vật, xác nhận bằng camera (đèn pha/đèn hậu, gương, kính lái). Xe đỗ: theo đầu xe. Cyclist: theo đầu xe đạp/xe máy. Pedestrian: theo hướng mặt hoặc hướng bước. Sai số cho phép **≤ 30°**. | E1 chính (30–90°), E1 nặng (> 90°) |
| R-T045-04 | Đáy chạm đường | Đáy hộp (z − h/2) cách mặt đường quanh hộp **≤ 0,3 m**, kiểm ở view Side. Sửa bằng cách **dời cả hộp** theo z, không kéo riêng cạnh đáy. | E2 |
| R-T045-05 | Ranh giới Car/Truck | Gán `Truck` khi có **thùng hàng hở hoặc kín** (gồm bán tải), **hoặc** dài > 5,3 m, **hoặc** cao > 2,1 m. Còn lại là `Car`. Van chở người có l ≤ 5,3 m và h ≤ 2,1 m là `Car`. Ca không thấy rõ thùng trên camera: ghi chờ phân xử. | E4 |

## Kích thước tham chiếu (Bảng 4.3, dung sai ± 15%)

| Lớp | Dài (m) | Rộng (m) | Cao (m) |
| --- | --- | --- | --- |
| Car | 3,8–5,3 | 1,7–2,1 | 1,4–2,1 |
| Truck | 2,0–16,0 | 1,5–2,6 | 0,8–4,1 |
| Bus | 10,0–18,5 | 2,5–3,1 | 3,0–3,5 |
| Cyclist | 1,6–3,5 | 0,5–1,5 | 1,4–2,0 |
| Pedestrian | 0,3–0,9 | 0,3–0,9 | 0,9–1,95 |

## Mã lỗi E1–E8 (giữ nguyên mục 8.1 của lab)

| Mã | Lỗi | Tiêu chí | Mức |
| --- | --- | --- | --- |
| E1 | Sai hướng | Yaw lệch > 90° = ngược đầu; 30–90° = lệch hướng | nặng / chính |
| E2 | Sai đáy | Đáy lơ lửng hoặc chìm > 0,3 m so với mặt đường | chính |
| E3 | Sai kích thước | Một chiều lệch > 15% so với vật hoặc ngoài khoảng bảng trên | chính |
| E4 | Sai lớp | Car/Truck, Bus/Truck sai = chính; Pedestrian ↔ Cyclist = nặng | nặng / chính |
| E5 | Thiếu vật | Vật đủ điều kiện R-T045-02 trong 50 m mà chưa có hộp | nặng ≤ 30 m, chính > 30 m |
| E6 | Hộp ma | Không có vật thật (< 5 điểm và không thấy trên camera, trùng đất, tường, cây) | chính |
| E7 | Lệch tâm | Tâm hộp lệch rõ khỏi cụm điểm (> 0,3 m) | chính |
| E8 | Sai che khuất | `occluded` bật/tắt sai theo R-T045-01 | nhẹ |

Nhóm không thêm mã riêng E9/E10 ở v0 và v1.

## Cách ghi nhật ký & Cổng QC vòng 2

- Mỗi lỗi tìm được ở vòng 2 là một dòng trong `audit_log_r2.csv` (đủ 14 cột gồm `co_bi_script_co`). Cột `ghi_chu` ghi **Rule ID và bằng chứng có số**.
- Trước khi chuyền máy (T → K1 → K2), chạy `ket-qua/checks.py` làm cổng QC: xử lý các cờ vượt ngưỡng hoặc ghi lý do giữ lại cho cờ chưa xác minh (đặc biệt cờ `R_DAY` trên vỉa hè/đường dốc).

## Changelog v0 → v1 (đồng bộ 1-1 với `ket-qua/cr_form.csv`)

Chỉ áp dụng thay đổi quy tắc khi `trang_thai = da_duyet` trong `cr_form.csv`.

| Mã đề xuất | Rule ID | Tóm tắt đề nghị (từ `cr_form.csv`) | Căn cứ (vòng 1) | Trạng thái & áp dụng ở v1 |
| --- | --- | --- | --- | --- |
| DX-01 | R-T045-01 | Đối chiếu camera trước khi chốt `occluded`, giữ ngưỡng >20% / ≤15%, vùng 15–20% ghi chờ phân xử | 14 E8 nguồn PL trên L5 (`14/182 = 0,7692` lỗi/10 hộp T); script bắt 0/14 | `cho_duyet` (chưa có phản hồi Coach) → giữ nguyên câu chữ v0; đưa thành bước tự kiểm cá nhân |
| DX-02 | R-T045-02 | Sau khi kiểm hộp hiện có, quét riêng toàn frame ≤50 m tìm vật thiếu; cờ `< 5` điểm chỉ yêu cầu kiểm camera | 9 E6 hộp ma + 3 E5 nặng (`s02f10`, `s03f06`); `R_PTS` chỉ bắt 1/9 E6 | `cho_duyet` (chưa có phản hồi Coach) → giữ nguyên câu chữ v0; áp dụng bước quét frame trong vòng 2 & QC 5 |
| DX-03 | R-T045-03 | Đối chiếu dấu hiệu đầu/đuôi trên camera và mũi tên Top; không dùng PCA phân biệt hướng 180° | 3 E1 nặng ở `L1 s01f56` (lệch 175,6–179,9°); `R_AXIS` khớp 1/3 | `cho_duyet` (chưa có phản hồi Coach) → giữ nguyên câu chữ v0; ghi giới hạn PCA trong `script_report.md` |
| DX-04 | R-T045-04 | Khi `R_DAY` gắn cờ, kiểm mặt đường ngay cạnh vật ở view Side/camera; không dùng nền percentile vành rộng làm chuẩn tuyệt đối | 86 cờ `R_DAY`, 0 E2 xác nhận ở r1 (`recall = null`); dễ báo nhầm ở vỉa hè/đường dốc | `cho_duyet` (chưa có phản hồi Coach) → giữ nguyên ngưỡng `≤ 0,3 m` v0; bắt buộc kiểm mặt cắt Side ở QC 5 |
| DX-05 | R-T045-05 | Khi hộp vượt Bảng 4.3 hoặc xung đột lớp Car/Truck, đối chiếu camera phân biệt sai lớp vs sai kích thước rồi chạy lại `R_SIZE` | 5 E3 chưa sửa (`L1`: 3, `L4`: 2); `R_SIZE` khớp 5/5; 2 cờ E4 ở `L2 #2891` | `cho_duyet` (chưa có phản hồi Coach) → giữ nguyên ngưỡng v0 & Bảng 4.3 ±15%; chạy `R_SIZE`/`R_CLASS_CAR_TRUCK` ở cổng QC T6 |
| Đơn đổi yêu cầu (phút 145) | Phạm vi / Bảng 4.3 | Coach không công bố Đơn A hay Đơn B trong phiên làm bài | Không có thông báo đổi yêu cầu từ Coach | **Không áp dụng** — giữ nguyên phạm vi 50 m, 5 lớp cố định và dung sai ±15% |
