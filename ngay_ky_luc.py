"""Đếm ngày kỷ lục lượng sạc ở trạm VinFast bằng hai giải pháp, đối chiếu hai giải pháp theo hạt giống và đo thời gian."""
import random
import timeit


def make_energy():
    """Có sẵn. Lượng điện sạc mỗi ngày (kWh) của một trạm, ngày 1 là phần tử đầu."""
    return [420, 380, 510, 510, 470, 640, 300, 640, 655, 120]


def parse_number(text, low, high, name):
    """Có sẵn. Đọc số nguyên từ low đến high; sai thì báo "<name> phải là số nguyên từ <low> đến <high>"."""
    t = text.strip()
    if not t.isdigit() or not low <= int(t) <= high:
        raise ValueError("%s phải là số nguyên từ %d đến %d" % (name, low, high))
    return int(t)


def records_v1(energy):
    """Giải pháp 1 (vét cạn): list các NGÀY kỷ lục (đếm từ 1), tức ngày có lượng sạc lớn hơn hẳn MỌI ngày trước đó; với mỗi ngày, so lại với từng ngày đứng trước. Ngày 1 luôn là kỷ lục."""
    records = []
    for k in range(len(energy)):
        is_record = True
        for j in range(k):
            if energy[j] >= energy[k]:
                is_record = False
                break
        if is_record:
            records.append(k + 1)
    return records


def records_v2(energy):
    """Giải pháp 2: cùng kết quả với records_v1 nhưng chỉ duyệt một lượt, nhớ lượng sạc lớn nhất đã gặp."""
    records = []
    best = None
    for k, value in enumerate(energy):
        if k == 0 or value > best:
            records.append(k + 1)
            best = value
    return records


def choose(text):
    """Trả hàm ứng với giải pháp "1" hoặc "2" (cho phép khoảng trắng hai đầu)."""
    text = text.strip()
    if text == "1":
        return records_v1
    if text == "2":
        return records_v2
    raise ValueError("Giải pháp phải là 1 hoặc 2")


def add_day(energy, text):
    """Thêm lượng sạc của một ngày mới (số nguyên từ 0 đến 100000) vào cuối energy; trả số thứ tự của ngày vừa thêm."""
    value = parse_number(text, 0, 100000, "Lượng sạc")
    energy.append(value)
    return len(energy)


def random_case(rng, max_size, max_value):
    """Sinh một bộ: gọi rng.randint(0, max_size) lấy số ngày, rồi với mỗi ngày gọi rng.randint(0, max_value)."""
    size = rng.randint(0, max_size)
    return [rng.randint(0, max_value) for k in range(size)]


def compare(first, second, seed, rounds, max_size=8, max_value=5):
    """Tạo random.Random(seed), sinh rounds bộ bằng random_case, so first với second trên bản sao của từng bộ. Trả (số bộ lệch, bộ lệch đầu tiên hoặc None)."""
    rng = random.Random(seed)
    wrong = 0
    first_case = None
    for k in range(rounds):
        case = random_case(rng, max_size, max_value)
        if first(list(case)) != second(list(case)):
            if wrong == 0:
                first_case = case
            wrong += 1
    return wrong, first_case


def benchmark(sizes=(500, 1000, 2000)):
    """Có sẵn. Mỗi n một dòng (n, ms giải pháp 1, ms giải pháp 2) trên trường hợp xấu nhất của giải pháp 1: lượng sạc tăng dần."""
    rows = []
    for size in sizes:
        energy = list(range(size))
        rows.append((size, min(timeit.repeat(lambda: records_v1(energy), number=1, repeat=3)) * 1000,
                     min(timeit.repeat(lambda: records_v2(energy), number=1, repeat=3)) * 1000))
    return rows
