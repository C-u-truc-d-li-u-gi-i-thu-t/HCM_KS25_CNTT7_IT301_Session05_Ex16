"""Xoay vòng danh sách tài xế ưu tiên tại điểm đón sân bay của GrabCar."""


def rotate_v1(drivers, k):
    """Xoay bằng cắt ghép list; O(n) thời gian và O(n) bộ nhớ phụ."""
    if not drivers:
        return []

    shift = k % len(drivers)
    return drivers[shift:] + drivers[:shift]


def rotate_v2(drivers, k):
    """Xoay bằng chỉ số modulo; O(n) thời gian và O(n) bộ nhớ phụ."""
    length = len(drivers)
    if length == 0:
        return []

    shift = k % length
    return [drivers[(shift + i) % length] for i in range(length)]


def next_round_message(drivers, k):
    """Tạo thông báo từ list xoay bằng v1; O(n) thời gian và O(n) bộ nhớ phụ."""
    rotated = rotate_v1(drivers, k)
    if not rotated:
        return "Chưa có tài xế nào trong hàng."

    next_drivers = ", ".join(rotated[1:3])
    return (
        f"Sau {k} lượt, tài xế ưu tiên: {rotated[0]}, "
        f"tiếp theo: {next_drivers}"
    )


if __name__ == "__main__":
    drivers = ["An", "Bình", "Chi", "Dũng", "Em"]
    print(rotate_v2(drivers, 2))
    print(next_round_message(drivers, 2))
    print(next_round_message(drivers, 7))
    print(next_round_message(drivers, -1))
    print(next_round_message([], 3))
    fleet = [f"TX{k}" for k in range(100000)]
    print(next_round_message(fleet, 99999), "| danh sách gốc:", fleet[0])
