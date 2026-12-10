# Script report · Vòng 1 · Nhóm T045

## Kết quả

Đã chạy 6 luật trên 10 snapshot T/K1 của L1–L5, gồm 926 lượt hộp trong 50 m. Không dùng K2, r0 hoặc Gold làm đầu vào suy luận.

- Recall đối chiếu audit: **7/31 = 22.58%**.
- Precision tối thiểu theo audit: **7/137 = 5.11%**.
- Audit có 34 dòng; 31 dòng có hộp trong snapshot trước kiểm. Ba E5 không có hộp/ID trước kiểm nên được script_eval.py ghi `audit_ngoai_mau={"E5":3}`, không đưa vào mẫu số recall.
- 137 cờ là các khóa (snapshot, frame, ID, mã lỗi) duy nhất; không phải 137 hộp hoặc 137 lỗi thật. Một lỗi xuất hiện ở T và K1 được xem là hai cơ hội kiểm riêng.

## Các luật

| Luật | Căn cứ | Mã | Điều kiện và giới hạn |
|---|---|---|---|
| R_DAY | R-T045-04 | E2 | Đáy lệch nền ước lượng >0.30 m; cần kiểm Side. |
| R_SIZE | Bảng 4.3/E3 | E3 | Một chiều ngoài khoảng lớp với dung sai ±15%. |
| R_PTS | R-T045-02 | E6 | Ít hơn 5 điểm trong hộp; kiểm camera trước khi kết luận hộp ma. |
| R_CLASS_CAR_TRUCK | R-T045-05 | E4 | Car dài >5.3 m hoặc cao >2.1 m; đối chiếu lớp/kích thước. |
| R_DUPLICATE | E6; ví dụ T4 | E6 | Hai hộp cùng lớp có BEV-IoU >0.30 và chồng cao ≥50%; gắn cờ hộp yếu hơn. |
| R_AXIS | R-T045-03 | E1 | Trục điểm PCA lệch yaw >30°; không phân biệt đầu/đuôi 180°. |

Ba luật đầu giữ logic starter. Ba luật mới là R_CLASS_CAR_TRUCK, R_DUPLICATE, R_AXIS. Ngưỡng PCA (≥20 điểm, tỉ số trị riêng ≥4), chồng chiều cao và tie-break chỉ là cơ chế gắn cờ để kiểm; không thay tiêu chí nghiệm thu của guideline.

Các luật chỉ nhận hộp và LiDAR của snapshot đang kiểm. Audit chỉ được dùng sau suy luận để đo. Không hard-code frame, ID, mã lỗi từ audit hoặc nhãn sửa ở K2.

## Theo mã lỗi

| Mã | Audit đo được | Cờ duy nhất | Khớp | Recall | Precision tối thiểu |
|---|---:|---:|---:|---|---|
| E1 | 3 | 18 | 1 | 1/3 = 33.33% | 1/18 = 5.56% |
| E2 | 0 | 86 | 0 | 0/0 = null | 0/86 = 0.00% |
| E3 | 5 | 22 | 5 | 5/5 = 100.00% | 5/22 = 22.73% |
| E4 | 0 | 2 | 0 | 0/0 = null | 0/2 = 0.00% |
| E6 | 9 | 9 | 1 | 1/9 = 11.11% | 1/9 = 11.11% |
| E8 | 14 | 0 | 0 | 0/14 = 0.00% | 0/0 = null |

`null` giữ đúng nghĩa mẫu số bằng 0: E2/E4 chưa có dòng audit đã xác nhận; E8 không có cờ vì script không suy tỷ lệ che khuất từ CSV. E5 nằm ngoài mẫu đối chiếu theo hộp.

## Theo luật

| Luật | Cờ | Khớp | Recall trên audit cùng mã | Precision tối thiểu |
|---|---:|---:|---|---|
| R_DAY | 86 | 0 | 0/0 = null | 0/86 = 0.00% |
| R_SIZE | 22 | 5 | 5/5 = 100.00% | 5/22 = 22.73% |
| R_PTS | 9 | 1 | 1/9 = 11.11% | 1/9 = 11.11% |
| R_CLASS_CAR_TRUCK | 2 | 0 | 0/0 = null | 0/2 = 0.00% |
| R_DUPLICATE | 0 | 0 | 0/9 = 0.00% | 0/0 = null |
| R_AXIS | 18 | 1 | 1/3 = 33.33% | 1/18 = 5.56% |

R_DUPLICATE không có cờ trên bộ đo thật: precision là null, không phải 0%. Ca dương tính của luật này được kiểm bằng dữ liệu tự tạo, tách khỏi precision/recall.

## Phạm vi từng snapshot

| Snapshot | Lượt hộp | Cờ | Khớp audit |
|---|---:|---:|---:|
| r1_L1_K1.csv | 68 | 22 | 4 |
| r1_L1_T.csv | 73 | 25 | 1 |
| r1_L2_K1.csv | 62 | 16 | 0 |
| r1_L2_T.csv | 61 | 16 | 0 |
| r1_L3_K1.csv | 67 | 14 | 0 |
| r1_L3_T.csv | 69 | 14 | 0 |
| r1_L4_K1.csv | 81 | 10 | 2 |
| r1_L4_T.csv | 81 | 10 | 0 |
| r1_L5_K1.csv | 182 | 5 | 0 |
| r1_L5_T.csv | 182 | 5 | 0 |

## Ví dụ trên dữ liệu thật

