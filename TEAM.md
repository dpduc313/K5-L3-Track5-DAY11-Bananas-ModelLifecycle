# TEAM · Track 5 · Day 11

- **Tên nhóm:** Bananas
- **Lớp:** K5 · L3A
- **Nhóm đọc chéo ma trận kiểm soát của chúng tôi:** Chưa được phân

## Thành viên

Trên fork công khai, dùng tên GitHub và để trống họ tên, MSSV (nhóm thống nhất ghi thống nhất theo bảng thành viên Ngày 9–10). Ghi phần việc ở Lab 11 và capstone vào cột Phân công.

| STT | Tên GitHub | Họ và tên | MSSV | Phân công |
|---:|---|---|---|---|
| 1 | dpduc313 | Đậu Phúc Đức | 2A202603580 | Lab 11 Phần A bước 1–6 (đăng ký DriverFast 2.0, 6 tháng giám sát, điều tra T6, giám sát con người, đối chiếu ca thật Knight Capital/Apple Card/SR 11-7, `bao-cao-vong-doi.md`, `lab-11.md`) và đăng ký trước Phần B Mục 0 (`3752557`) |
| 2 | thangdktd | Nguyễn Hồng Thắng | 2A202603829 | Hoàn thiện 3 chu trình Ngày 11 (`ngay-11/cong-phe-duyet.csv`, `ngay-11/tai-hien.csv`, `ngay-11/nguong.csv` — commit `d39fb5c`) |
| 3 | VOX304 | Võ Công Minh | 2A202603520 | Đối chiếu nền Charter Ngày 2–10, rà soát khung 3 tuyến và kết nối quản trị vòng đời với Checkpoint 2–3 |
| 4 | vinhnk2753-blip | Nguyễn Khánh Vinh | 2A202603390 | Hoàn thiện trọn bộ Lab 11 Phần B (`kiem_dinh.py tat-ca`, 4 tệp `ket-qua/phan-b-*.md`, `ngay-11/lab-11-phan-b/tra-loi.md` Mục 1–8), Phần C điểm thưởng (`nang_cao.py tat-ca`, `ngay-11/lab-11-phan-c/tra-loi.md`), Capstone Ngày 11 (`ma-tran-kiem-soat.csv`, `charter-v0.md` Ngày 2–11), `TEAM.md` và tự kiểm `labkit --phan-b --capstone` |
| 5 | congcoderht | Trương Việt Công | | Rà soát trước khi nộp: đối chiếu quyết định điều tra ở tháng 3 và tạm dừng ở tháng 4 trong báo cáo với số liệu giám sát và ngưỡng đã đặt. |

## Vai trong ba chu trình và Lab 11

Vai đổi sau mỗi chu trình: **Người gõ** (sửa file CSV, JSON, Markdown), **Người đọc** (đọc to dữ liệu, bản tóm tắt, đối chiếu số với `ket-qua/`, giữ giờ), **Người chạy** (chạy script, ghi kết quả vào `ngay-11/lab-11.md`).

| Phần | Người gõ | Người đọc | Người chạy |
|---|---|---|---|
| Chu trình 1 · Cổng và bằng chứng | @thangdktd | @dpduc313 | @VOX304 |
| Chu trình 2 · Tái hiện quyết định | @thangdktd | @vinhnk2753-blip | @dpduc313 |
| Chu trình 3 · Ngưỡng | @thangdktd | @VOX304 | @vinhnk2753-blip |
| Lab 11 | @dpduc313, @vinhnk2753-blip | @thangdktd, @VOX304 | @dpduc313, @vinhnk2753-blip |

## INDIVIDUAL

Mỗi bạn sao chép mục dưới đây và ghi một việc cụ thể mình đã làm cùng một điều mình học được.

### @dpduc313

