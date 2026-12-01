"""Ước lượng thời gian chạy báo cáo đêm của Shopee từ độ phức tạp."""

SUPPORTED = ["O(1)", "O(log n)", "O(n)", "O(n log n)", "O(n^2)"]
_CANONICAL_BY_COMPACT = {"".join(item.split()): item for item in SUPPORTED}


def normalize(complexity):
    """Trả về độ phức tạp ở dạng chuẩn trong SUPPORTED, hoặc None nếu không hỗ trợ (xem đề, mục 2.1)."""
    if not isinstance(complexity, str):
        return None
    # Bước 1: loại bỏ mọi khoảng trắng để xử lý đồng nhất các cách đặt khoảng cách
    compact = "".join(complexity.split())
    if not compact:
        return None
    # Bước 2: chuẩn hóa 'o' đầu -> 'O', 'N' -> 'n', và ký hiệu '²' -> '^2'
    normalized = compact[0].upper() + compact[1:].replace("N", "n").replace("²", "^2")
    # Bước 3: ánh xạ về chuỗi chuẩn trong SUPPORTED (trả về None nếu không hỗ trợ)
    return _CANONICAL_BY_COMPACT.get(normalized)


def halvings(n):
    """Có sẵn: trả về số lần chia đôi n (lấy phần nguyên) cho đến khi còn 1, như bài đọc Lesson 02."""
    count = 0
    while n > 1:                  # mỗi lượt n giảm một nửa: O(log n) lượt
        n = n // 2
        count += 1
    return count


def estimate_steps(complexity, n):
    """Trả về số bước ước lượng (ít nhất 1), hoặc None nếu độ phức tạp không hỗ trợ hoặc n không dương (xem đề, mục 2.2)."""
    canonical = normalize(complexity)
    if canonical is None or n <= 0:
        return None

    # Chỉ tính công thức nguyên trực tiếp (O(1)) hoặc gọi halvings (O(log n)), không lặp n lần
    if canonical == "O(1)":
        steps = 1
    elif canonical == "O(log n)":
        steps = halvings(n)
    elif canonical == "O(n)":
        steps = n
    elif canonical == "O(n log n)":
        steps = n * halvings(n)
    else:  # "O(n^2)"
        steps = n * n

    # Đảm bảo báo cáo luôn tốn ít nhất 1 bước (xử lý bẫy n = 1)
    return max(1, steps)


def growth_ratio(complexity, n1, n2):
    """Trả về số lần tăng số bước khi n tăng từ n1 lên n2, làm tròn 1 chữ số thập phân, hoặc None (xem đề, mục 2.3)."""
    steps_n1 = estimate_steps(complexity, n1)
    steps_n2 = estimate_steps(complexity, n2)
    if steps_n1 is None or steps_n2 is None:
        return None
    return round(steps_n2 / steps_n1, 1)


def fits_window(complexity, n, steps_per_second, seconds):
    """Trả về thông báo báo cáo có chạy kịp trong khung giờ không (xem đề, mục 2.4)."""
    if normalize(complexity) is None:
        return f"Không hỗ trợ độ phức tạp {complexity.strip()}."
    if n <= 0:
        return "Số lượng dữ liệu phải lớn hơn 0."

    required_steps = estimate_steps(complexity, n)
    allowed_steps = steps_per_second * seconds
    if required_steps <= allowed_steps:
        return f"Kịp: cần khoảng {required_steps} bước, khung giờ cho phép {allowed_steps} bước."
    excess_steps = required_steps - allowed_steps
    return f"Không kịp: cần khoảng {required_steps} bước, vượt {excess_steps} bước."


if __name__ == "__main__":
    for c in SUPPORTED:
        print(f"{c:10s} n = 1.000.000:", estimate_steps(c, 1000000))
    print("Tăng khi n từ 1.000 lên 10.000, O(n^2):", growth_ratio("O(n^2)", 1000, 10000))
    print("Tăng khi n từ 1.000 lên 10.000, O(log n):", growth_ratio("o(log N)", 1000, 10000))
    print("O(n log n) với n = 1:", estimate_steps("O(n log n)", 1))
    print(fits_window("O(n log n)", 2000000, 10000000, 7200))
    print(fits_window("O(n²)", 2000000, 10000000, 7200))
    print(fits_window("O(2^n)", 50, 10000000, 7200))
    print(fits_window("O(n)", 0, 10000000, 7200))
