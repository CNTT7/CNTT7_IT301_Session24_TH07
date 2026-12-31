"""Chương trình menu dòng lệnh đếm ngày kỷ lục lượng sạc VinFast. Chạy: python main.py"""
from ngay_ky_luc import make_energy, parse_number, records_v1, records_v2, choose, add_day, compare, benchmark


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VINFAST - NGÀY KỶ LỤC LƯỢNG SẠC =====")
    print("1. Xem lượng sạc từng ngày")
    print("2. Chọn giải pháp")
    print("3. Tìm các ngày kỷ lục")
    print("4. Thêm ngày mới")
    print("5. Đối chiếu hai giải pháp")
    print("6. Đo so sánh hai giải pháp")
    print("7. Thoát")


def main():
    """Vòng lặp menu; bắt đầu với giải pháp 2; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    energy = make_energy()
    selected = records_v2
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-7): ").strip()
        match choice:
            case "1":
                print("Lượng sạc (kWh): " + ", ".join(str(v) for v in energy))
                print("Có %d ngày" % len(energy))
            case "2":
                text = input("Chọn giải pháp (1-2): ").strip()
                try:
                    selected = choose(text)
                    print("Đang dùng giải pháp " + text)
                except ValueError as error:
                    print("Lỗi: " + str(error))
            case "3":
                records = selected(energy)
                if records:
                    print("Có %d ngày kỷ lục: %s" % (len(records), ", ".join("ngày %d" % k for k in records)))
                else:
                    print("Có 0 ngày kỷ lục: không có")
            case "4":
                text = input("Lượng sạc của ngày mới (kWh): ").strip()
                try:
                    k = add_day(energy, text)
                    print("Đã thêm ngày %d: %d kWh" % (k, energy[-1]))
                except ValueError as error:
                    print("Lỗi: " + str(error))
            case "5":
                try:
                    seed = parse_number(input("Hạt giống: ").strip(), 0, 9999, "Hạt giống")
                    rounds = parse_number(input("Số bộ: ").strip(), 1, 5000, "Số bộ")
                    wrong, case = compare(records_v1, records_v2, seed, rounds)
                    if wrong == 0:
                        print("Hạt giống %d: hai giải pháp khớp cả %d bộ" % (seed, rounds))
                    else:
                        print("Hạt giống %d: lệch %d/%d bộ, bộ lệch đầu tiên %s" % (seed, wrong, rounds, case))
                except ValueError as error:
                    print("Lỗi: " + str(error))
            case "6":
                print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
                for n, old_ms, new_ms in benchmark():
                    print("n=%d | %g | %g" % (n, old_ms, new_ms))
            case "7":
                print("Tạm biệt!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 7.")


if __name__ == "__main__":
    main()
