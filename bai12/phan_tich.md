1. Input / Output

| Chức năng            | Đầu vào   | Kết quả trả về     | Trường hợp đặc biệt |
|----------------------|-----------|--------------------|---------------------|
| `add_song()`         | 3 chuỗi   | Thông báo thêm bài | Chuẩn hóa dữ liệu |
| `count_by_artist()`  | Tên ca sĩ | Số nguyên          | Không có bài: `0` |
| `remove_by_artist()` | Tên ca sĩ | Thông báo xóa      | Không có bài, xóa liên tiếp hoặc toàn bộ |
| `to_lines()`         | Không có  | List hiển thị      | Danh sách rỗng |
Tên ca sĩ được chuẩn hóa bằng:

artist.strip().title()

Ví dụ:
- " hoàng lan " → "Hoàng Lan"
- "HOÀNG LAN" → "Hoàng Lan"
- "Hoàng Lan" → "Hoàng Lan"

Nhờ vậy, các cách viết trên được xem là cùng một ca sĩ.

2. Giải pháp

2.1. Cấu trúc dữ liệu

Sử dụng danh sách liên kết đơn (Singly Linked List).

Mỗi node gồm:
- value: Chuỗi thông tin bài hát.
- next: Con trỏ đến node tiếp theo.

Danh sách có ba thuộc tính:
- head: Node đầu tiên.
- tail: Node cuối cùng.
- size: Số lượng bài hát.

Không sử dụng list Python để lưu danh sách phát. Khi xóa bài, thực hiện thay đổi liên kết trực tiếp trên danh sách hiện tại.

2.2. Giải pháp remove_by_artist

Sử dụng hai con trỏ:

- current: Node đang được kiểm tra.
- previous: Node đứng trước current và được giữ lại trong danh sách.

Khi duyệt, cần lưu trước node tiếp theo:

next_node = current.next

Việc này giúp không bị mất liên kết khi xóa node hiện tại.

**Trường hợp 1: Node cần xóa nằm ở đầu danh sách**

Nếu previous là None, current chính là node đầu tiên.

Cập nhật:

head = next_node

**Trường hợp 2: Node cần xóa nằm ở giữa hoặc cuối**

Nếu previous khác None, nối node trước với node sau:

previous.next = next_node

Như vậy, node current được bỏ khỏi danh sách.

**Trường hợp 3: Node cần xóa là node cuối**

Nếu current chính là tail:

tail = previous

Node đứng trước sẽ trở thành node cuối mới.

**Sau khi xóa node**

- Giảm size đi 1.
- Tăng removed_count lên 1.
- Chuyển current sang next_node.
- Không di chuyển previous.

Lý do: Node tiếp theo có thể cũng thuộc ca sĩ cần xóa. Nếu di chuyển previous ngay sau khi xóa, chương trình có thể bỏ sót node liền kề.

**Nếu node không cần xóa**

Cập nhật:

previous = current
current = next_node

Sau khi duyệt xong:
- Nếu head là None thì tail cũng phải là None.
- Nếu danh sách còn phần tử thì tail.next phải là None.

2.3. Chạy tay thuật toán

Danh sách ban đầu:

ZM001 - Bình minh trên phố - Hoàng Lan
ZM002 - Mưa đêm - Hoàng Lan
ZM003 - Đường về nhà - Minh Khôi
ZM004 - Phố cũ - Hoàng Lan
ZM005 - Gió qua thềm - Thu An
ZM006 - Ngày nắng - Thu An

Yêu cầu: Xóa tất cả bài của Hoàng Lan.

|Bước| Node current      | previous | Thao tác                        | Danh sách sau thao tác |
|----|-------------------|----------|---------------------------------|------------------------|
| 1  | ZM001 - Hoàng Lan | None     | Xóa node đầu, cập nhật head     | ZM002 → ZM003 → ZM004 → ZM005 → ZM006 |
| 2  | ZM002 - Hoàng Lan | None     | Xóa tiếp node đầu               | ZM003 → ZM004 → ZM005 → ZM006 |
| 3  | ZM003 - Minh Khôi | None     | Giữ lại node, cập nhật previous | ZM003 → ZM004 → ZM005 → ZM006 |
| 4  | ZM004 - Hoàng Lan | ZM003    | Xóa node giữa                   | ZM003 → ZM005 → ZM006 |
| 5  | ZM005 - Thu An    | ZM003    | Giữ lại node                    | ZM003 → ZM005 → ZM006 |
| 6  | ZM006 - Thu An    | ZM005    | Giữ lại node                    | ZM003 → ZM005 → ZM006 |