| Snapshot / frame / ID | Quan sát | Kết luận |
|---|---|---|
| r1_L1_K1 / s01f19 / 7550 | Truck rộng 3.822491 m > 2.990 m sau dung sai | R_SIZE/E3 khớp audit |
| r1_L1_T / s01f30 / 7411 | R_PTS gắn cờ dưới 5 điểm; audit đã xác nhận đây là hộp ma và K1 xóa | R_PTS/E6 khớp audit |
| r1_L1_K1 / s01f56 / 7518 | R_AXIS gắn E1; audit có lỗi ngược đầu đã đối chiếu camera | Khớp theo mã; PCA không tự suy được đầu/đuôi 180° |

Đã chạy bev_viz.py trên 6 ca trong review_flags_r1.csv. Ảnh BEV/Side nằm ở local/kiem-tra-checks/bev/<snapshot>/, không đưa ảnh VF lên fork Public.

Ba cờ chưa khớp đã mở để đối chiếu: L4_T/s04f27/1070 (E2: nền ước lượng); L5_T/s05f14/19070 (E1: trục PCA); L2_T/s02f10/2891 (E4: Car/Truck theo kích thước). Chưa coi các cờ này là báo nhầm đã xác minh. Cần Side/camera, lớp và kích thước vật thật trước khi chốt.

## Hai ví dụ báo nhầm tự tạo — không nằm trong số đo

1. Vật Car thật trong ca thiết kế chỉ có 3 điểm sensor: R_PTS báo E6 dù vật tồn tại. Điều này chứng minh dưới 5 điểm chỉ là lý do kiểm camera.
2. Xe đúng yaw=0 chỉ có điểm ở mặt đầu: PCA theo bề rộng mặt đó và R_AXIS báo E1 nhầm. Cần ảnh đầu/đuôi hoặc cụm điểm đầy đủ hơn.

checks_synthetic_examples.json lưu 3 ca dương tính cho ba luật mới và 2 ca báo nhầm nói trên. tests/test_group_checks.py có 10 kiểm tra đã đạt, gồm biên dung sai, 4/5 điểm, trường hợp trùng/không trùng, bất biến xoay và hạn chế đảo đầu 180°. Ca tự tạo không được thêm vào audit hoặc các tử/mẫu số.

## Giới hạn và hành động cải thiện

- Precision 7/137 là cận dưới so với audit hiện có: 130 cờ chưa khớp không đồng nghĩa 130 báo nhầm. Ví dụ 5 hộp E3 đã xác nhận ở K1 cũng sai từ T, nhưng audit ghi lượt 3 nên cờ ở T chưa khớp.
- Audit có 5 E3 được bổ sung từ chính khoảng Bảng 4.3. Recall E3=5/5 phản ánh tính nhất quán với tiêu chí đó, không thay thế một đánh giá Gold độc lập.
- R_DAY tạo 86 cờ chưa có E2 đã xác nhận trong audit. Vành điểm thấp có thể là rãnh/lề hoặc đường dốc. Kiểm nền ngay cạnh vật và ghi quyết định trước khi đổi ngưỡng qua CR.
- R_AXIS chỉ bắt 1/3 E1 trong audit và không phân biệt hai hướng lệch 180°. Muốn kiểm ngược đầu chắc chắn phải bổ sung camera/bằng chứng đầu-đuôi; không dùng K2 làm đáp án cho detector.
- R_PTS bắt 1/9 hộp ma đã xác nhận. Tường/cây hoặc nhãn sai có thể vẫn chứa nhiều điểm, nên số điểm không thay thế kiểm vật thật.
- E8 còn 14 lỗi không bắt được: cần phần nhìn thấy/che khuất qua camera hoặc thông tin đầy đủ hơn, không suy bằng tần suất cờ trong audit.
- E5 thiếu vật cần quét frame/camera ngoài các hộp đã có. E7 cần tách cụm vật độc lập; tâm điểm nhìn thấy bị lệch do che khuất nên không dùng centroid đơn giản.
- Đây là phép đo trên bộ lab hiện có, không có tập hold-out độc lập. Không dùng kết quả này để tuyên bố chất lượng tổng quát hoặc tự động Release.

## Cách chạy lại

Chạy ở thư mục gốc repo bằng môi trường Python đã cài requirements. Lệnh theo ngay-24/lab-24.md:

```powershell
$vfData = "C:\Users\nguye\Downloads\Data-VF\Data-VF"
.\.venv\Scripts\python.exe -X utf8 ket-qua/checks.py ket-qua/snapshots/r1_L3_T.csv --data-vf "$vfData" --out ket-qua/flags.csv
.\.venv\Scripts\python.exe -X utf8 scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r1.csv --snapshots ket-qua/snapshots --schedule ket-qua/schedule.csv --data-vf "$vfData" --round 1 --flags-out ket-qua/flags_eval_r1.csv --out ket-qua/script_eval_r1.json
.\.venv\Scripts\python.exe -X utf8 scripts/bev_viz.py ket-qua/review_flags_r1.csv --snapshot ket-qua/snapshots/r1_L1_K1.csv --data-vf "$vfData" --checks ket-qua/checks.py --out local/kiem-tra-checks/bev/r1_L1_K1
.\.venv\Scripts\python.exe -X utf8 -m unittest discover -s tests -p test_group_checks.py -v
```

script_eval_r1.json giữ giá trị tỉ lệ làm tròn 3 chữ số theo tool gốc; các phần trăm trong báo cáo tính từ tử/mẫu số đầy đủ. script_run_manifest_r1.json lưu SHA256 mã nguồn, guideline, audit, lịch và 10 snapshot để truy nguồn. Lịch là bản tái dựng theo mã vai đã thống nhất; SEED gốc còn cần bổ sung vào session.md.
