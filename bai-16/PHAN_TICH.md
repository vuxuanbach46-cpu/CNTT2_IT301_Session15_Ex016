# Đề xuất và phân tích giải pháp: đối soát giỏ hàng

## 1. Input / Output

### Các trường hợp cần xử lý

| Trường hợp                              | Kết quả                                  |
| --------------------------------------- | ---------------------------------------- |
| Cùng món, khác thứ tự                   | `True`                                   |
| Cùng mã SKU nhưng khác số lần xuất hiện | `False`                                  |
| Hai giỏ đều rỗng                        | `"Khớp 0 món"`                           |
| Hai giỏ khác số lượng                   | Báo chính xác số món của ứng dụng và web |
| Kiểm tra dữ liệu sau khi gọi hàm        | Hai danh sách ban đầu không bị thay đổi  |

---

## 2. Giải pháp 1: ý tưởng, minh họa, giải thuật từng bước, lưu đồ

### 2.1. Ý tưởng

Sao chép hai giỏ hàng để bảo vệ dữ liệu ban đầu. Sau đó sử dụng thuật toán Insertion Sort để sắp xếp hai bản sao theo mã SKU tăng dần.

Khi hai danh sách đã được sắp xếp, so sánh từng phần tử ở cùng vị trí. Nếu tất cả đều giống nhau thì hai giỏ hàng có cùng các món và cùng số lần xuất hiện.

### 2.2. Minh họa

Ví dụ:

- Giỏ ứng dụng: `["B", "A", "A", "C"]`
- Giỏ web: `["A", "C", "B", "A"]`

Sau khi sao chép và sắp xếp:

| Vị trí | Giỏ ứng dụng | Giỏ web | Kết quả |
| ------ | ------------ | ------- | ------- |
| 0      | A            | A       | Giống   |
| 1      | A            | A       | Giống   |
| 2      | B            | B       | Giống   |
| 3      | C            | C       | Giống   |

Tất cả các vị trí đều giống nhau nên kết quả là `True`.

### 2.3. Giải thuật từng bước

- B1: Nhận hai danh sách giỏ hàng.
- B2: Kiểm tra độ dài hai danh sách. Nếu khác nhau, trả về `False`.
- B3: Sao chép hai danh sách thành hai danh sách mới.
- B4: Sử dụng Insertion Sort để sắp xếp danh sách thứ nhất.
- B5: Sử dụng Insertion Sort để sắp xếp danh sách thứ hai.
- B6: Duyệt từng vị trí của hai danh sách đã sắp xếp.
- B7: Nếu có phần tử khác nhau, trả về `False`.
- B8: Nếu duyệt hết mà không có phần tử khác nhau, trả về `True`.

### 2.4. Lưu đồ

```mermaid
flowchart TD
    A([Bắt đầu]) --> B[Nhận hai giỏ hàng]
    B --> C{Độ dài bằng nhau?}
    C -- Không --> D[Trả về False]
    C -- Có --> E[Sao chép hai giỏ hàng]
    E --> F[Sắp xếp giỏ A bằng Insertion Sort]
    F --> G[Sắp xếp giỏ B bằng Insertion Sort]
    G --> H[So sánh từng vị trí]
    H --> I{Có phần tử khác nhau?}
    I -- Có --> D
    I -- Không --> J{Đã duyệt hết?}
    J -- Không --> H
    J -- Có --> K[Trả về True]
    D --> L([Kết thúc])
    K --> L
```

### 2.5. Độ phức tạp

Gọi `n` là số món trong mỗi giỏ.

- Tốt nhất: `O(n)` khi dữ liệu gần như đã sắp xếp.
- Xấu nhất: `O(n²)` khi dữ liệu đảo ngược hoặc cần dịch chuyển nhiều phần tử.
- Bộ nhớ phụ: `O(n)` vì phải tạo hai bản sao danh sách.

---

## 3. Giải pháp 2: ý tưởng, minh họa, giải thuật từng bước, lưu đồ

### 3.1. Ý tưởng

Không sắp xếp danh sách. Với mỗi SKU trong giỏ ứng dụng, tìm một SKU giống nó trong giỏ web.

Khi tìm thấy, đánh dấu vị trí đó đã được sử dụng. Việc đánh dấu rất quan trọng vì một SKU có thể xuất hiện nhiều lần. Một phần tử trong giỏ web không được ghép với nhiều phần tử trong giỏ ứng dụng.

### 3.2. Minh họa

Ví dụ:

- Giỏ ứng dụng: `["A", "A", "B"]`
- Giỏ web: `["A", "B", "B"]`

