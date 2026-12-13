"""Kiểm tra thẻ định dạng trong mô tả sản phẩm người bán đăng lên Tiki."""


def find_tags(text):
    """Có sẵn. List các bộ (vị trí, thẻ) theo thứ tự xuất hiện; thẻ là chuỗi dạng <ten>, </ten> hoặc <ten/> với ten chỉ gồm chữ cái."""
    tags = []
    i = 0
    while i < len(text):
        if text[i] == "<":
            end = text.find(">", i)
            if end != -1:
                inner = text[i + 1 : end]
                core = inner[1:] if inner.startswith("/") else inner
                core = (
                    core[:-1]
                    if core.endswith("/") and not inner.startswith("/")
                    else core
                )
                if core.isalpha():
                    tags.append((i, text[i : end + 1]))
                    i = end + 1
                    continue
        i += 1
    return tags


def check_tags(text):
    """None nếu mọi thẻ mở, đóng đúng cặp và đúng thứ tự lồng; ngược lại là dòng mô tả lỗi đầu tiên."""
    tags = find_tags(text)
    stack = []

    for position, tag in tags:
        lower_tag = tag.lower()

        # Bỏ qua thẻ tự đóng
        if lower_tag.endswith("/>"):
            continue

        # Thẻ mở
        if not lower_tag.startswith("</"):
            name = lower_tag[1:-1]
            stack.append((name, position))

        # Thẻ đóng
        else:
            name = lower_tag[2:-1]

            if not stack:
                return f"Thẻ {tag} ở vị trí {position} không có thẻ mở"

            open_name, open_position = stack[-1]

            if name != open_name:
                return (
                    f"Thẻ {tag} ở vị trí {position} "
                    f"không khớp với <{open_name}> ở vị trí {open_position}"
                )

            stack.pop()

    # Kiểm tra thẻ mở chưa được đóng
    if stack:
        open_name, open_position = stack[-1]
        return f"Thẻ <{open_name}> ở vị trí {open_position} chưa đóng"

    return None


def review_message(text):
    """Dòng kết quả duyệt mô tả."""
    error = check_tags(text)

    if error is not None:
        return f"Từ chối: {error}"

    count = len(find_tags(text))
    return f"Hợp lệ ({count} thẻ)."


if __name__ == "__main__":
    samples = [
        "<b>Tai nghe</b> <i>chống ồn</i><br/>Pin <b>30 giờ</b>",
        "<b>Giảm <i>50%</b></i>",
        "Giá < 100k, </u>bảo hành 12 tháng",
        "<B>Hàng chính hãng</b>",
        "<ul><li>Màu đen<li>Màu trắng</ul>",
        "Không có thẻ nào",
    ]
    for text in samples:
        print(review_message(text))
