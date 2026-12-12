# Tờ trả lời Lab 11 · Phần B

> Thay mỗi `…` bằng câu trả lời. Giữ nguyên phần chữ trước dấu `:` vì máy chấm đọc theo nhãn. Số lấy từ `ket-qua/phan-b-*.md`, giữ đúng số chữ số thập phân trong file.

## 0 · Đăng ký trước (điền và commit TRƯỚC khi chạy `scripts/kiem_dinh.py`)

| Câu | H0 | H1 | α | Một phía hay hai phía |
|---|---|---|---|---|
| PSI tháng t | Hồ sơ tháng t là mẫu cùng phân phối với dữ liệu kiểm định (thống kê: PSI lớn nhất trong 4 đặc trưng) | Phân phối đầu vào tháng t đã đổi | 0,01 | Một phía (PSI lớn) |
| Đặc trưng × tháng | Đặc trưng đó trong tháng đó phân phối như lúc kiểm định | Phân phối khác | 0,05 (kèm Bonferroni và Benjamini–Hochberg) | Một phía (chi bình phương lớn) |
| Tỷ lệ duyệt theo thời gian | Tỷ lệ đề xuất duyệt giữ ở mức của T1–T2 | Tỷ lệ đã tăng hoặc giảm | CUSUM k = 0,5, h = 5 (ARL0 ≈ 465 mỗi phía) | Hai phía |
| DI giới tính tháng t | DI = 0,80 | DI khác 0,80 | 0,05 (khoảng tin cậy 95%) | Hai phía |

## 1 · PSI dưới H0

- Phân vị 99 của PSI lớn nhất dưới H0: 0.019 (từ 2.000 mẫu bootstrap với n = 800; phân vị 99 riêng từng đặc trưng là 0.017, 0.014, 0.017, 0.012).
- Các tháng bác bỏ H0 ở α đã đăng ký: T3, T4, T5, T6 (cả bốn tháng có p bootstrap = 0.0005 < 0.01; T1 có p = 0.1059 và T2 có p = 0.3018 nên không bác bỏ H0).
- Ở n = 800, ngưỡng 0,10 khắt khe hay lỏng so với phân phối không, vì sao: Lỏng so với phân phối không. Phân vị 99 của PSI lớn nhất dưới H0 chỉ là 0.019 (lớn nhất trong 2.000 lần bootstrap chỉ là 0.029), nên ngưỡng kinh nghiệm 0.10 cao hơn phân vị 99 hơn 5 lần; vì không gắn với cỡ mẫu và sai lầm loại I, ngưỡng 0.10 ở n = 800 bỏ qua các thay đổi phân phối có ý nghĩa thống kê dưới 0.10 (dù giúp tránh báo động vì dịch chuyển quá nhỏ về mặt nghiệp vụ).
- (Không chấm điểm) Ngưỡng χ² hệ số 1/N có khớp p99 bootstrap không? Vì sao hệ số là 1/N chứ không phải 1/M + 1/N: Khớp hoàn toàn ở cả 4 đặc trưng: χ² 99% hệ số 1/N lần lượt là 0.017, 0.014, 0.017, 0.012, trùng khít với p99 bootstrap (0.017, 0.014, 0.017, 0.012), còn ngưỡng Bonferroni 99.75% của 1/N là 0.015–0.021 sát với 0.019. Dùng hệ số 1/N vì bootstrap giữ cố định phân phối gốc M = 977 và chỉ rút mẫu lại cho tháng vận hành N = 800; hệ số 1/M + 1/N chỉ đúng khi cả hai tập đều là mẫu ngẫu nhiên độc lập (dùng sai làm ngưỡng lệch lên gần gấp đôi: 0.021–0.030).
- T4 và T6 đều có p bootstrap nhỏ nhất có thể, vậy hai tháng nghiêm trọng như nhau không, vì sao: Không, vì p-value không đo độ lớn hay bản chất tác động. Cả hai đều chạm sàn 0.0005 do giới hạn 2.000 mẫu bootstrap, nhưng về trôi đầu vào T4 có PSI lớn nhất 1.286 ở điểm bài kiểm tra (trôi khái niệm nặng do đổi đề B TD-03 làm tỷ lệ khớp rơi còn 0.57), còn T6 có PSI lớn nhất chỉ 0.173 ở số năm kinh nghiệm (ngang T5 0.182); ngược lại T6 nghiêm trọng ở khía cạnh thay đổi không duyệt (ngưỡng đổi từ 0.50 lên 0.58 làm DI sụt còn 0.62 và lật 84 quyết định). Vì vậy luôn phải báo cáo độ lớn và nguyên nhân kèm theo p-value.

