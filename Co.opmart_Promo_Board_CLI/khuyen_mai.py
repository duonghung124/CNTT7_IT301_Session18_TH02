"""Nghiệp vụ bảng giá Co.opmart; Merge sort tự viết trên list mới."""

def make_items():
    """Có sẵn: dữ liệu mẫu theo thứ tự ngành hàng."""
    return [("Sữa tươi 1L", 32000), ("Gạo ST25 5kg", 165000), ("Nước mắm 500ml", 39000),
            ("Dầu ăn 1L", 52000), ("Mì gói thùng", 105000), ("Bánh quy", 39000)]

def check_price(text):
    """Kiểm tra và chuyển giá thành số nguyên."""
    try:
        raw = text.strip()
        value = int(raw)
        if str(value) != raw and raw != "+" + str(value):
            raise ValueError
    except (ValueError, AttributeError):
        raise ValueError("Giá phải là số nguyên từ 1000 đến 5000000")
    if not 1000 <= value <= 5000000:
        raise ValueError("Giá phải là số nguyên từ 1000 đến 5000000")
    return value

def find_index(items, name):
    """Tìm tên không phân biệt hoa thường, bỏ khoảng trắng hai đầu."""
    target = name.strip().casefold()
    for i, (item_name, _) in enumerate(items):
        if item_name.strip().casefold() == target:
            return i
    return -1

def add_item(items, name, price_text):
    """Thêm sản phẩm vào cuối danh sách."""
    clean_name = name.strip()
    if not clean_name:
        raise ValueError("Tên sản phẩm không được để trống")
    price = check_price(price_text)
    if find_index(items, clean_name) != -1:
        raise ValueError("Sản phẩm đã có: " + clean_name)
    items.append((clean_name, price))
    return clean_name

def update_price(items, name, price_text):
    """Cập nhật giá; trả về tên gốc, giá cũ, giá mới."""
    clean_name = name.strip()
    if not clean_name:
        raise ValueError("Tên sản phẩm không được để trống")
    index = find_index(items, clean_name)
    if index == -1:
        raise ValueError("Không có sản phẩm " + clean_name)
    new_price = check_price(price_text)
    old_name, old_price = items[index]
    items[index] = (old_name, new_price)
    return old_name, old_price, new_price

def comes_first(x, y):
    """So sánh theo giá, sau đó tên đã chuẩn hóa."""
    return (x[1], x[0].strip().casefold()) <= (y[1], y[0].strip().casefold())

def merge_sort_items(items):
    """Merge sort đệ quy; luôn trả list mới và không sửa đầu vào."""
    if len(items) <= 1:  # B1: điều kiện dừng, sao chép cả list đơn
        return items[:]
    middle = len(items) // 2  # B2: chia tại len // 2
    left = merge_sort_items(items[:middle])  # B3: sắp xếp nửa trái
    right = merge_sort_items(items[middle:])  # B4: sắp xếp nửa phải
    merged = []  # B5: trộn hai nửa đã có thứ tự
    i = j = 0
    while i < len(left) and j < len(right):
        if comes_first(left[i], right[j]):
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged

def cheapest(items, k_text):
    """Trả k sản phẩm rẻ nhất."""
    try:
        raw = k_text.strip()
        k = int(raw)
        if str(k) != raw and raw != "+" + str(k):
            raise ValueError
    except (ValueError, AttributeError):
        raise ValueError("Số sản phẩm phải từ 1 đến %d" % len(items))
    if not 1 <= k <= len(items):
        raise ValueError("Số sản phẩm phải từ 1 đến %d" % len(items))
    return merge_sort_items(items)[:k]
