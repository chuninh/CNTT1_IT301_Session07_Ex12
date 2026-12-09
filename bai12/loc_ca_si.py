"""loc_ca_si.py - Quản lý danh sách phát theo ca sĩ bằng danh sách liên kết đơn."""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class ArtistPlaylist:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def add_song(self, code, title, artist):
        """Thêm bài vào cuối danh sách phát O(1)."""

        code = code.strip().upper()
        title = title.strip()
        artist = artist.strip().title()

        song = f"{code} - {title} - {artist}"
        new_node = Node(song)

        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            # Nối node mới vào sau node cuối.
            self.tail.next = new_node
            self.tail = new_node

        self.size += 1

        return f"Đã thêm: {song}"

    def count_by_artist(self, artist):
        """Đếm số bài của một ca sĩ O(n)."""

        artist = artist.strip().title()

        count = 0
        current = self.head

        while current is not None:
            song_artist = current.value.split(" - ")[2]

            if song_artist == artist:
                count += 1

            current = current.next

        return count

    def remove_by_artist(self, artist):
        """Xóa tất cả bài của một ca sĩ O(n)."""

        artist = artist.strip().title()

        previous = None
        current = self.head
        removed_count = 0

        while current is not None:
            next_node = current.next

            song_artist = current.value.split(" - ")[2]

            if song_artist == artist:

                # Nếu node cần xóa nằm ở đầu danh sách.
                if previous is None:
                    self.head = next_node

                else:
                    # Bỏ qua node hiện tại.
                    previous.next = next_node

                # Nếu xóa node cuối thì cập nhật tail.
                if current is self.tail:
                    self.tail = previous

                self.size -= 1
                removed_count += 1

                # Không di chuyển previous vì node tiếp theo
                # cũng có thể thuộc ca sĩ cần xóa.
                current = next_node

            else:
                # Chỉ di chuyển previous khi giữ lại node.
                previous = current
                current = next_node

        # Nếu danh sách đã bị xóa hết.
        if self.head is None:
            self.tail = None

        else:
            self.tail.next = None

        if removed_count == 0:
            return f"Không có bài nào của {artist}."

        return f"Đã bỏ {removed_count} bài của {artist}."

    def to_lines(self):
        """Hiển thị danh sách phát."""

        if self.head is None:
            return ["Danh sách phát đang trống."]

        result = []
        current = self.head
        index = 1

        while current is not None:
            result.append(f"{index}. {current.value}")

            index += 1
            current = current.next

        return result


if __name__ == "__main__":

    playlist = ArtistPlaylist()

    print(playlist.add_song(
        "ZM001", "Bình minh trên phố", "Hoàng Lan"
    ))

    print(playlist.add_song(
        "ZM002", "Mưa đêm", "Hoàng Lan"
    ))

    print(playlist.add_song(
        "ZM003", "Đường về nhà", "Minh Khôi"
    ))

    print(playlist.add_song(
        "ZM004", "Phố cũ", "Hoàng Lan"
    ))

    print(playlist.add_song(
        "ZM005", "Gió qua thềm", "Thu An"
    ))

    print(playlist.add_song(
        "ZM006", "Ngày nắng", "Thu An"
    ))

    print(
        "Số bài của Hoàng Lan:",
        playlist.count_by_artist("Hoàng Lan")
    )

    print(playlist.remove_by_artist("Hoàng Lan"))

    for line in playlist.to_lines():
        print(line)

    print(playlist.remove_by_artist("Lê Vy"))

    print(playlist.remove_by_artist("Thu An"))

    print(
        "Số bài:", playlist.size,
        "| bài cuối:", playlist.tail.value
    )

    print(playlist.add_song(
        "ZM007", "Đêm thành phố", "Minh Khôi"
    ))

    print(playlist.remove_by_artist("Minh Khôi"))

    for line in playlist.to_lines():
        print(line)