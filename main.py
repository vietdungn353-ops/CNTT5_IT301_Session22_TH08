"""Chương trình menu dòng lệnh tìm kỳ dòng tiền thấp nhất Techcombank. Chạy: python main.py"""
from dong_tien import make_flows, check_days, choose, scan_many, benchmark


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TECHCOMBANK - KỲ DÒNG TIỀN THẤP NHẤT =====")
    print("1. Xem dòng tiền từng ngày")
    print("2. Chọn giải pháp")
    print("3. Tìm kỳ thấp nhất")
    print("4. Tìm cho nhiều độ dài kỳ")
    print("5. Đo so sánh hai giải pháp")
    print("6. Thoát")


def show_period(k, start, total):
    """Có sẵn. In một kỳ: "Kỳ 3 ngày: ngày 6 đến 8, dòng tiền ròng -41 triệu"."""
    print("Kỳ %d ngày: ngày %d đến %d, dòng tiền ròng %+d triệu" % (k, start, start + k - 1, total))


def main():
    """Vòng lặp menu; bắt đầu với giải pháp 2; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    flows = make_flows()
    current_version = 2
    current_find = choose("2")

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            formatted = ", ".join(f"{val:+d}" for val in flows)
            print(f"Dòng tiền ròng (triệu đồng): {formatted}")
            print(f"Có {len(flows)} ngày")

        elif choice == "2":
            pick = input("Chọn giải pháp (1 hoặc 2): ")
            try:
                current_find = choose(pick)
            except ValueError as error:
                print(f"Lỗi: {error}")
                continue
            current_version = 1 if pick.strip() == "1" else 2
            print(f"Đang dùng giải pháp {current_version}")

        elif choice == "3":
            raw_days = input("Số ngày của kỳ: ")
            try:
                k = check_days(raw_days, len(flows))
            except ValueError as error:
                print(f"Lỗi: {error}")
                continue
            start, total = current_find(flows, k)
            show_period(k, start, total)

        elif choice == "4":
            raw_list = input("Các độ dài kỳ (vd 3; 5; 7): ")
            try:
                items = scan_many(current_find, flows, raw_list)
            except ValueError as error:
                print(f"Lỗi: {error}")
                continue
            for k, start, total in items:
                show_period(k, start, total)

        elif choice == "5":
            rows = benchmark()
            print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
            for n, t1, t2 in rows:
                print(f"n={n} | {t1:.2f} | {t2:.2f}")

        elif choice == "6":
            print("Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")


if __name__ == "__main__":
    main()