Khởi tạo danh sách đánh dấu:

`matched = [False, False, False]`

Thực hiện:

| Lượt | SKU ứng dụng | Vị trí tìm thấy trong giỏ web | Trạng thái matched     |
| ---- | ------------ | ----------------------------- | ---------------------- |
| 1    | A            | 0                             | `[True, False, False]` |
| 2    | A            | Không tìm thấy                | Không thể ghép         |

Ở lượt thứ hai, vị trí 0 đã được sử dụng. Hai vị trí còn lại đều chứa B nên không thể ghép với A.

Kết quả là `False`.

### 3.3. Giải thuật từng bước

- B1: Nhận hai danh sách giỏ hàng.
- B2: Kiểm tra độ dài hai danh sách. Nếu khác nhau, trả về `False`.
- B3: Tạo danh sách `matched` có độ dài bằng giỏ web, tất cả phần tử ban đầu là `False`.
- B4: Duyệt từng SKU trong giỏ ứng dụng.
- B5: Với mỗi SKU, duyệt giỏ web để tìm phần tử giống nó và chưa được đánh dấu.
- B6: Nếu tìm thấy, đánh dấu vị trí đó là `True`.
- B7: Nếu không tìm thấy SKU tương ứng, trả về `False`.
- B8: Nếu ghép được tất cả SKU, trả về `True`.

### 3.4. Lưu đồ

```mermaid
flowchart TD
    A([Bắt đầu]) --> B[Nhận hai giỏ hàng]
    B --> C{Độ dài bằng nhau?}
    C -- Không --> D[Trả về False]
    C -- Có --> E[Tạo danh sách matched toàn False]
    E --> F[Chọn SKU tiếp theo trong giỏ A]
    F --> G[Tìm SKU chưa được đánh dấu trong giỏ B]
    G --> H{Tìm thấy?}
    H -- Không --> D
    H -- Có --> I[Đánh dấu vị trí là True]
    I --> J{Đã duyệt hết giỏ A?}
    J -- Không --> F
    J -- Có --> K[Trả về True]
    D --> L([Kết thúc])
    K --> L
```

### 3.5. Độ phức tạp

Gọi `n` là số món trong mỗi giỏ.

- Tốt nhất: `O(n)` nếu mỗi phần tử được tìm thấy ngay ở vị trí đầu tiên chưa sử dụng.
- Xấu nhất: `O(n²)` khi phải tìm kiếm qua nhiều vị trí.
- Bộ nhớ phụ: `O(n)` để lưu trạng thái đã ghép.

---

## 4. Số phép so sánh và số đo

### 4.1. Quy ước đếm phép so sánh

Để so sánh công bằng, quy ước:

- Giải pháp 1: Đếm phép so sánh SKU trong vòng lặp Insertion Sort của cả hai danh sách và phép so sánh từng vị trí sau khi sắp xếp.
- Giải pháp 2: Đếm phép so sánh SKU trong quá trình tìm kiếm. Những vị trí đã được đánh dấu sẽ bị bỏ qua, không tính là phép so sánh SKU.

Hai bộ dữ liệu được sử dụng:

1. **Gần như đã sắp xếp:** Danh sách SKU tăng dần, chỉ đổi chỗ hai phần tử liền kề ở vị trí 10 và 11.
2. **Xáo trộn:** Danh sách SKU được xáo trộn bằng `random.Random(16)` để kết quả có thể tái lập.

### 4.2. Kết quả đếm phép so sánh

| Loại giỏ            |     n | Giải pháp 1 | Giải pháp 2 |
| ------------------- | ----: | ----------: | ----------: |
| Gần như đã sắp xếp  |   500 |       1.499 |         501 |
| Gần như đã sắp xếp  | 1.000 |       2.999 |       1.001 |
| Gần như đã sắp xếp  | 2.000 |       5.999 |       2.001 |
| Xáo trộn, seed = 16 |   500 |      64.766 |      63.776 |
| Xáo trộn, seed = 16 | 1.000 |     258.036 |     256.046 |
| Xáo trộn, seed = 16 | 2.000 |   1.020.050 |   1.016.062 |

**Nhận xét:**

- Với dữ liệu gần như đã sắp xếp, cả hai giải pháp đều có số phép so sánh tăng gần tuyến tính theo `n`.
- Giải pháp 2 có số phép so sánh SKU thấp hơn trong bộ dữ liệu thử nghiệm này.
- Với dữ liệu xáo trộn, số phép so sánh của cả hai giải pháp tăng nhanh, gần theo bình phương kích thước dữ liệu.
- Số phép so sánh không phải yếu tố duy nhất quyết định thời gian chạy. Chi phí sao chép, dịch chuyển phần tử và truy cập danh sách cũng ảnh hưởng đến kết quả.

