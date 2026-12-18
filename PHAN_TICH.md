# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên:** (Sinh viên tự điền)
- **Lớp:** (Sinh viên tự điền)
- **Link repository:** (Dán link repository sau khi push)
- **Máy đo (CPU, hệ điều hành) và phiên bản Python:** (Điền theo máy chạy thực tế)

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng xe chờ (FR-01, FR-05) | LinkedQueue gồm Node, head, tail, _size | enqueue O(1), dequeue O(1), roi_hang O(n) | Xe đến cuối hàng và được gọi từ đầu theo FIFO; head/tail giúp thêm và lấy đầu nhanh | List: pop(0) phải dời phần tử; deque không phù hợp yêu cầu tự cài Node cho LinkedQueue |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | Hai LinkedQueue và biến đếm _lien_tiep | goi_xe O(1) | Mỗi hàng giữ FIFO; biến đếm xác định lúc phải nhường lượt cho hàng thường | Gộp thành một list phải tìm và xử lý hai nhóm, không thể hiện rõ hai hàng chờ |
| Xe rời hàng chờ (FR-07) | LinkedQueue.roi_hang | O(n) mỗi hàng | Duyệt node để tìm biển số, nối node trước với node sau và cập nhật head/tail | List.remove cũng O(n), nhưng không dùng được thao tác liên kết node của hàng đợi đã chọn |
| Lịch sạc có Hoàn tác, Làm lại (FR-03) | List ds_lich và hai LinkedStack | dat_lich O(n) do kiểm tra trùng; huy_lich O(n); push/pop stack O(1); hoàn tác/làm lại O(n) do thao tác trên list | List giữ thứ tự lịch; hai stack lưu lịch sử thao tác và lịch sử hoàn tác theo LIFO | Queue không phù hợp vì cần lấy thao tác gần nhất; chỉ một stack không đủ tách Hoàn tác và Làm lại |
| Danh sách 5 xe vừa gọi (FR-06) | collections.deque(maxlen=5) | append O(1) | Tự loại xe cũ nhất khi thêm xe mới, đúng giới hạn 5 xe | List cần tự xóa phần tử đầu khi vượt giới hạn |
| Tính tiền theo bậc (FR-08) | Đệ quy trên danh sách các bậc giá | O(b), b là số bậc giá | Mỗi lần xử lý một bậc rồi gọi đệ quy cho phần kWh còn lại | Vòng lặp, comprehension, sum/map/reduce không được phép theo đề |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do (một câu) |
|---|---|---|
| LinkedQueue.enqueue | O(1) | Nối node mới bằng tail và cập nhật tail, không duyệt hàng. |
| LinkedQueue.dequeue | O(1) | Lấy head, chuyển head sang node kế tiếp và cập nhật tail nếu hàng rỗng. |
| LinkedQueue.roi_hang | O(n) | Có thể phải duyệt toàn bộ n node để tìm giá trị. |
| LichSac.huy_lich | O(n) | Tìm biển số và xóa phần tử trong list có thể cần duyệt/dời tối đa n phần tử. |
| LichSac.hoan_tac (thao tác huỷ) | O(n) | Chèn biển số về vị trí cũ trong list có thể phải dời các phần tử phía sau. |
| TramSac.xe_den | O(n) | Cần kiểm tra biển số đã có trong một trong hai hàng trước khi thêm. |
| TramSac.goi_xe | O(1) | Chỉ kiểm tra trạng thái hai hàng, dequeue một node và thêm vào deque giới hạn 5 phần tử. |

## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

Chạy chức năng 10 trong `main.py` trên máy cá nhân rồi dán nguyên bảng kết quả vào đây:

```text
(Dán bảng đo thực tế từ chức năng 10 tại đây)
```

Nhận xét: So sánh thời gian của ba cột khi n tăng từ 20.000 lên 40.000 rồi 80.000. `list.pop(0)` thường tăng nhanh do phải dời các phần tử còn lại sau mỗi lần lấy; LinkedQueue và deque lấy đầu hàng theo thao tác O(1), nên thời gian tăng gần tuyến tính theo số phần tử. Dùng LinkedQueue cho hàng chờ của VoltGo vì đáp ứng yêu cầu tự cài Node; deque chỉ dùng cho danh sách 5 xe gần đây theo đúng đề.

## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
|---|---|---|---|
| ai_tong_kwh | Đúng với dữ liệu phiên có khóa `kwh` | O(n) | Duyệt mỗi phiên đúng một lần và cộng kWh. |
| ai_bo_phien_xong | Sai | O(n²) trong trường hợp xấu nhất | Xóa phần tử trực tiếp trong list khi đang duyệt có thể bỏ sót phần tử "xong" đứng liền nhau; đồng thời làm thay đổi danh sách đầu vào. |
| ai_dem_luot | Đúng kết quả theo thứ tự xuất hiện đầu tiên | O(n²) | Mỗi biển số có thể kiểm tra danh sách kết quả và gọi count trên toàn bộ đầu vào. |
| bo_phien_xong (bản sửa) | Đúng | O(n) | Duyệt đầu vào một lần, thêm các phiên chưa xong vào list mới và không sửa list ban đầu. |
