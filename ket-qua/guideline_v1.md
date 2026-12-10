# Guideline v1 · Nhóm T045 · Day 24 Dây chuyền cuboid

Phiên bản: v1 (từ v0) · Ngày: 2026-12-10 · Người giữ: Guideline owner (ghi bí danh) · Thay đổi chỉ qua form đề xuất (`cr_form.csv`) đã duyệt.

**Phạm vi.** Dữ liệu VF, chỉ gán cuboid **Shape** theo từng frame (không track, không nội suy). Gán mọi vật trong bán kính ngang **50 m** tính theo tâm hộp. Trục: x sang trái, y ra sau, z lên. Đơn vị mét, yaw radian tính từ +x ngược chiều kim đồng hồ.

**5 lớp cố định.** `Car` (xe con, SUV, xe 7 chỗ, minivan chở người) · `Truck` (xe có thùng hàng, bán tải, xe tải) · `Bus` · `Cyclist` (người **đang ngồi trên** xe hai bánh, một hộp bao cả người và xe) · `Pedestrian` (người đi bộ, kể cả người **đứng cạnh hoặc dắt** xe).

## Quy tắc có Rule ID

| Rule ID | Chủ đề | Quy tắc đo được | Lỗi nếu vi phạm |
| --- | --- | --- | --- |
| R-T045-01 | Che khuất | Bật `occluded=1` khi phần vật bị che **> 20%** (theo camera hoặc phần thân thiếu điểm). Tắt khi ≤ 15%. Từ 15–20%: theo camera và ghi chú. Hộp vật bị che vẫn vẽ **đủ kích thước thật** của vật, trong khoảng kích thước lớp ± 15%, không co theo phần điểm nhìn thấy. | E8 (thuộc tính), E3 (kích thước) |
| R-T045-02 | Thưa điểm | Car/Truck/Bus: gán khi hộp chứa **≥ 5 điểm LiDAR**; dưới 5 điểm chỉ gán nếu camera thấy rõ vật **trong 30 m**, khi đó bật `occluded=1`. **Pedestrian/Cyclist: chỉ giữ khi thấy hình người trên ít nhất 1 camera, bất kể số điểm** [ĐX-01]. **Khi lưu frame, quét BEV trong 30 m: mọi cụm ≥ 50 điểm chưa có hộp phải được gán hoặc ghi lý do** [ĐX-03]. | E5 (thiếu), E6 (hộp ma) |
| R-T045-03 | Hướng đầu | Mũi tên yaw chỉ về **đầu** vật, xác nhận bằng camera (đèn pha/đèn hậu, gương, kính lái). Xe đỗ: theo đầu xe. Cyclist: theo đầu xe đạp/xe máy. Pedestrian: theo hướng mặt hoặc hướng bước. Sai số cho phép **≤ 30°**. **Car/Truck/Bus trong 30 m: đối chiếu đầu/đuôi trên camera từng hộp và so với xe cùng làn trước khi lưu; hộp ngược chiều xe cùng làn phải ghi lý do** [ĐX-02]. | E1 chính (30–90°), E1 nặng (> 90°) |
| R-T045-04 | Đáy chạm đường | Đáy hộp (z − h/2) cách mặt đường quanh hộp **≤ 0,3 m**, kiểm ở view Side. Sửa bằng cách **dời cả hộp** theo z, không kéo riêng cạnh đáy. | E2 |
| R-T045-05 | Ranh giới Car/Truck | Gán `Truck` khi có **thùng hàng hở hoặc kín** (gồm bán tải), **hoặc** dài > 5,3 m, **hoặc** cao > 2,1 m. Còn lại là `Car`. Van chở người có l ≤ 5,3 m và h ≤ 2,1 m là `Car`. Ca không thấy rõ thùng trên camera: ghi chờ phân xử. **Pre-label không xuất Truck/Bus: mọi cụm dài > 5,3 m phải xét Truck/Bus** [ĐX-03]. | E4 |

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

Nhóm không thêm mã riêng E9/E10 ở v0.

## Cách ghi nhật ký

Mỗi lỗi tìm được là một dòng trong `audit_log_r<n>.csv`. Cột `ghi_chu` ghi **Rule ID và bằng chứng có số**, ví dụ: `R-T045-04: đáy cao hơn mặt đường 0,45 m ở view Side`. Ca mơ hồ ghi bằng chứng quan sát được và chuyển phân xử, không tự sửa theo cảm tính.

## Changelog v0 → v1

Chỉ áp dụng đề xuất có `trang_thai = da_duyet` trong `cr_form.csv`. Đề xuất `cho_duyet` hoặc `tu_choi`: xóa phần đánh dấu [ĐX-xx] tương ứng và giữ nguyên câu chữ v0.

| Mã đề xuất | Rule ID | Thay đổi | Căn cứ (vòng 1) | Trạng thái |
| --- | --- | --- | --- | --- |
| ĐX-01 | R-T045-02 | Pedestrian/Cyclist phải có camera xác nhận hình người, bất kể số điểm | 9/10 hộp bị xóa ở lượt 2–3 có ≥ 10 điểm; 6/10 là Ped/Cyclist | cho_duyet |
| ĐX-02 | R-T045-03 | Bắt buộc kiểm đầu/đuôi trên camera và so với xe cùng làn cho xe trong 30 m | 2 Car ngược đầu (180°, 178°) lọt qua tác giả và K1 | cho_duyet |
| ĐX-03 | R-T045-02, R-T045-05 | Quét BEV tìm cụm ≥ 50 điểm chưa có hộp; cụm dài > 5,3 m xét Truck/Bus | 3 vật trong 30 m chỉ được thêm ở lượt 2–3 (Bus, Cyclist, Car 5,99 m lẽ ra là Truck) | cho_duyet |
| ĐX-04 | (theo đơn đổi yêu cầu) | Để trống, điền khi coach công bố đơn A hoặc B lúc 16:25 | — | — |