Kết quả cuối cùng:

ZM003 → ZM005 → ZM006

Các thuộc tính:
- head = ZM003
- tail = ZM006
- size = 3
- tail.next = None

Đã xóa thành công 3 bài của Hoàng Lan.

2.4. Xử lý các trường hợp đặc biệt

**Bẫy 1: Tên ca sĩ viết không thống nhất**

Sử dụng strip().title() trước khi thêm, đếm hoặc xóa.

**Bẫy 2: Nhiều bài liên tiếp ở đầu danh sách**

Khi xóa node đầu, previous vẫn là None. Vì vậy node đầu mới tiếp tục được kiểm tra, không bị bỏ sót.

**Bẫy 3: Xóa bài ở cuối danh sách**

Nếu current là tail thì cập nhật tail = previous.

Sau đó thêm bài mới bằng add_song(), node mới sẽ được nối đúng vào cuối danh sách.

**Bẫy 4: Xóa toàn bộ danh sách**

Nếu tất cả bài đều thuộc ca sĩ cần xóa:
- head = None
- tail = None
- size = 0

Danh sách vẫn có thể thêm bài mới bình thường.

**Bẫy 5: Ca sĩ không có bài nào**

Không thay đổi danh sách, không giảm size và trả về:

Không có bài nào của Lê Vy.

3. Mã giả

3.1. remove_by_artist

```text
remove_by_artist(artist):

    target = chuẩn hóa tên ca sĩ

    previous = None
    current = head
    removed_count = 0

    while current khác None:

        next_node = current.next

        Nếu ca sĩ của current bằng target:

            Nếu previous là None:
                head = next_node

            Ngược lại:
                previous.next = next_node

            Nếu current là tail:
                tail = previous

            size = size - 1
            removed_count = removed_count + 1

            current = next_node

        Ngược lại:

            previous = current
            current = next_node

    Nếu head là None:
        tail = None

    Ngược lại:
        tail.next = None

    Nếu removed_count = 0:
        Trả về thông báo không có bài

    Trả về thông báo số bài đã xóa
```

3.2. add_song

```text
add_song(code, title, artist):

    Chuẩn hóa code, title, artist

    Tạo node mới

    Nếu danh sách rỗng:
        head = node mới
        tail = node mới

    Ngược lại:
        tail.next = node mới
        tail = node mới

    size = size + 1

    Trả về thông báo đã thêm
```

3.3. count_by_artist

```text
count_by_artist(artist):

    target = chuẩn hóa tên ca sĩ

    count = 0
    current = head

    while current khác None:

        Nếu ca sĩ của current bằng target:
            count = count + 1

        current = current.next

    Trả về count
```

4. Big-O thời gian

Gọi n là số bài hát trong danh sách phát.

| Chức năng          | Big-O| Lý do |
|--------------------|------|-------|
| add_song()         | O(1) | Có sẵn tail nên thêm node vào cuối không cần duyệt danh sách. |
| count_by_artist()  | O(n) | Phải duyệt qua các node để đếm bài của ca sĩ. |
| remove_by_artist() | O(n) | Duyệt danh sách một lần, mỗi node chỉ được kiểm tra một lần. |
| to_lines()         | O(n) | Phải duyệt tất cả node để tạo danh sách hiển thị. |

Nếu gọi nhiều lần thao tác tìm và bỏ một bài

Nếu mỗi lần tìm và xóa một bài có thể phải duyệt tối đa n node, và thực hiện thao tác đó n lần thì:

O(n) × O(n) = O(n²)

Vì vậy, nếu cần xóa nhiều bài của cùng một ca sĩ, giải pháp tốt hơn là duyệt một lần và xóa trực tiếp các node phù hợp.

Thuật toán remove_by_artist có độ phức tạp O(n), hiệu quả hơn so với việc tìm và xóa từng bài nhiều lần.