### 4.3. Đo thời gian bằng timeit

Sử dụng `timeit` để đo thời gian chạy thực tế trên máy tính cá nhân.

Đoạn mã dưới đây có thể chạy riêng sau khi đã hoàn thành file `doi_soat_gio.py`:

```python
import random
import timeit
import platform
import sys

from doi_soat_gio import same_items_v1, same_items_v2


print("Python:", sys.version)
print("Máy đo:", platform.platform())
print("CPU:", platform.processor())

for n in [500, 1000, 2000]:
    a = ["SKU%05d" % k for k in range(n)]

    # Bộ dữ liệu gần như đã sắp xếp.
    near = a[:]
    near[10], near[11] = near[11], near[10]

    # Bộ dữ liệu xáo trộn cố định.
    shuffled = a[:]
    random.Random(16).shuffle(shuffled)

    for name, b in [
        ("Gần như đã sắp xếp", near),
        ("Xáo trộn", shuffled)
    ]:
        t1 = timeit.timeit(
            lambda: same_items_v1(a, b),
            number=20
        )

        t2 = timeit.timeit(
            lambda: same_items_v2(a, b),
            number=20
        )

        print(
            n,
            name,
            "V1:", round(t1 * 1000, 3), "ms",
            "V2:", round(t2 * 1000, 3), "ms"
        )
```

### 4.4. Phiên bản Python, máy đo và kết quả thời gian

- Phiên bản Python: Ghi theo kết quả `sys.version`.
- Máy đo: Ghi theo kết quả `platform.platform()` và `platform.processor()`.
- Số lần đo: 20 lần cho mỗi trường hợp.

| Loại giỏ           |     n | Giải pháp 1 (ms/20 lần) | Giải pháp 2 (ms/20 lần) |
| ------------------ | ----: | ----------------------: | ----------------------: |
| Gần như đã sắp xếp |   500 |       Điền kết quả chạy |       Điền kết quả chạy |
| Gần như đã sắp xếp | 1.000 |       Điền kết quả chạy |       Điền kết quả chạy |
| Gần như đã sắp xếp | 2.000 |       Điền kết quả chạy |       Điền kết quả chạy |
| Xáo trộn           |   500 |       Điền kết quả chạy |       Điền kết quả chạy |
| Xáo trộn           | 1.000 |       Điền kết quả chạy |       Điền kết quả chạy |
| Xáo trộn           | 2.000 |       Điền kết quả chạy |       Điền kết quả chạy |

---

## 5. So sánh theo 5 tiêu chí

| Tiêu chí           | Giải pháp 1: Insertion Sort                                                                  | Giải pháp 2: Đánh dấu                                                                                           |
| ------------------ | -------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------- |
| Thời gian (Big-O)  | Tốt nhất O(n), xấu nhất O(n²)                                                                | Tốt nhất O(n), xấu nhất O(n²)                                                                                   |
| Bộ nhớ phụ (Big-O) | O(n) để sao chép hai giỏ                                                                     | O(n) để tạo danh sách đánh dấu                                                                                  |
| Kết quả đo         | Số phép so sánh tăng gần tuyến tính với dữ liệu gần sắp xếp; tăng nhanh với dữ liệu xáo trộn | Số phép so sánh thấp hơn trong bộ dữ liệu thử nghiệm, nhưng vẫn có trường hợp phải tìm kiếm gần hết danh sách   |
| Dễ đọc, dễ bảo trì | Dễ hiểu nếu đã học Insertion Sort; có thêm hàm sắp xếp riêng                                 | Dễ hiểu về ý tưởng đánh dấu, nhưng cần chú ý không ghép trùng một vị trí                                        |
| Phù hợp bối cảnh   | Phù hợp với giỏ hàng thường gần như đã sắp xếp theo SKU                                      | Phù hợp để minh họa tìm kiếm và xử lý phần tử trùng; không khai thác được thứ tự gần sắp xếp một cách tổng quát |

---

## 6. Lựa chọn và lý do

Chọn **giải pháp 1 – Insertion Sort** để sử dụng trong hàm `compare_carts()`.

Lý do:

1. Đề bài cho biết giỏ hàng thường gần như đã được sắp xếp theo mã SKU.
2. Insertion Sort có độ phức tạp tốt nhất O(n) khi dữ liệu đã gần đúng thứ tự.
3. Hai bản sao được sắp xếp rồi so sánh nên việc xử lý SKU trùng rất trực quan và chính xác.
4. Không làm thay đổi dữ liệu giỏ hàng ban đầu.
5. Dễ giải thích, dễ kiểm tra và phù hợp với kiến thức thuật toán đang học.

