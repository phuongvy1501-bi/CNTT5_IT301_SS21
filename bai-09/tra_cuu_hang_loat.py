"""Tra cứu hàng loạt mã vận đơn ở bưu cục GHN bằng tìm kiếm nhị phân có đếm bước."""


def normalize(code):
    """Có sẵn. Bỏ khoảng trắng hai đầu, đổi sang chữ hoa."""
    return code.strip().upper()


def is_strictly_sorted(codes):
    """True nếu codes tăng ngặt (đã xếp tăng dần, không có mã trùng).

    Ý tưởng: tăng ngặt khi mỗi mã nhỏ hơn HẲN mã đứng sau, nên chỉ cần xét n - 1 cặp kề nhau; gặp cặp
    "lớn hơn hoặc bằng" (đảo thứ tự hoặc trùng) thì False ngay. List rỗng hoặc một mã không có cặp nào nên hợp lệ.
    Độ phức tạp: thời gian O(n), bộ nhớ phụ O(1).
    """
    for k in range(len(codes) - 1):
        if codes[k] >= codes[k + 1]:
            return False
    return True


def find_code(codes, code):
    """Tìm nhị phân code trong codes tăng ngặt; trả (vị trí hoặc None, số lần xét codes[mid]).

    Ý tưởng: giữ đoạn [lo, hi] còn có thể chứa code; mỗi vòng xét phần tử giữa mid, bằng thì trả về,
    nhỏ hơn code thì bỏ nửa trái (lo = mid + 1), lớn hơn thì bỏ nửa phải (hi = mid - 1). Bỏ luôn mid vì đã xét,
    nên đoạn ngắn đi ít nhất một phần tử và hàm luôn dừng.
    Độ phức tạp: thời gian O(log n) (nhiều nhất floor(log2 n) + 1 lần xét), bộ nhớ phụ O(1).
    """
    lo = 0
    hi = len(codes) - 1
    steps = 0
    while lo <= hi:
        mid = (lo + hi) // 2
        steps += 1  # đếm một bước mỗi lần xét codes[mid], kể cả lần tìm thấy
        if codes[mid] == code:
            return mid, steps
        elif codes[mid] < code:
            lo = mid + 1
        else:
            hi = mid - 1
    return None, steps


def lookup_report(codes, queries):
    """List dòng báo cáo cho từng lượt tra và một dòng tổng; list mã sai thứ tự trả một dòng thông báo.

    Ý tưởng: kiểm tra thứ tự của codes MỘT LẦN ở đầu (không kiểm tra trong từng lượt tra); sai thì trả một dòng
    thông báo và không tra gì. Sau đó với mỗi mã cần tra: chuẩn hóa (normalize), mã rỗng thì bỏ qua và không tính
    lượt; còn lại tìm nhị phân (find_code) và cộng dồn số bước. Số bước tuần tự của một lượt tính bằng công thức
    (vị trí + 1 nếu có, len(codes) nếu không có), không chạy tuần tự thật.
    Độ phức tạp: O(n + q log n) cho n mã và q lượt tra (O(n) kiểm tra thứ tự, mỗi lượt O(log n)); bộ nhớ phụ O(q).
    """
    if not is_strictly_sorted(codes):
        return ["Danh sách mã chưa xếp tăng dần hoặc có mã trùng"]
    lines = []
    lookups = 0
    binary_steps = 0
    linear_steps = 0
    for query in queries:
        clean = normalize(query)
        if clean == "":
            lines.append("(trống): bỏ qua")
            continue
        position, steps = find_code(codes, clean)
        lookups += 1
        binary_steps += steps
        if position is None:
            lines.append(f"{clean}: không có, {steps} bước")
            linear_steps += len(codes)  # tuần tự phải xét cả danh sách mới kết luận không có
        else:
            lines.append(f"{clean}: vị trí {position}, {steps} bước")
            linear_steps += position + 1  # tuần tự dừng ở lần xét thứ vị trí + 1
    lines.append(f"Tổng: {lookups} lượt, {binary_steps} bước nhị phân, {linear_steps} bước tuần tự")
    return lines


if __name__ == "__main__":
    codes = ["GH10021", "GH10047", "GH10052", "GH10088", "GH10113", "GH10160", "GH10194", "GH10230"]
    for line in lookup_report(codes, ["GH10088", " gh10021 ", "GH10230", "GH10100", "  "]):
        print(line)
    print(lookup_report(["GH10047", "GH10021", "GH10088"], ["GH10021"]))
    print(lookup_report(["GH10021", "GH10021"], ["GH10021"]))
    print(lookup_report([], ["GH10021"]))
