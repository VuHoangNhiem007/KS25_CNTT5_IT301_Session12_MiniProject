# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

## 1. Các cuộc trò chuyện với AI (Phần 2)

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---|---|---|---|
| 1 | ChatGPT | (Sinh viên tự tạo và dán link chia sẻ cuộc trò chuyện) | Hỗ trợ triển khai và kiểm thử các yêu cầu Nhóm B; phân tích ba hàm ai_* theo FR-11 |

## 2. Giữ – sửa – loại bỏ (ai_thong_ke.py)

| Hàm | Quyết định (giữ / sửa / loại bỏ) | Dữ liệu thử chứng minh | Lý do |
|---|---|---|---|
| ai_tong_kwh | Giữ | `[{'kwh': 10}, {'kwh': 20}]` cho kết quả 30 | Duyệt và cộng từng phiên, đúng yêu cầu tổng kWh khi dữ liệu có khóa `kwh`. |
| ai_bo_phien_xong | Loại bỏ bản cũ, dùng `bo_phien_xong` | Hai phiên liên tiếp có trạng_thái `xong` và một phiên `dang_sac`; bản cũ có thể bỏ sót phần tử xong kế tiếp và sửa list đầu vào | Xóa phần tử trong lúc duyệt list gây lỗi logic và vi phạm yêu cầu không thay đổi đầu vào. |
| ai_dem_luot | Giữ | `['A', 'B', 'A', 'C', 'B', 'A']` cho `[('A', 3), ('B', 2), ('C', 1)]` | Kết quả đúng và giữ thứ tự xuất hiện đầu tiên, dù độ phức tạp O(n²). |

## 3. Mã AI viết cho bạn ở Phần 2: một chỗ AI viết sai hoặc chưa đủ và cách bạn phát hiện

Hàm `ai_bo_phien_xong` duyệt danh sách rồi xóa trực tiếp phần tử đang duyệt. Dữ liệu thử: `[{'trang_thai': 'xong'}, {'trang_thai': 'xong'}, {'trang_thai': 'dang_sac'}]`. Khi xóa phần tử đầu tiên, phần tử `xong` kế tiếp dịch sang vị trí hiện tại nhưng vòng lặp chuyển sang vị trí kế tiếp, nên có thể bỏ sót nó. Ngoài ra, hàm còn làm thay đổi danh sách gốc. Bản `bo_phien_xong` sửa bằng cách tạo list kết quả mới và duyệt đầu vào một lần.
