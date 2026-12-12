# Báo cáo vòng đời DriverFast 2.0 · Lab 11

> Điền sau từng bước của Lab. Số liệu chép từ `ket-qua/`. Mã viết hoa chép đúng. Chạy `python3 scripts/kiem_vong_doi.py`.

## 1. Sổ đăng ký mô hình

- Phiên bản đang vận hành và 8 ký tự đầu của mã băm mô hình: 2.0, mã băm `2d8267ed`, ngưỡng duyệt 0.50.
- Lần chuyển giai đoạn bị cổng từ chối, và vì sao: `NHOM_PT` thử đưa thẳng từ `PHAT_TRIEN` sang `VAN_HANH`; cổng từ chối vì nhảy cóc giai đoạn, người phát triển tự duyệt, thiếu `EV-CN` và `EV-GS`, không có ghi chú.
- Ai duyệt đưa vào vận hành, dựa trên bằng chứng nào: Ủy ban Quản trị AI (`UB_AI`), dựa trên `EV-KD`, `EV-GS`, `EV-CN`; trước đó `CHU_HT` duyệt sang kiểm định với `EV-DS`, `EV-CB`, `EV-MC`.

## 2. Sáu tháng giám sát

- Tháng đầu tiên chạm ngưỡng dừng, và chỉ số nào: T4, gồm PSI đầu vào 1.29, tỷ lệ khớp 0.57 và lệch tỷ lệ duyệt 0.32.
- Tháng 4: nguyên nhân tìm thấy trong nhật ký thay đổi (ghi mã TD-..): TD-03, Phòng Đào tạo đổi bộ đề bài kiểm tra sang đề B mà không báo cho chủ mô hình; PSI điểm bài kiểm tra 1.29.
- Tháng 5: nhóm nào bị ảnh hưởng, con số nào cho thấy: ứng viên nữ mới vào nghề (TD-05). Số nữ tăng lên 283, 0.77 trong số đó có từ 2 năm kinh nghiệm trở xuống, tỷ lệ đề xuất duyệt nữ 0.47 so với nam 0.56, DI 0.83.

## 3. Điều tra tháng 6

- So với tháng 5, đầu vào có trôi thêm không (PSI hai tháng): không. PSI lớn nhất T5 là 0.18, T6 là 0.17, cùng đến từ số năm kinh nghiệm.
- Nguyên nhân tìm thấy bằng `tai_hien.py --thang T6`: cả 800 quyết định dùng ngưỡng 0.58 trong khi ngưỡng được duyệt là 0.50 (TD-01); nhật ký thay đổi không có dòng nào trong tháng 6. Đây là `THAY_DOI_KHONG_DUYET`.
- Số hồ sơ bị đề xuất khác đi, và nhóm nào chịu nhiều hơn: 84 hồ sơ (36 nữ, 48 nam), nhân viên vẫn duyệt 44 trong số đó. Tính theo tỷ lệ, nữ chịu nhiều hơn vì tháng 6 chỉ có 268 ứng viên nữ trên 800 hồ sơ.
- Thay đổi này lẽ ra phải qua ai, và phải ghi ở đâu: đây là thay đổi lớn của hệ thống cấp 3 nên phải qua `UB_AI`; ghi vào nhật ký thay đổi (một mã TD mới) và đăng ký lại cấu hình trong sổ đăng ký mô hình trước khi chạy.

## 4. Giám sát của con người

- Kiểu giám sát (TRONG_VONG hoặc TREN_VONG) và vì sao: TRONG_VONG, vì mỗi quyết định ảnh hưởng lớn tới việc làm của một người nên nhân viên tuyển dụng phải xem và ra quyết định cuối.
- Ai được đảo một đề xuất của mô hình: nhân viên tuyển dụng (`VH`), kèm lý do ghi vào nhật ký quyết định.
- Ai được dừng mô hình, trong bao lâu kể từ khi chạm ngưỡng dừng: `CHU_HT` hoặc `RR_AI`, trong vòng 1 ngày làm việc; báo `UB_AI` cùng ngày.
- Tỷ lệ đảo đề xuất tháng 1 và tháng 4, và nó cho biết gì: 0.29 ở T1 và 0.43 ở T4. Nhân viên đảo nhiều hơn hẳn khi đổi sang đề B, tức là đề xuất lệch khỏi phán đoán của người. Nhân viên thấy đề xuất trước khi quyết định nên con số này có thể thấp hơn mức lệch thật.
- Tiêu chí huấn luyện lại và tiêu chí ngừng dùng: huấn luyện lại khi trôi kéo dài từ 2 tháng, đã biết nguyên nhân và có nhãn mới; phiên bản mới đi lại từ G2. Ngừng dùng khi mục đích không còn, dữ liệu không còn được phép dùng, hoặc sau 2 lần sửa vẫn vượt ngưỡng dừng.

## 5. Đề xuất cho Ủy ban

- Đề xuất (TIEP_TUC, TIEP_TUC_CO_DIEU_KIEN, TAM_DUNG hoặc KHOI_PHUC): TAM_DUNG
- Ba việc phải làm, mỗi việc có người chịu và hạn: (1) `CHU_HT` tạm dừng đề xuất, chuyển xét thủ công, đưa ngưỡng về 0.50 và xét lại 84 hồ sơ, hạn 5 ngày làm việc; (2) `RR_AI` cùng `KT_NB` tìm ai đổi ngưỡng và khóa cấu hình vận hành chỉ nạp ngưỡng đã duyệt, hạn 2 tuần; (3) `KD` kiểm định lại công bằng cho ứng viên nữ mới vào nghề trước khi mở lại, vì ở ngưỡng 0.50 DI tháng 6 vẫn là 0.76 (`ket-qua/di-at-approved-threshold.md`), hạn 1 tháng.

## 6. Đối chiếu ca thật

> Đọc `ngay-11/ca-that.md` và nguồn gốc trong đó. Số lấy từ văn bản gốc (lệnh SEC, báo cáo NYDFS, SR 11-7), không lấy từ báo chí.

- Knight Capital: loại sự cố theo mã của lab, và tháng DriverFast giống nhất: `THAY_DOI_KHONG_DUYET`, giống T6. Một máy chủ trong tám không được chép code mới, không có người thứ hai soát việc triển khai (lệnh SEC, đoạn 15).
- Knight Capital: số email cảnh báo gửi trước giờ mở cửa, và vì sao không ai dừng hệ thống: 97 email, từ khoảng 8:01. Chúng không được thiết kế làm cảnh báo hệ thống và nhân viên thường không đọc khi nhận (lệnh SEC, đoạn 19).
- Apple Card: số hồ sơ NYDFS phân tích, và kết luận (VI_PHAM hoặc KHONG_VI_PHAM): gần 400.000 người nộp đơn ở New York; KHONG_VI_PHAM (báo cáo NYDFS 3/2021, mục III.a).
- SR 11-7: ba thành phần của thẩm định mô hình: đánh giá tính hợp lý về khái niệm, giám sát liên tục (gồm kiểm quy trình và đối sánh), phân tích kết quả (gồm back-testing).
- SR 11-7: chỉ số nào trong `nguong.csv` đóng vai phân tích kết quả, và giới hạn của nó khi nhãn về muộn: `TY_LE_KHOP` gần nhất, vì so đề xuất với quyết định cuối. Đó mới là quyết định của người, chưa phải kết quả thật (tài xế có lái an toàn không), lại bị đề xuất của mô hình ảnh hưởng. SR 11-7 yêu cầu bổ sung chỉ số cảnh báo sớm và theo dõi xu hướng trong lúc chờ đủ kết quả.