## 2 · Đa kiểm định

- Số báo động chưa hiệu chỉnh / Bonferroni / BH: 6/24 / 5/24 / 5/24 (6 báo động chưa hiệu chỉnh ở α = 0.05; 5 sau Bonferroni với p ≤ 0.00208; 5 sau Benjamini–Hochberg ở FDR 0.05).
- Ô bị loại sau hiệu chỉnh: T5 × Loại xe (χ² = 7.0, bậc tự do 2, p = 3.06e-02).
- Vì sao ô đó nhiều khả năng là báo động sai: Khi chạy 24 phép kiểm ở α = 0.05, ngay dưới H0 đã kỳ vọng 1.2 báo động sai và xác suất có ít nhất một báo sai là 0.71. Giá trị p = 3.06e-02 chỉ sát 0.05, lớn hơn rất nhiều ngưỡng Bonferroni (0.00208) lẫn 5 ô trôi thật (đều có p ≤ 1.49e-15), và nhật ký thay đổi tháng 5 (TD-04 quy đổi điểm, TD-05 hợp tác Hội Nữ lái xe) không có thay đổi nào về loại xe.

## 3 · CUSUM

- Điểm bắt đầu ước lượng của thay đổi ở T4 (mã quyết định): Q02406 (lần báo 3 phía tăng tại Q02421, tháng bắt đầu T4, nối với TD-03 đổi sang đề B).
- Điểm bắt đầu ước lượng của thay đổi ở T6 (mã quyết định): Q04107 (lần báo 5 phía giảm tại Q04116, tháng bắt đầu T6, nối với thay đổi không duyệt đổi ngưỡng từ 0.50 sang 0.58).
- Báo động không nối được với thay đổi nào trong nhật ký: Lần báo 1 phía giảm ở T2 (báo tại Q01503, ước lượng điểm bắt đầu Q01494); giai đoạn T1–T2 ổn định, nhật ký thay đổi không có dòng nào và cột ngưỡng vẫn giữ 0.50.
- Giải thích bằng ARL0: Với CUSUM hai phía k = 0.5, h = 5.0, độ dài chạy trung bình khi quá trình ổn định là ARL0 ≈ 465 quan sát mỗi phía (tương đương trung bình ≈ 232 quan sát có một báo động sai ở một trong hai phía). Trên 1.600 quyết định ổn định của T1–T2 và 4.800 quyết định cả kỳ, việc xuất hiện báo động sai như Q01503 ở T2 là bình thường, nên mọi báo động CUSUM phải đối chiếu với nhật ký thay đổi và cấu hình vận hành mới thành bằng chứng.

## 4 · Lực kiểm định của DI

- Các tháng có KTC 95% không chứa 0,80: T4 (DI = 0.99, KTC 95% [0.91, 1.00] nằm trên 0.80) và T6 (DI = 0.62, KTC 95% [0.50, 0.75] nằm hoàn toàn dưới 0.80). Các tháng T1, T2, T3, T5 đều có KTC 95% chứa 0.80.
- Số ứng viên nữ cần để phát hiện DI = 0,80: 362 ứng viên nữ (cận dưới ở kiểm định một phía α = 0.05, lực 0.80, p_nam = 0.59, p_nữ = 0.474; tương đương gộp khoảng 4 tháng khi có ≈ 100 ứng viên nữ/tháng).
- Nhóm đề xuất giám sát DI thế nào cho Ủy ban: Không kết luận "đạt" chỉ từ DI một tháng khi n nữ ≈ 100 vì KTC 95% quá rộng và thiếu lực kiểm định. Đề xuất cơ chế hai tầng: (1) báo cáo hằng tháng DI kèm n nữ và KTC 95% bootstrap để phát hiện ngay cú sụt mạnh (DI ≤ 0.70 chỉ cần 99 nữ là đủ lực trong 1 tháng, như T6); (2) đồng thời giám sát DI trên cửa sổ trượt 3–4 tháng (hoặc lũy kế cho đủ ≥ 362 ứng viên nữ) để đủ lực phát hiện sụt giảm quanh ngưỡng 0.80, và khi KTC chứa 0.80 thì ghi rõ "chưa đủ bằng chứng" thay vì "đạt".

