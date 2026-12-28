"""Bảng xếp hạng shop theo điểm đánh giá trên Lazada."""


def normalize(code):
    """Có sẵn. Bỏ khoảng trắng hai đầu, đổi sang chữ hoa."""
    return code.strip().upper()


def is_valid_code(code):
    """Có sẵn. Mã shop hợp lệ: SL và đúng 3 chữ số, ví dụ SL101."""
    return len(code) == 5 and code[:2] == "SL" and code[2:].isdigit()


class SellerRanking:
    def __init__(self):
        # Tự chọn các thuộc tính lưu bảng xếp hạng (không dùng sort(), sorted()).
        self.ratings = {} #tra điểm cũ
        self.entries = [] #danh sách tuple

    @staticmethod
    def _is_valid_rating(rating):
        return isinstance(rating, (int, float)) and not isinstance(rating, bool) and 0 <= rating <= 5

    def _lower_bound(self, item):
        # Tìm vị trí đầu tiên có entries[mid] >= item theo thứ tự (-rating, code)
        lo, hi = 0, len(self.entries)
        while lo < hi:
            mid = (lo + hi) // 2
            if self.entries[mid] < item:
                lo = mid + 1
            else:
                hi = mid
        return lo

    def _insert_sorted(self, item):
        # Chèn đúng ý tưởng 1 lượt Insertion sort bằng dịch phải, không dùng list.insert()
        pos = self._lower_bound(item)
        self.entries.append(None)
        for i in range(len(self.entries) - 1, pos, -1):
            self.entries[i] = self.entries[i - 1]
        self.entries[pos] = item

    def _remove_sorted(self, item):
        # Xóa bản cũ bằng dịch trái trước khi chèn lại để không bị trùng shop
        pos = self._lower_bound(item)
        if pos >= len(self.entries) or self.entries[pos] != item:
            return False
        for i in range(pos, len(self.entries) - 1):
            self.entries[i] = self.entries[i + 1]
        self.entries.pop()
        return True

    def add(self, code, rating):
        """Thêm shop mới với điểm rating (0 đến 5); trả về thông báo."""
        code = normalize(code)
        if not is_valid_code(code):
            return f"Mã không hợp lệ: {code}"
        if not self._is_valid_rating(rating):
            return f"Điểm không hợp lệ: {rating}"
        if code in self.ratings:
            return f"Shop đã có: {code}"

        self.ratings[code] = rating
        self._insert_sorted((-rating, code))
        return f"Đã thêm {code}: {rating} sao"

    def update(self, code, rating):
        """Đổi điểm của shop đã có, giữ bảng đúng thứ tự; trả về thông báo."""
        code = normalize(code)
        if not self._is_valid_rating(rating):
            return f"Điểm không hợp lệ: {rating}"
        if code not in self.ratings:
            return f"Không có shop {code}"

        old_rating = self.ratings[code]
        # Bắt buộc xóa bản cũ trước khi chèn bản mới để tránh shop xuất hiện 2 lần
        self._remove_sorted((-old_rating, code))
        self.ratings[code] = rating
        self._insert_sorted((-rating, code))
        return f"Đã cập nhật {code}: {old_rating} -> {rating} sao"

    def top(self, k):
        """List k dòng đầu bảng dạng "1. SL103 4.9 sao"; k <= 0 trả về []."""
        if k <= 0:
            return []
        limit = min(k, len(self.entries))
        result = []
        for i in range(limit):
            neg_rating, code = self.entries[i]
            rating = 0.0 if neg_rating == 0 else -neg_rating
            result.append(f"{i + 1}. {code} {rating} sao")
        return result

    def rank_of(self, code):
        """Thông báo hạng của shop dạng "SL103 đứng thứ 2/4"."""
        code = normalize(code)
        if code not in self.ratings:
            return f"Không có shop {code}"
        target = (-self.ratings[code], code)
        pos = self._lower_bound(target)
        if pos >= len(self.entries) or self.entries[pos] != target:
            return f"Không có shop {code}"
        return f"{code} đứng thứ {pos + 1}/{len(self.entries)}"


if __name__ == "__main__":
    ranking = SellerRanking()
    for code, rating in (("SL101", 4.6), ("SL102", 4.9), (" sl103 ", 4.6), ("SL1A4", 4.0),
                         ("SL104", 5.3), ("SL101", 3.0), ("SL105", 3.8)):
        print(ranking.add(code, rating))
    print("\n".join(ranking.top(3)))
    print(ranking.update("SL105", 4.95))
    print(ranking.update("SL999", 4.0))
    print(ranking.rank_of("sl103"), "|", ranking.rank_of("SL105"))
    print(ranking.top(0), len(ranking.top(10)))