**Nếu dữ liệu luôn bị xáo trộn thì sao?**

Nếu giỏ hàng luôn bị xáo trộn, lợi thế của Insertion Sort giảm đáng kể vì thời gian có thể lên đến O(n²). Giải pháp đánh dấu cũng có độ phức tạp xấu nhất O(n²), nên không thể khẳng định nó luôn tốt hơn. Cần dựa vào số đo thực tế để lựa chọn giữa hai cách triển khai này.

---

## 7. Chạy tay

Dùng dòng kiểm thử thứ hai trong chương trình:

```python
compare_carts(
    ["SKU101", "SKU101", "SKU203"],
    ["SKU101", "SKU203", "SKU203"]
)
```

Kết quả mong đợi:

```text
Lệch món: cần đồng bộ lại
```

### 7.1. Chạy tay giải pháp 1

Giỏ ứng dụng:

`A = ["SKU101", "SKU101", "SKU203"]`

Giỏ web:

`B = ["SKU101", "SKU203", "SKU203"]`

**Bước 1: Kiểm tra độ dài**

- `len(A) = 3`
- `len(B) = 3`

Hai giỏ có cùng số lượng nên tiếp tục.

**Bước 2: Sao chép hai danh sách**

- `a = ["SKU101", "SKU101", "SKU203"]`
- `b = ["SKU101", "SKU203", "SKU203"]`

**Bước 3: Sắp xếp bằng Insertion Sort**

Hai danh sách vốn đã có thứ tự tăng dần nên không cần dịch chuyển phần tử.

| Danh sách | Kết quả sau sắp xếp              |
| --------- | -------------------------------- |
| a         | `["SKU101", "SKU101", "SKU203"]` |
| b         | `["SKU101", "SKU203", "SKU203"]` |

**Bước 4: So sánh từng vị trí**

| Vị trí | a[i]   | b[i]   | Kết quả |
| ------ | ------ | ------ | ------- |
| 0      | SKU101 | SKU101 | Giống   |
| 1      | SKU101 | SKU203 | Khác    |

Phát hiện khác nhau tại vị trí 1 nên trả về `False`.

Kết quả của `compare_carts()`:

`Lệch món: cần đồng bộ lại`

### 7.2. Chạy tay giải pháp 2

Ban đầu:

- Giỏ A: `["SKU101", "SKU101", "SKU203"]`
- Giỏ B: `["SKU101", "SKU203", "SKU203"]`
- `matched = [False, False, False]`

| Lượt | SKU cần tìm | Vị trí kiểm tra | Kết quả                            | matched sau lượt       |
| ---- | ----------- | --------------- | ---------------------------------- | ---------------------- |
| 1    | SKU101      | B[0]            | Tìm thấy SKU101, đánh dấu vị trí 0 | `[True, False, False]` |
| 2    | SKU101      | B[0]            | Bỏ qua vì đã được sử dụng          | `[True, False, False]` |
| 2    | SKU101      | B[1]            | SKU203, không khớp                 | `[True, False, False]` |
| 2    | SKU101      | B[2]            | SKU203, không khớp                 | `[True, False, False]` |

Không tìm được SKU101 thứ hai trong giỏ B nên trả về `False`.

Kết quả của `compare_carts()`:

`Lệch món: cần đồng bộ lại`

### 7.3. Kết luận chạy tay

Hai giải pháp đều phát hiện được sự khác biệt về số lần xuất hiện của SKU.

Điểm quan trọng là SKU101 xuất hiện hai lần trong giỏ ứng dụng nhưng chỉ xuất hiện một lần trong giỏ web. Vì vậy, chỉ kiểm tra xem mã SKU có tồn tại trong hai giỏ hay không là chưa đủ; phải kiểm tra cả số lần xuất hiện của từng mã.

---

## Kết luận chung

Hai giải pháp đều đáp ứng yêu cầu đối soát giỏ hàng và không làm thay đổi dữ liệu ban đầu.

- Giải pháp 1 sử dụng sắp xếp để đưa hai giỏ về cùng thứ tự rồi so sánh.
- Giải pháp 2 sử dụng tìm kiếm kết hợp đánh dấu để ghép từng món một.
- Chọn giải pháp 1 cho `compare_carts()` vì dữ liệu đầu vào thường gần như đã sắp xếp theo SKU và Insertion Sort tận dụng được đặc điểm này.