## 5 · Monitoring theatre

- Các đoạn có lỗi (số, cách nhau dấu phẩy): 1, 3, 5, 6, 8, 10
- Lý do, mỗi đoạn một câu:
  - 1 — Gộp chung 4.800 quyết định của cả sáu tháng thành một PSI duy nhất che lấp trôi mạnh ở từng tháng riêng lẻ (như T4 PSI 1.286 và T3/T5/T6 PSI 0.17–0.18).
  - 3 — Chạy 40 kiểm định mỗi tháng (240 phép trong 6 tháng) ở α = 0.05 mà không hiệu chỉnh đa kiểm định tất yếu sinh trung bình 2 báo động sai mỗi tháng dưới H0, nên khuyến nghị huấn luyện lại ngay là sai.
  - 5 — Kết luận bản cập nhật cải thiện công bằng khi DI tăng từ 0.91 ở T1 (KTC [0.75, 0.99]) lên 0.99 ở T3 (KTC [0.79, 1.00]) là nhầm nhiễu lấy mẫu cỡ nhỏ với tác động nhân quả thật.
  - 6 — Chọn ngưỡng PSI 0.25 sau khi đã xem đủ sáu tháng để chỉ đúng một tháng vượt là đặt ngưỡng hậu kiểm (HARKing), phá vỡ đăng ký trước và che giấu cảnh báo của các tháng khác.
  - 8 — Khẳng định độ chính xác tháng 6 giữ nguyên chỉ vì đầu vào không vượt ngưỡng bỏ qua trôi khái niệm và thay đổi cấu hình không duyệt (như ngưỡng 0.58 ở T6).
  - 10 — Coi p = 0.03 của loại xe tháng 5 là bằng chứng mạnh để dừng mô hình vừa bỏ qua hiệu chỉnh đa kiểm định (ô này bị cả Bonferroni và BH loại) vừa đánh đồng p-value với độ lớn và mức độ nghiêm trọng thực tế.

## 6 · Bài đọc Epic (không chấm điểm)

- Bảng 2×2 (TP, FP, FN, TN): TP = 843, FP = 6.128, FN = 1.709, TN = 29.775 (trên tổng 38.455 lượt nhập viện, 2.552 ca nhiễm khuẩn huyết và 6.971 lượt cảnh báo).
- Độ nhạy / PPV / độ đặc hiệu / số cảnh báo cho một ca thật: Độ nhạy 0.330 (33.0%) / PPV 0.121 (12.1%) / độ đặc hiệu 0.829 (82.9%) / 8.27 cảnh báo cần xem để bắt một ca thật.
- Vì sao nhãn khởi phát theo can thiệp làm AUC phát triển cao hơn: Định nghĩa thời điểm khởi phát dựa vào lúc bác sĩ can thiệp (chỉ định cấy máu, dùng kháng sinh, mã ICD-9) gây rò rỉ nhãn vì các biến lâm sàng trước đó đã phản ánh nghi ngờ của chính bác sĩ, khiến mô hình học cách đoán phản ứng của bác sĩ và cho AUC cao giả tạo lúc phát triển.
- Một lý do AUC theo khung giờ bị lệch: Bệnh nhân nằm viện dài ngày tạo ra rất nhiều khung giờ âm tính dễ phân biệt làm thổi phồng số âm tính thật và hạ thấp FPR, kéo AUC theo khung giờ cao hơn năng lực thực tế trên từng lượt nhập viện.
- Giai đoạn COVID hiện ra ở kiểm định nào: Hiện rõ nhất ở CUSUM theo dõi tỷ lệ cảnh báo theo thời gian (tương tự Mục 3, phát hiện bước nhảy tỷ lệ đầu ra khi chưa có nhãn) và kiểm định trôi phân phối đầu vào PSI/chi bình phương (Mục 1–2) do cơ cấu bệnh nhân nhập viện thay đổi đột ngột.

