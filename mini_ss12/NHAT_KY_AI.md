# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

## 1. Các cuộc trò chuyện với AI (Phần 2)

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---|---|---|---|
| 1 | Antigravity | (Tự dán link chia sẻ nếu nộp) | Hoàn thiện Phần 2 (FR-05 → FR-11), chạy benchmark FR-09 và rà soát `PHAN_TICH.md` |

## 2. Giữ – sửa – loại bỏ (ai_thong_ke.py)

| Hàm | Quyết định (giữ / sửa / loại bỏ) | Dữ liệu thử chứng minh | Lý do |
|---|---|---|---|
| ai_tong_kwh | Giữ | `[]` → `0`; `[{"kwh": 10}, {"kwh": 20}]` → `30` | Duyệt một lượt O(n), cộng đúng tổng `kwh`, xử lý đúng danh sách rỗng. |
| ai_bo_phien_xong | Sửa (`bo_phien_xong`) | `[{"bien_so": "A", "trang_thai": "xong"}, {"bien_so": "B", "trang_thai": "xong"}, {"bien_so": "C", "trang_thai": "dang_sac"}]` → bản AI bỏ sót `"B"` (còn `["B", "C"]`) và làm biến đổi `ds_phien` gốc | Gọi `remove()` ngay trong vòng lặp `for` gây lệch chỉ số khi 2 phiên `"xong"` liền nhau, sửa trực tiếp list đầu vào và tốn O(n²). Bản sửa tạo list mới, duyệt 1 lượt O(n). |
| ai_dem_luot | Giữ (ghi nhận hạn chế hiệu năng) | `["A", "B", "A", "C", "B"]` → `[("A", 2), ("B", 2), ("C", 1)]` | Kết quả đúng thứ tự xuất hiện đầu tiên nhưng tốn O(n²) do gọi `count()` và dựng list tạm trong vòng lặp (chỉ chấp nhận được khi dữ liệu nhỏ vì C-03 không dùng `dict`). |

## 3. Mã AI viết cho bạn ở Phần 2: một chỗ AI viết sai hoặc chưa đủ và cách bạn phát hiện

- **Trường hợp biên đã kiểm chứng:**
  1. `ai_bo_phien_xong` với hai phiên `"xong"` liền nhau (`[xong, xong, dang_sac]`): bản gốc trả sai `[xong(B), dang_sac(C)]` và xóa mất phần tử khỏi list đầu vào. Bản sửa `bo_phien_xong` trả đúng `[dang_sac(C)]` và giữ nguyên 3 phần tử của `ds_phien`.
  2. `TramSac.goi_xe` kiểm chứng quy tắc chống bỏ đói với 5 xe ưu tiên (`U1..U5`) và 2 xe thường (`T1, T2`): kết quả đúng thứ tự `U1, U2, U3, T1, U4, U5, T2` và `gan_day` chỉ giữ 5 xe gần nhất.
  3. `tien_sac(0)` trả `0` và `tien_sac(35)` trả `137500` không dùng bất kỳ vòng lặp nào.
