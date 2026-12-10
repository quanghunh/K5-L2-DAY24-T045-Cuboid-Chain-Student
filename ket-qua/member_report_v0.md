# Báo cáo điểm yếu v0 · Nhóm T045

Ngày lập: 10/12/2026 (UTC+7). Nguồn: audit_log_r1.csv, audit_report_r1.json, schedule.csv, script_eval_r1.json, script_report.md và các snapshot r1 T/K1/K2. Dùng mã thành viên L1–L5 theo TEAM.md.

## Phạm vi và cách đọc

- 34 dòng lỗi đã xác nhận: 9 E6, 5 E3, 3 E1, 3 E5, 14 E8; 29 đã sửa và 5 E3 còn tồn sau K2. 29 lỗi có nguồn PL, 5 có nguồn T; chưa có lỗi nguồn K1 được xác nhận.
- Có 45 mục chờ đối chiếu trong ket-qua/audit_r1_pending.csv (bản chia sẻ cho nhóm; không tính vào audit xác nhận): L1=19, L4=21, L5=5. Không cộng chúng vào lỗi, lỗi gây thêm hoặc tỷ lệ cải thiện.
- Một lỗi được đếm theo phần việc/frame/ID/mã lỗi; E5 không có ID trước kiểm được phân biệt bằng lớp, lượt và ID mới trong chú thích. Nhiều mã trên một hộp là nhiều lỗi, không phải nhiều hộp.
- Một số dòng audit được bổ sung khi rà soát sau K2 và ghi rõ điều này trong chú thích. Bảng mô tả số liệu đã xác nhận, không phải đánh giá Gold độc lập hoặc bảng xếp hạng người kiểm.

## Bảng 1A · Mã lỗi do tác giả phát sinh (nguon_loi=T)

Bảng này khớp trường loi_tac_gia của audit_report_r1.json. Không tính lỗi PL chưa được tác giả sửa là lỗi do tác giả tạo ra.

| Tác giả | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| L1 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 3 |
| L2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| L3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| L4 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 2 |
| L5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| **Tổng** | 0 | 0 | 5 | 0 | 0 | 0 | 0 | 0 | **5** |

## Bảng 1B · Lỗi được tìm trên từng phần việc, gồm cả nguồn PL

Bảng này dùng để chọn hành động kiểm nhãn của tác giả, không quy tất cả nguyên nhân cho tác giả.

| Phần việc / tác giả | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| L1 | 3 | 0 | 3 | 0 | 0 | 5 | 0 | 0 | 11 |
| L2 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| L3 | 0 | 0 | 0 | 0 | 1 | 4 | 0 | 0 | 5 |
| L4 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 2 |
| L5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 14 | 14 |
| **Tổng** | 3 | 0 | 5 | 0 | 3 | 9 | 0 | 14 | **34** |

## Bảng 2 · Lỗi còn lại sau K1, được ghi ở lượt 3

Đối chiếu đúng K1 trong schedule.csv. Dòng lượt 3 có nguồn T/PL được coi là chưa được K1 xử lý; không suy các chỉnh sửa nhỏ là lỗi K1 gây thêm.

| Người kiểm K1 | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng | Gây thêm đã xác nhận |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| L1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| L2 | 3 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 6 | 0 |
| L3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 |
| L4 | 0 | 0 | 0 | 0 | 1 | 2 | 0 | 0 | 3 | 0 |
| L5 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 2 | 0 |
| **Tổng** | 3 | 0 | 5 | 0 | 2 | 2 | 0 | 0 | **12** | 0 |

Tổng 12 lỗi còn sau K1; số gây thêm bằng 0 trong bảng nghĩa là **chưa có ca được xác nhận trong audit**, không chứng minh K1 không từng gây lỗi. Năm lần K2 của L4 hoàn tác sửa nhỏ của K1 vẫn chờ xác minh ngưỡng và bằng chứng.

## Mỗi người một điểm yếu và một hành động — mục tiêu đề xuất

