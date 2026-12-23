"""Đối soát giỏ hàng giữa ứng dụng và trang web Lazada."""


def _insertion_sort(items):
    """
    Sắp xếp danh sách tăng dần bằng Insertion Sort.

    Độ phức tạp:
    - Tốt nhất: O(n).
    - Xấu nhất: O(n^2).
    """
    for i in range(1, len(items)):
        key = items[i]
        j = i - 1

        while j >= 0 and items[j] > key:
            items[j + 1] = items[j]
            j -= 1

        items[j + 1] = key


def same_items_v1(cart_a, cart_b):
    """
    Giải pháp 1: Sao chép hai giỏ, sắp xếp bằng Insertion Sort,
    sau đó so sánh từng phần tử.

    Không làm thay đổi hai giỏ ban đầu.

    Độ phức tạp:
    - Tốt nhất: O(n) nếu hai giỏ gần như đã sắp xếp.
    - Xấu nhất: O(n^2).
    - Bộ nhớ phụ: O(n).
    """
    if len(cart_a) != len(cart_b):
        return False

    # Tạo bản sao để bảo vệ dữ liệu ban đầu.
    a = cart_a[:]
    b = cart_b[:]

    # Sắp xếp hai bản sao theo mã SKU.
    _insertion_sort(a)
    _insertion_sort(b)

    # So sánh từng vị trí, bao gồm cả số lần xuất hiện.
    for i in range(len(a)):
        if a[i] != b[i]:
            return False

    return True


def same_items_v2(cart_a, cart_b):
    """
    Giải pháp 2: Với mỗi món trong giỏ A, tìm một món giống nó
    trong giỏ B và đánh dấu vị trí đã sử dụng.

    Việc đánh dấu giúp xử lý chính xác các SKU bị trùng.

    Độ phức tạp:
    - Tốt nhất: O(n) khi tìm được các món ngay ở đầu danh sách.
    - Xấu nhất: O(n2).
    - Bộ nhớ phụ: O(n) cho danh sách đánh dấu.
    """
    if len(cart_a) != len(cart_b):
        return False

    matched = [False] * len(cart_b)

    for item_a in cart_a:
        found = False

        for j in range(len(cart_b)):
            if not matched[j] and item_a == cart_b[j]:
                matched[j] = True
                found = True
                break

        if not found:
            return False

    return True


def compare_carts(cart_a, cart_b):
    """
    Đối soát hai giỏ hàng và trả về thông báo.

    Ưu tiên kiểm tra số lượng trước.
    Nếu số lượng bằng nhau, sử dụng giải pháp 1.

    Độ phức tạp:
    - Tốt nhất: O(n) với dữ liệu gần như đã sắp xếp.
    - Xấu nhất: O(n^2).
    """
    len_a = len(cart_a)
    len_b = len(cart_b)

    if len_a != len_b:
        return f"Lệch số món: ứng dụng {len_a}, web {len_b}"

    if same_items_v1(cart_a, cart_b):
        return f"Khớp {len_a} món"

    return "Lệch món: cần đồng bộ lại"


if __name__ == "__main__":
    app = ["SKU203", "SKU101", "SKU101", "SKU450", "SKU377"]
    web = ["SKU101", "SKU377", "SKU203", "SKU450", "SKU101"]

    print(compare_carts(app, web), same_items_v1(app, web), same_items_v2(app, web))

    print(compare_carts(["SKU101", "SKU101", "SKU203"], ["SKU101", "SKU203", "SKU203"]))

    print(compare_carts(app, web[:4]))
    print(compare_carts([], []))
    print("Giỏ ứng dụng:", app)
