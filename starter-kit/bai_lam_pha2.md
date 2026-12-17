# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 10
- **Họ tên:** Nguyễn Trí Hùng
- **Lớp:** CNTT5
- **Link repository:** https://github.com/hungiuh/CNTT5_B25DTCN173_NGUYENTRIHUNG_DE1
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):** Gemini
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:** https://share.gemini.google/cGiF0qmV4aUW

## 4.6. Máy rời hàng chờ

> Chấm trực tiếp trên file phonedoc/hang_doi.py (phương thức roi_hang).
> --- PHA 2 ---
ĐẠT4.6 roi_hang: máy ở giữa hàng (các trường hợp biên: chạy kiem_chung.py)
> 
> 

- [ V] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file phonedoc/test_roi_hang.py.
> def test_roi_may_cuoi_hang():
> và
> def test_roi_may_dau_hang():

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
(.venv) PS D:\dow\starter-kit\starter-kit\phonedoc>  python -m pytest -q test_roi_hang.py
..                                                                                                                                                                                                                                           [100%]
2 passed in 0.01s
```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
(.venv) PS D:\dow\starter-kit\starter-kit\phonedoc> python kiem_chung.py
TH1. Hàng rỗng, gọi roi_hang("BH-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng chỉ có BH-111, máy đó rời hàng
   roi_hang trả True; to_list() = []; size() = 0; head is None: True; tail is None: True
TH3. Hàng BH-111, BH-222, BH-333; máy cuối rời hàng, sau đó thêm BH-444
   roi_hang trả True; to_list() = ['BH-111', 'BH-222']; size() = 2; head is None: False; tail is None: False
   Sau khi thêm BH-444: to_list() = ['BH-111', 'BH-222', 'BH-444']; size() = 3; head is None: False; tail is None: False
TH4. Hàng BH-111, BH-222; gọi roi_hang("BH-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['BH-111', 'BH-222']; size() = 2; head is None: False; tail is None: False
```

| Trường hợp | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
|---|---|---|
| TH1. Hàng rỗng | Đúng| |
| TH2. Hàng chỉ có 1 máy, máy đó rời hàng | Đúng| |
| TH3. Máy cuối rời hàng, sau đó thêm 1 máy mới | Đúng| |
| TH4. Mã bảo hành không có trong hàng | Đúng| |

### b) Độ phức tạp của roi_hang

| Bước | Độ phức tạp (xấu nhất) | Lý do (một câu) |
|---|---|---|
| Tìm node có giá trị value | O(n)| Trong trường hợp xấu nhất (máy nằm ở cuối hàng hoặc không có trong hàng), vòng while phải duyệt tuần tự qua toàn bộ $n$ node bắt đầu từ |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | O(1)| Chỉ cần cập nhật một số lượng cố định các con trỏ (self.head, self.tail, prev.next, current.next) và giảm self._size đi 1 mà không phải duyệt lại danh sách.   |

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?

(Viết 1-2 câu – xoá dòng này)
