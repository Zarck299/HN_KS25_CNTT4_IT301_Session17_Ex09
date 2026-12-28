# Phân tích và thiết kế: bảng xếp hạng shop

## 1. Input / Output

Tất cả mã shop đều đi qua hàm chuẩn hóa (bỏ khoảng trắng hai đầu, đổi chữ hoa) trước khi kiểm tra hoặc tra cứu; điểm hợp lệ là số thực hoặc số nguyên (không phải kiểu logic) trong khoảng từ 0 đến 5.

| Phương thức | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| add | code: str, rating: int hoặc float | Đã thêm CODE: rating sao | Mã sai: Mã không hợp lệ: CODE; điểm ngoài khoảng: Điểm không hợp lệ: rating; trùng shop: Shop đã có: CODE |
| update | code: str, rating: int hoặc float | Đã cập nhật CODE: old -> new sao | Điểm ngoài khoảng: Điểm không hợp lệ: rating; shop chưa tồn tại: Không có shop CODE |
| top | k: int | Danh sách tối đa k dòng dạng 1. CODE rating sao | k <= 0 hoặc bảng rỗng: []; k > n: trả về cả n dòng |
| rank_of | code: str | CODE đứng thứ hạng/n | Shop chưa tồn tại: Không có shop CODE |

## 2. Thiết kế dữ liệu và hàm so sánh

- Cấu trúc dữ liệu kết hợp:
  - Từ điển điểm (code -> rating) để kiểm tra tồn tại và lấy điểm cũ trong O(1).
  - Danh sách bảng gồm các cặp (-rating, code) đã xếp tăng dần theo bộ giá trị. Dấu trừ đảo chiều điểm số (điểm cao đứng trước), còn code giữ thứ tự tăng dần (mã nhỏ đứng trước).
- Hàm so sánh cặp a đứng trước cặp b:
  - Bằng lời: Shop a đứng trước shop b nếu điểm của a cao hơn điểm của b; nếu bằng điểm thì mã chuỗi của a nhỏ hơn mã chuỗi của b.
  - Mã giả:
    la_truoc(a, b):
        nếu a.rating != b.rating:
            trả về a.rating > b.rating
        trả về a.code < b.code
- Chèn và xóa không dùng sort(), sorted(), insert(): Tìm vị trí bằng tìm kiếm nhị phân, mở rộng hoặc thu hẹp danh sách bằng vòng lặp dịch phải hoặc dịch trái đúng tinh thần một lượt Insertion sort.

## 3. Giải thuật update từng bước và lưu đồ

- B1: Chuẩn hóa mã shop.
- B2: Kiểm tra điểm trong khoảng 0 đến 5 (không phải kiểu logic); nếu sai trả thông báo điểm không hợp lệ và giữ nguyên bảng.
- B3: Kiểm tra mã có trong từ điển điểm; nếu không có trả Không có shop CODE.
- B4: Lấy điểm cũ và xóa cặp (-diem_cu, code) khỏi danh sách bảng (dịch trái từ vị trí tìm được).
- B5: Gán điểm mới cho mã trong từ điển và chèn cặp (-diem_moi, code) vào đúng vị trí trong danh sách bảng (mở rộng cuối và dịch phải).
- B6: Trả về Đã cập nhật CODE: diem_cu -> diem_moi sao.

Lưu đồ luồng xử lý:
Bắt đầu -> B1 Chuẩn hóa mã -> B2 Điểm hợp lệ?
  - Không -> Trả Điểm không hợp lệ -> Kết thúc
  - Có -> B3 Mã tồn tại?
    - Không -> Trả Không có shop -> Kết thúc
    - Có -> B4 Xóa bản cũ -> B5 Cập nhật và chèn bản mới -> B6 Trả Đã cập nhật -> Kết thúc

- Vì sao phải bỏ shop khỏi bảng trước khi chèn lại: Nếu chèn bản mới trước khi xóa bản cũ, shop sẽ tồn tại 2 lần trong bảng, làm sai tổng số shop, lệch hạng, tràn danh sách top(k) và gây khiếu nại trùng shop.

## 4. Chạy tay bảy lệnh add

| Lệnh | Thông báo | Bảng sau lệnh |
|---|---|---|
| add("SL101", 4.6) | Đã thêm SL101: 4.6 sao | (4.6, SL101) |
| add("SL102", 4.9) | Đã thêm SL102: 4.9 sao | (4.9, SL102), (4.6, SL101) |
| add(" sl103 ", 4.6) | Đã thêm SL103: 4.6 sao | (4.9, SL102), (4.6, SL101), (4.6, SL103) |
| add("SL1A4", 4.0) | Mã không hợp lệ: SL1A4 | (4.9, SL102), (4.6, SL101), (4.6, SL103) |
| add("SL104", 5.3) | Điểm không hợp lệ: 5.3 | (4.9, SL102), (4.6, SL101), (4.6, SL103) |
| add("SL101", 3.0) | Shop đã có: SL101 | (4.9, SL102), (4.6, SL101), (4.6, SL103) |
| add("SL105", 3.8) | Đã thêm SL105: 3.8 sao | (4.9, SL102), (4.6, SL101), (4.6, SL103), (3.8, SL105) |

## 5. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| Bẫy 1: add(" sl103 ", 4.6), add("SL10", 4.0), add("SL1A4", 4.0), add("SL1001", 4.0) | Thêm SL103; 3 mã sau báo không hợp lệ, bảng giữ nguyên | Điền sau khi chạy pytest -q và python xep_hang_shop.py |
| Bẫy 2: add("SL109", 4.6), add("SL101", 4.6), add("SL105", 4.6) | top(3) ra SL101, SL105, SL109 | Điền sau khi chạy thật |
| Bẫy 3: add("SL104", 5.3), add("SL105", -1), update("SL101", 7) | Báo điểm không hợp lệ; bảng và điểm SL101 không đổi | Điền sau khi chạy thật |
| Bẫy 4: update("SL103", 5.0), update("SL102", 1.0) | SL103 lên hạng 1/3, SL102 xuống hạng 3/3, không trùng mã | Điền sau khi chạy thật |
| Bẫy 5: 1.000 shop (SL000-SL999) + 2.000 update | Xong trong dưới 3 giây; top(5) khớp thứ tự chuẩn | Điền sau khi chạy thật |
| Biên k: top(0), top(-3), top(5000), rank_of("SL777") | [], [], đủ n dòng, Không có shop SL777 | Điền sau khi chạy thật |

## 6. Độ phức tạp

| Phương thức | Thời gian | Bộ nhớ phụ |
|---|---|---|
| add | O(n) (tìm vị trí O(log n) + dịch mảng O(n)) | O(1) (ngoài phần tử lưu mới) |
| update | O(n) (xóa cũ O(n) + chèn mới O(n)) | O(1) |
| top | O(k) | O(k) |
| rank_of | O(log n) (tìm kiếm nhị phân trên bảng đã xếp) | O(1) |

- So với xếp lại cả bảng bằng Insertion sort sau mỗi update: Xếp lại toàn bộ tốn O(n^2) cho mỗi lần cập nhật (tổng m lần là O(m * n^2)). Giữ bảng đã xếp và chỉ dịch cục bộ giảm xuống O(n) mỗi lần cập nhật (tổng O(m * n)), vẫn bảo toàn tính ổn định.