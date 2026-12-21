# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên:** Hoàng Minh Tuấn
- **Lớp:** CNTT4
- **Link repository:** (Tự điền)
- **Máy đo (CPU, hệ điều hành) và phiên bản Python:** win11, Python 3.14.5

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng                                | Cấu trúc đã chọn                                              | Thao tác chính và Big-O                                     | Lý do chọn                                                                                         | Phương án đã loại và vì sao                                            |
| ---------------------------------------- | ------------------------------------------------------------- | ----------------------------------------------------------- | -------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------- |
| Hàng xe chờ (FR-01, FR-05)               | 2`LinkedQueue` (ưu tiên, thường)                              | `enqueue` O(1), `dequeue` O(1), `size` O(1)                 | Thêm cuối, lấy đầu O(1) đúng quy tắc FIFO và tuân thủ C-02                                         | `list` với `pop(0)` tốn O(n) mỗi lần gọi xe                            |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | 2`LinkedQueue` + biến `_lien_tiep`                            | `goi_xe` O(1)                                               | Đảm bảo xe pin yếu ưu tiên nhưng tối đa 3 xe liên tiếp để không bỏ đói xe thường                   | Một hàng chung sắp xếp lại sẽ tốn O(n log n) hoặc O(n)                 |
| Xe rời hàng chờ (FR-07)                  | `LinkedQueue.roi_hang`                                        | `roi_hang` O(n)                                             | Xóa node đầu tiên khớp ở mọi vị trí (đầu, giữa, cuối, duy nhất) và giữ đúng`head`, `tail`, `_size` | Dùng`dict`/`set` tra cứu nhanh bị cấm theo C-03                        |
| Lịch sạc có Hoàn tác, Làm lại (FR-03)    | `list` (`ds_lich`) + 2 `LinkedStack` (`_lich_su`, `_lam_lai`) | `dat_lich` O(n), `huy_lich` O(n), `push`/`pop`/`clear` O(1) | LIFO phù hợp tự nhiên cho cơ chế Undo/Redo                                                         | Sao chép toàn bộ`ds_lich` mỗi thao tác tốn bộ nhớ O(n) cho mỗi lần lưu |
| Danh sách 5 xe vừa gọi (FR-06)           | `collections.deque(maxlen=5)`                                 | `append` O(1)                                               | Tự động loại bỏ xe cũ nhất khi vượt quá 5 xe                                                       | `list` phải `pop(0)` khi đủ 5 phần tử                                  |
| Tính tiền theo bậc (FR-08)               | Đệ quy trên list tuple`BANG_GIA`                              | `tien_sac` O(b) (b là số bậc)                               | Tuân thủ ràng buộc đệ quy thuần, xử lý tổng quát mọi bảng giá                                      | Dùng`for`/`while` hoặc `sum()` bị cấm ở FR-08                          |

## 2. Độ phức tạp các phương thức

| Phương thức                     | Big-O (xấu nhất) | Lý do (một câu)                                                                          |
| ------------------------------- | ---------------- | ---------------------------------------------------------------------------------------- |
| LinkedQueue.enqueue             | O(1)             | Chỉ tạo node mới và nối vào sau`tail`.                                                   |
| LinkedQueue.dequeue             | O(1)             | Chỉ lấy`head.value` và dời `head` sang node kế tiếp.                                     |
| LinkedQueue.roi_hang            | O(n)             | Phải duyệt từ`head` để tìm node đầu tiên có giá trị khớp.                                |
| LichSac.huy_lich                | O(n)             | Kiểm tra tồn tại, tìm vị trí và gọi`pop(vi_tri)` trên `list`.                            |
| LichSac.hoan_tac (thao tác huỷ) | O(n)             | Gọi`ds_lich.insert(vi_tri, bien_so)` có thể dịch toàn bộ phần tử phía sau.               |
| TramSac.xe_den                  | O(n)             | Phải duyệt hai hàng chờ để kiểm tra trùng biển số trước khi`enqueue`.                    |
| TramSac.goi_xe                  | O(1)             | Chỉ kiểm tra biến`_lien_tiep`, `dequeue` ở một trong hai hàng và `append` vào `gan_day`. |

## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

```text
n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)
20000 | 40.1 | 4.8 | 1.5
40000 | 182.7 | 13.4 | 3.1
80000 | 742.1 | 21.2 | 6.0
```

Nhận xét: khi n gấp đôi, thời gian mỗi cột tăng khoảng mấy lần? Vì sao? Kết luận nên dùng cách nào cho VoltGo.

Khi `n` gấp đôi (20.000 → 40.000 → 80.000), `list.pop(0)` tăng khoảng **4 lần** (40.1 → 182.7 → 742.1 ms) vì mỗi lần `pop(0)` phải dịch toàn bộ phần tử còn lại nên tổng chi phí là O(n²). Ngược lại, `LinkedQueue` (4.8 → 13.4 → 21.2 ms) và `deque` (1.5 → 3.1 → 6.0 ms) tăng xấp xỉ **2 lần** nhờ mỗi thao tác lấy đầu chỉ tốn O(1) nên tổng chi phí là O(n). Trong đó `deque` nhanh hơn `LinkedQueue` Python thuần vì được cài đặt bằng C. Kết luận: với bài tập tuân thủ C-02 dùng `LinkedQueue` là đúng yêu cầu; trong sản phẩm thực tế nên dùng `collections.deque`.

## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

| Hàm              | Đúng/Sai với yêu cầu          | Big-O | Giải thích                                                                                                                                                |
| ---------------- | ----------------------------- | ----- | --------------------------------------------------------------------------------------------------------------------------------------------------------- |
| ai_tong_kwh      | Đúng                          | O(n)  | Duyệt qua mọi phiên một lượt và cộng dồn`phien["kwh"]`; trả 0 khi danh sách rỗng.                                                                         |
| ai_bo_phien_xong | Sai                           | O(n²) | Vừa duyệt`for phien in ds_phien` vừa gọi `ds_phien.remove(phien)`: làm sửa đổi trực tiếp đầu vào và bỏ sót phần tử khi hai phiên `"xong"` đứng liền nhau. |
| ai_dem_luot      | Đúng kết quả nhưng kém tối ưu | O(n²) | Mỗi vòng lặp lại tạo list tạm`[cap[0] for cap in ket_qua]` và gọi `ds_bien_so.count(bs)` gây chi phí O(n²).                                               |
