# Ghi chép Lab 11

> Người chạy ghi. Mỗi câu hai đến bốn câu văn, dùng số từ `ket-qua/`.

## Ba câu

- Tháng 3 và tháng 4 đều có PSI cao. Vì sao nhóm xử lý hai tháng khác nhau: T3 PSI 0.17 ở số năm kinh nghiệm là do chiến dịch tuyển người mới (TD-02); người nộp đổi nhưng ý nghĩa của đặc trưng không đổi và tỷ lệ khớp vẫn 0.69, nên nhóm điều tra. T4 PSI 1.29 ở điểm bài kiểm tra là do đổi sang đề B (TD-03); cùng một điểm không còn nghĩa như cũ, tỷ lệ khớp rơi còn 0.57, nên nhóm tạm dừng.
- Tháng 6 không có biểu đồ trôi nào giải thích được tỷ lệ duyệt giảm. Điều gì trong vết kiểm toán đã giải thích, và nếu không có sổ đăng ký thì sao: PSI T6 là 0.17, gần bằng T5 là 0.18, còn tỷ lệ đề xuất duyệt rơi từ 0.53 xuống 0.41. Nhật ký quyết định ghi ngưỡng 0.58 trong khi sổ đăng ký và TD-01 ghi 0.50, làm 84 hồ sơ bị đề xuất khác đi. Không có sổ đăng ký thì không có ngưỡng được duyệt để so, và 0.58 trông như cấu hình bình thường.
- Một ngưỡng nhóm đặt ở chu trình 3 mà sau Lab nhóm muốn sửa, và vì sao: nhóm muốn nâng ngưỡng cảnh báo tỷ lệ khớp từ 0.65 lên 0.68. T6 khớp 0.66 nên chỉ số này không bật đèn dù ngưỡng duyệt đã bị đổi, trong khi lúc kiểm định mô hình khớp 0.69. Ngưỡng mới chỉ áp dụng từ kỳ sau, không áp ngược để đổi mức các tháng đã xét.

## Nguồn đã kiểm lại

- SEC, lệnh Knight Capital Americas LLC, File No. 3-15570 (16/10/2013), đoạn 15 và 19: 97 email, lỗ hơn 460 triệu USD, phạt 12 triệu USD. https://www.sec.gov/litigation/admin/2013/34-70694.pdf
- NYDFS, Report on Apple Card Investigation (3/2021), mục III.a: gần 400.000 người nộp đơn, không thấy vi phạm luật cho vay công bằng. https://www.dfs.ny.gov/system/files/documents/2021/03/rpt_202103_apple_card_investigation.pdf
- Federal Reserve, SR 11-7 kèm Supervisory Guidance on Model Risk Management (4/4/2011), mục V. https://www.federalreserve.gov/boarddocs/srletters/2011/sr1107a1.pdf
- Trợ lý AI: Claude Code (Claude Sonnet 5.5) soạn nháp các mục Phần A; trong lượt hoàn thiện Phần B, Phần C và Capstone (`@vinhnk2753-blip`), trợ lý AI hỗ trợ tổng hợp tờ trả lời, ma trận kiểm soát và Charter Ngày 11 — mọi con số đều chạy trực tiếp từ `scripts/kiem_dinh.py`, `scripts/nang_cao.py` và đối chiếu khớp với `ket-qua/phan-b-*.md`, `ket-qua/phan-c-*.md`, `du-lieu/epic-covid-canh-bao.csv` cùng ba văn bản gốc trên.