Mỗi thành viên cần tự xác nhận lựa chọn và chốt mục tiêu trước vòng 2. Các mục tiêu dưới đây chưa được coi là cam kết đã thông qua. Chọn chỉ số trên phần việc do mình làm **tác giả**, vì tác giả/frame được giữ nguyên trong hai vòng; không dùng tổng lỗi K1 khi cặp người kiểm thay đổi.

| Thành viên | Điểm cần cải thiện có bằng chứng | Một hành động đề xuất | Chỉ số vòng 1 | Mục tiêu vòng 2 đề xuất |
|---|---|---|---|---|
| L1 | 3 E3 nguồn T còn qua K2: #7549, #7550, #7489 | Trước Save, kiểm từng hộp theo khoảng kích thước của đúng lớp và đối chiếu camera khi lớp/kích thước mâu thuẫn | 3/73×10 = 0.4110 E3/10 hộp T | 0 E3/10 hộp T |
| L2 | Bản T của L2 còn thiếu 2 vật trong 30m E5, cùng frame s02f10: Cyclist (135 điểm LiDAR, 20,7 m) do K1 thêm #2893 và Bus 12,7 m (3 353 điểm, 18,6 m) do K2 thêm #2894. Cả hai nguồn PL: PointPillars không ra hộp, tác giả không quét phần ngoài danh sách Objects. | Sau khi kiểm danh sách Objects, quét BEV toàn frame trong 30 m; mọi cụm ≥ 50 điểm chưa có hộp phải gán hoặc ghi lý do; cụm dài > 5,3 m xét Truck/Bus (pre-label không xuất Truck/Bus). Ghi số frame đã quét trước Save. | 2/6 = 0.3333 vật thiếu/frame | 0 vật thiếu/frame trên cùng 6 frame |
| L3 | 4 E6 nguồn PL còn trong bản T L3; K1 xóa 2 và K2 xóa 2 | Xác minh vật thật trên camera/LiDAR cho từng hộp trước Save, không chỉ dựa số điểm | 4/69×10 = 0.5797 E6/10 hộp T | 0 E6/10 hộp T |
| L4 | 2 E3 nguồn T ở Cyclist #1092/#1094 vẫn còn sau K2 | Căn đủ kích thước Cyclist và chạy R_SIZE trước Save | 2/81×10 = 0.2469 E3/10 hộp T | 0 E3/10 hộp T |
| L5 | 14 thuộc tính occluded từ PL vẫn bằng 0 ở bản T, K1 đã sửa | Kiểm camera và ngưỡng che khuất 15–20% trước khi chốt occluded cho mỗi hộp | 14/182×10 = 0.7692 E8/10 hộp T | 0 E8/10 hộp T |

### Quy ước đo trước/sau

1. Baseline là lỗi đã xác nhận còn trong bản T của chính phần việc đó, kể cả lỗi được phát hiện sau K1/K2; không tính lỗi mới phát sinh do người kiểm. Số hộp T: L1=73, L2=61, L3=69, L4=81, L5=182.
2. Với E3/E6/E8: số lỗi của mã đã chọn trên bản T ÷ số hộp T trong cùng phạm vi ×10. Với E5: số vật thiếu đã xác minh trên cùng 6 frame ÷6; hai vật thiếu trong cùng frame vẫn tính hai vật, không phải hai frame.
3. Vòng 2 áp dụng đúng cùng mã lỗi/định nghĩa/phạm vi/đơn vị. Nếu coach đổi 50 m thành 30 m, đổi dung sai hoặc tách Cyclist, phải xác định tập so sánh chung và đo lại baseline/mục tiêu trước khi chạy; không lấy số cũ chia trực tiếp cho cơ sở mới. Nếu chưa đo lại được thì chưa đủ dữ liệu so cải thiện.
4. Khi số hộp T bằng 0, ghi null/chưa đủ cơ sở, không ghi tỷ lệ bằng 0 để coi là đạt. Lưu tử/mẫu số thật; không loại hộp hoặc bỏ vật để làm đẹp tỷ lệ.
5. Tỷ lệ đạt mục tiêu theo RUBRIC.md: (giá trị vòng 2 − baseline)/(mục tiêu − baseline), chặn trong [0;1]. Dùng số chưa làm tròn. Giữ nguyên/xấu đi hoặc thiếu cơ sở so sánh tính 0. Điểm nhóm là 7 × trung bình tỷ lệ của đủ 5 thành viên; chưa có số vòng 2 để tính điểm.