## 7 · Epic và COVID (không chấm điểm)

- KTC 95% hiệu tỷ lệ tuần +21 so với −21: Tỷ lệ cảnh báo tăng từ 0.0938 (tuần −21, 953/10.159) lên 0.2055 (tuần +21, 1.363/6.634), hiệu tỷ lệ là +0.1116, KTC 95% là [0.1004, 0.1229] (không chứa 0).
- Tuần CUSUM báo động: Lấy 6 tuần đầu (−56 đến −21, p0 = 0.0899) làm nền với k = 0.5, h = 5, CUSUM một phía báo động ở tuần +7 (S = 8.32 > 5 theo z nhị thức từ p0; hoặc tuần +14 với S = 18.52 > 5 nếu dùng độ lệch chuẩn mẫu 6 tuần nền), khớp với việc Michigan Medicine tạm dừng cảnh báo vào tháng 4/2020 ngay sau khi làn sóng COVID đầu tiên tăng mạnh.
- Bệnh-nhân-ngày không độc lập làm p-value thật lớn hơn hay nhỏ hơn: Lớn hơn con số tính theo giả định độc lập, vì một bệnh nhân nằm nhiều ngày tạo tương quan dương làm cỡ mẫu hiệu dụng nhỏ hơn, sai số chuẩn thực tế lớn hơn và KTC rộng hơn.
- Trôi đầu vào hay trôi khái niệm, kết luận được gì khi chưa có nhãn: Có cả trôi đầu vào (số bệnh nhân giảm 35%, bệnh nhân nhập viện chủ yếu là ca hô hấp/COVID nặng) lẫn trôi khái niệm (triệu chứng COVID trùng với dấu hiệu sinh tồn của sepsis nhưng bệnh cảnh khác). Khi chưa có nhãn sepsis, chưa kết luận được độ nhạy sụt giảm bao nhiêu nhưng đã đủ bằng chứng vận hành về nguy cơ quá tải/mệt mỏi cảnh báo để kích hoạt rà soát hoặc tạm dừng cảnh báo.

## 8 · Suy luận ngược EEOC (không chấm điểm)

- Quy tắc 4/5 là sàng lọc hay kiểm định: Là ngưỡng sàng lọc ban đầu chứ không phải phép kiểm định thống kê; như Mục 4 cho thấy, ở n nữ ≈ 100/tháng KTC 95% rất rộng (T5 DI = 0.83 nhưng KTC [0.71, 0.96] vẫn chứa 0.80), phù hợp với §1607.4(D) cũ rằng chênh lệch trên số nhỏ thiếu ý nghĩa thống kê chưa đủ kết luận tác động bất lợi.
- Rủi ro còn lại nếu bỏ báo cáo DI: Trách nhiệm pháp lý về tác động bất lợi theo Title VII và án lệ vẫn còn nguyên, cùng nghĩa vụ kiểm toán/giám sát bắt buộc của NYC Local Law 144 và EU AI Act (Điều 72, Phụ lục III điểm 4 từ 2/12/2027), cũng như mất cảnh báo sớm khi xảy ra sự cố nặng như T6 (DI rơi xuống 0.62).
- Câu gửi Ủy ban: CaseCo giữ DI = 0.80 làm ngưỡng sàng lọc nội bộ đi kèm bắt buộc với KTC 95% bootstrap và cửa sổ gộp đủ lực kiểm định (≥ 362 ứng viên nữ) để chủ động tuân thủ Title VII, NYC Local Law 144, EU AI Act Điều 72 và phát hiện sớm tác động bất lợi thay vì phụ thuộc vào một ngưỡng hành chính đơn lẻ.
