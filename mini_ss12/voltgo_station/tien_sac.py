"""Phần 2 (AI-1): tính tiền sạc theo bậc, bằng đệ quy."""

# Mỗi bậc: (số kWh của bậc, đơn giá đồng/kWh); bậc cuối không giới hạn (None).
BANG_GIA = [(10, 3500), (20, 4000), (None, 4500)]


def tien_sac(kwh, bang_gia=BANG_GIA):
    """Tiền sạc kwh (số nguyên >= 0) theo bảng giá bậc thang, tính bằng đệ quy trên bang_gia.
    Không dùng for, while, comprehension, sum(), map(), reduce().
    Ví dụ: tien_sac(35) = 10*3500 + 20*4000 + 5*4500 = 137500; tien_sac(0) = 0."""
    # Trường hợp cơ sở: hết kWh hoặc hết bậc giá.
    if kwh <= 0 or not bang_gia:
        return 0
    han_muc, don_gia = bang_gia[0]
    # Bậc không giới hạn hoặc kWh nằm gọn trong bậc hiện tại.
    if han_muc is None or kwh <= han_muc:
        return kwh * don_gia
    # Bước đệ quy: tính trọn bậc hiện tại rồi cộng phần còn lại ở các bậc sau.
    return han_muc * don_gia + tien_sac(kwh - han_muc, bang_gia[1:])


def dinh_dang_tien(so_tien):
    """Có sẵn. 137500 -> "137.500đ"."""
    return f"{so_tien:,}".replace(",", ".") + "đ"