## Lỗi lặp lại và CR đề xuất

| Mã / vấn đề | Số liệu | CR |
|---|---|---|
| E8 / kiểm che khuất | 14 lỗi, script bắt 0/14 | DX-01 — R-T045-01 |
| E6/E5 / kiểm có vật và vật thiếu | 9 E6 + 3 E5; R_PTS bắt 1/9 E6 | DX-02 — R-T045-02 |
| E1 / hướng đầu | 3 lỗi nặng; R_AXIS khớp 1/3 | DX-03 — R-T045-03 |
| Cờ E2 / nền ước lượng | 86 cờ; 0 E2 đã xác nhận, recall=null | DX-04 — R-T045-04 |
| E3 và kiểm lớp trước sửa kích thước | 5 E3 chưa sửa; R_SIZE khớp 5/5 | DX-05 — R-T045-05 kèm Bảng 4.3 |

cr_form.csv có 5 đề xuất, tất cả trạng thái cho_duyet; chưa có người duyệt. Giữ nguyên guideline v0 và checks.py hiện tại. Chỉ đưa đề xuất đã được coach duyệt vào guideline_v1.md, ghi mã DX trong changelog và kiểm lại script tương ứng. Các mục tiêu ở CR là kỳ vọng cần đo, không phải kết quả vòng 2 đã đạt.

## Kết luận từ script và thứ tự xử lý

1. Recall hiện tại 7/31=22.58%; precision tối thiểu theo audit 7/137=5.11%. Ba E5 ngoài mẫu theo hộp; 130 cờ chưa khớp không đồng nghĩa 130 cờ nhầm.
2. R_SIZE bắt 5/5 E3 đã xác nhận nhưng cả 5 chưa sửa. Ưu tiên đưa chúng vào danh sách xử lý vòng 2; giữ nguyên snapshot vòng 1. Kết quả 5/5 dựa trên cùng tiêu chí Bảng 4.3 nên không thay đánh giá Gold.
3. Hướng đảo 180 độ, vật thiếu và che khuất cần camera/quét frame: R_AXIS không biết dấu đầu/đuôi; E8 bắt 0/14; E5 cần quan sát ngoài các hộp đã có. Không giao toàn bộ cổng QC cho script.
4. L1 #7518 đã sửa yaw nhưng bản K2 có 0 điểm trong hộp; chỉ hướng đã được xác nhận. Vị trí/tâm vẫn cần CVAT và nằm trong danh sách chờ, không tự ghi E6/E7 hay gây thêm khi chưa đủ chứng cứ.

## Việc cần chốt trước vòng 2

- [ ] Mỗi thành viên chốt một dòng hành động/chỉ số/mục tiêu trên cơ sở so sánh không đổi.
- [ ] Guideline owner gửi 5 CR; ghi quyết định coach cho từng CR, tối thiểu một CR được duyệt theo yêu cầu lab.
- [ ] Ghi đơn đổi yêu cầu của coach; lập guideline v1 và lịch đổi K1/K2, rồi chuẩn hóa lại baseline nếu cần.
- [ ] Xử lý/phân xử các mục chờ trên CVAT; mọi cờ bàn giao có lý do sửa/giữ/chờ. Không cộng các mục chờ vào audit xác nhận.
- [ ] Sau vòng 2, ghi tử/mẫu số và kết quả vào member_report_v1.md; chưa có dữ liệu để khẳng định cải thiện ngay lúc này.

Báo cáo này là phản hồi nghề nghiệp theo bằng chứng; không dùng để xếp hạng thành viên.
