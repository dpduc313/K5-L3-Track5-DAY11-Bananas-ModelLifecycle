# Tờ trả lời Lab 11 · Phần C (thưởng, tối đa +10)

> Thay mỗi `…`. Giữ nguyên chữ trước dấu `:`. Số lấy từ `ket-qua/phan-c-*.md`, giữ đúng 3 chữ số thập phân.

## 1 · CBPE

- Tháng CBPE ước lượng lệch nhất: T4 (chênh ước lượng − thật = +0.214).
- Độ chính xác ước lượng và thật của tháng đó: Ước lượng 0.780, thật 0.566 (chênh +0.214).
- Giả định CBPE bị vi phạm và thay đổi nào trong nhật ký gây ra: Vi phạm giả định không có trôi khái niệm (và dữ liệu rơi ngoài vùng tham chiếu đã hiệu chỉnh) do TD-03 ở T4 — Phòng Đào tạo đổi bộ đề bài kiểm tra sang đề B mà không báo cho chủ mô hình, khiến cùng một điểm số không còn giữ nguyên xác suất đúng như ở T1.
- CBPE có bắt được thay đổi ngưỡng T6 không, vì sao: Không bắt được rõ ràng (ở T6 CBPE ước lượng 0.698 so với thật 0.664, chỉ chênh +0.034 và gần sát T5 0.711), vì đổi ngưỡng từ 0.50 lên 0.58 chỉ lật quyết định ở các hồ sơ vùng biên có xác suất quanh 0.50–0.58 nên giá trị p và 1 − p gần tương đương nhau, làm độ chính xác kỳ vọng của CBPE hầu như không đổi.

## 2 · Conformal

- q̂: 0.677 (giá trị đầy đủ 0.6767, hiệu chuẩn trên T1 với n = 800, α = 0.1).
- Tháng độ phủ thấp nhất và độ phủ: T4, độ phủ 0.741 (độ phủ Nam 0.754, độ phủ Nữ 0.657).
- Nhóm giới có độ phủ thấp hơn ngay cả ở T1: Nữ (T1 độ phủ Nữ 0.848 so với Nam 0.911, và Nữ thấp hơn Nam ở cả sáu tháng).
- Vì sao bảo đảm 90% không còn đúng ở tháng đó: Bảo đảm độ phủ ≥ 0.900 của split conformal chỉ đúng khi dữ liệu mới hoán đổi được (exchangeable) với dữ liệu hiệu chuẩn T1; ở T4, TD-03 (đổi sang đề B) tạo trôi khái niệm và trôi phân phối mạnh (PSI 1.286) phá vỡ giả định hoán đổi, đồng thời bảo đảm 90% chỉ là trung bình chung trên toàn tập chứ không bảo đảm cho từng nhóm con như nhóm Nữ.
- Tín hiệu nào của conformal có ngay khi chưa có nhãn: Số ca tập dự đoán hai nhãn `{DUYET, TU_CHOI}` (ca chuyển người xét) có ngay lúc ra quyết định; ở T4 số ca này giảm đột ngột còn 257 (so với 352–382 ở các tháng khác), báo hiệu mô hình tự tin quá mức bất thường trước cả khi nhãn về.

## 3 · Ký số

- Tháng bị từ chối chạy: T6 (ngưỡng trong nhật ký là 0.58, không khớp ngưỡng 0.50 đã ký trong tuyên bố).
- Số quyết định bị lật: 84 quyết định so với ngưỡng đã ký 0.50.
- Sửa ngưỡng trong file chữ ký thì kết quả là gì: Xác minh HMAC-SHA256 báo `SAI (tuyên bố bị sửa sau khi ký, hoặc sai khóa)` và hệ thống `TỪ CHỐI chạy` tất cả các tháng (T1–T6) vì chữ ký trên tuyên bố không còn hợp lệ.
- Một điểm OMS/Sigstore thật mạnh hơn HMAC của lab: OMS v1.0 / Sigstore dùng chữ ký bất đối xứng với chứng thư ngắn hạn (Fulcio) gắn định danh OIDC và ghi bắt buộc vào nhật ký minh bạch chỉ-ghi-thêm (Rekor), nên bên kiểm tra không cần giữ chung khóa bí mật (không thể tự giả mạo chữ ký như HMAC) và có vết kiểm toán công khai chống sửa lùi thời gian.

## 4 · Đề xuất cho Ủy ban

- Kết hợp ba kỹ thuật vào quy trình giám sát thế nào, mỗi kỹ thuật nói rõ giới hạn: Kết hợp thành ba lớp bổ trợ trong vòng đời hệ thống cấp 3: (1) dùng **ký số mô hình và cấu hình vận hành (OMS/Sigstore)** tại cổng G4 và khi nạp chạy thật để chặn ngay thay đổi không duyệt như T6 — giới hạn là không phát hiện được trôi dữ liệu hay trôi khái niệm từ bên ngoài như TD-03 ở T4; (2) dùng **dự đoán tuân thủ (ưu tiên Mondrian conformal hiệu chuẩn riêng cho Nam/Nữ)** trực tuyến để chuyển các ca `{DUYET, TU_CHOI}` cho nhân viên xét kỹ và theo dõi biến động tỷ lệ chuyển người trước khi có nhãn — giới hạn là bảo đảm độ phủ bị vỡ dưới trôi khái niệm (0.741 ở T4) và bản không phân tầng phủ thấp hơn cho nhóm Nữ; (3) dùng **CBPE** làm chỉ báo ước lượng hiệu năng sớm khi nhãn về muộn — giới hạn là mù trước trôi khái niệm (lệch +0.214 ở T4) và kém nhạy khi đổi ngưỡng vùng biên (T6), nên vẫn bắt buộc duy trì đối chiếu nhãn thật, kiểm định PSI/CUSUM/DI có KTC (Phần B) và quản lý thay đổi nguồn dữ liệu (TD).