- Việc đã làm: Thực hiện Lab 11 Phần A bước 1–6 (đăng ký mô hình 2.0 qua cổng kiểm định và vận hành, chạy giám sát 6 tháng, điều tra thay đổi ngưỡng `0.58` không duyệt ở T6, viết `bao-cao-vong-doi.md` gồm đối chiếu ca thật Knight Capital, Apple Card, SR 11-7, `lab-11.md`) và đăng ký trước Phần B Mục 0 trước khi chạy kiểm định.
- Điều học được: Nhật ký quyết định kết hợp sổ đăng ký mô hình là vết kiểm toán duy nhất giúp bắt ra thay đổi cấu hình không duyệt (như ngưỡng `0.58` ở T6 khi PSI đầu vào vẫn chỉ `0.17`), và ngay cả ở ngưỡng đã duyệt `0.50` thì DI tháng 6 vẫn là `0.76` nên cần kiểm định lại công bằng trước khi mở lại.

### @thangdktd

- Việc đã làm: Hoàn thiện ba chu trình mở đầu Ngày 11 gồm ma trận 5 cổng phê duyệt (`cong-phe-duyet.csv`), phân tích 8 hiện vật tái hiện quyết định (`tai-hien.csv`) và đặt 4 ngưỡng giám sát ban đầu (`nguong.csv`).
- Điều học được: Để tái hiện đúng một quyết định trong quá khứ cần đúng phiên bản mô hình, cấu hình ngưỡng và dữ liệu tại thời điểm quyết định — mô hình hôm nay hay hồ sơ đã cập nhật sau đó không dùng để chứng minh được.

### @VOX304

- Việc đã làm: Chuẩn bị nền Charter từ fork Ngày 10 và đối chiếu sự nhất quán của bộ máy ba tuyến, quyền dừng mô hình và chu kỳ thẩm định lại giữa Chính sách AI Ngày 9, Model Card Ngày 10 và Ma trận kiểm soát vòng đời Ngày 11.
- Điều học được: Phân tách nhiệm vụ ở từng cổng vòng đời (nhóm phát triển xây, chủ dữ liệu duyệt dữ liệu, tuyến 2 kiểm định độc lập, Ủy ban duyệt triển khai và có quyền dừng) ngăn mô hình chạy chệch cấu hình hoặc tự ký duyệt như bài học Knight Capital.

### @vinhnk2753-blip

- Việc đã làm: Chạy và đối chiếu trọn bộ Lab 11 Phần B (PSI bootstrap vs χ², đa kiểm định Bonferroni/BH, CUSUM, lực kiểm định DI, bắt 6 lỗi monitoring theatre, bài đọc Epic/COVID và EEOC) cùng Phần C điểm thưởng (CBPE, split conformal, ký số cấu hình OMS/HMAC); hoàn thiện ma trận kiểm soát vòng đời `capstone/khung-ai/ma-tran-kiem-soat.csv`, chép và bổ sung `## Vòng đời mô hình` vào `capstone/van-hanh/charter-v0.md`, cập nhật `TEAM.md` và chạy tự kiểm toàn diện.
- Điều học được: Kiểm định giả thuyết giúp tách tín hiệu thật khỏi nhiễu lấy mẫu (loại báo động sai `T5 × Loại xe`, giải thích báo động sai CUSUM T2 bằng `ARL0 ≈ 465`, tính đủ lực cần `362` nữ cho DI `0.80`), trong khi kỹ thuật CBPE/conformal đều suy yếu dưới trôi khái niệm (T4) còn ký số cấu hình chặn đứng thay đổi không duyệt (T6) ngay trước khi chạy.

### @congcoderht

- Việc đã làm: Đối chiếu số liệu trong `ket-qua/theo-doi.csv` với ngưỡng của nhóm và nhật ký giám sát. Ở T3, PSI số năm kinh nghiệm là 0.17, nằm giữa ngưỡng cảnh báo 0.10 và ngưỡng dừng 0.25, nên quyết định điều tra phù hợp. Ở T4, PSI điểm bài kiểm tra lên 1.29 và tỷ lệ khớp giảm còn 0.57, thấp hơn ngưỡng dừng 0.60, nên nhóm tạm dừng mô hình.
- Điều học được: Khi thấy PSI tăng, mình cần xem đặc trưng nào thay đổi và kiểm tra tỷ lệ khớp. Ở T3, chiến dịch tuyển tài xế mới làm thay đổi phân bố số năm kinh nghiệm. Ở T4, việc đổi đề thi làm thay đổi ý nghĩa của điểm số và đề xuất của mô hình ít khớp với quyết định của người duyệt hơn.
