"""Giao diện dòng lệnh cho sổ quỹ Circle K Lê Lợi."""
from so_quy import make_book, money, balance, running_balances, add_tx, totals, top_expenses, benchmark


def parse_count(text):
    try:
        count = int(text.strip())
    except (ValueError, AttributeError):
        raise ValueError("Số giao dịch phải là số nguyên dương")
    if count <= 0:
        raise ValueError("Số giao dịch phải là số nguyên dương")
    return count


def show_book(book):
    print("1. Toàn bộ kèm số dư  2. k giao dịch gần nhất")
    choice = input("Chọn cách xem: ").strip()
    if choice == "1":
        balances = running_balances(book)
        for tx, current in zip(book, balances):
            print(f"{tx[0]} | {tx[1]} | {money(tx[2])} | số dư {money(current)}")
    elif choice == "2":
        try:
            count = parse_count(input("Số giao dịch: "))
        except ValueError as error:
            print(f"Lỗi: {error}")
            return
        recent = book[-count:]
        for tx in reversed(recent):
            print(f"{tx[0]} | {tx[1]} | {money(tx[2])}")
    else:
        print("Lựa chọn không hợp lệ.")


def record_tx(book):
    kind = input("Loại (THU/CHI): ")
    amount = input("Số tiền (đồng): ")
    try:
        tx = add_tx(book, kind, amount)
        print(f"Đã ghi {tx[0]}. Số dư: {money(balance(book))}")
    except ValueError as error:
        print(f"Lỗi: {error}")


def show_report(book):
    print("1. Tổng thu chi và số dư  2. Top 3 khoản chi lớn nhất")
    choice = input("Chọn báo cáo: ").strip()
    if choice == "1":
        income, expense, current = totals(book)
        print(f"Tổng thu: {money(income)} | Tổng chi: {money(expense)} | Số dư: {money(current)}")
    elif choice == "2":
        expenses = top_expenses(book, 3)
        if not expenses:
            print("Chưa có khoản chi nào.")
        else:
            for index, tx in enumerate(expenses, 1):
                print(f"{index}. {tx[0]} | {tx[1]} | {money(tx[2])}")
    else:
        print("Lựa chọn không hợp lệ.")


def show_benchmark():
    rows = benchmark((20000, 40000, 80000))
    print("n | tính số dư (ms) | getsizeof list sổ (byte)")
    previous_time = None
    for n, elapsed_ms, size in rows:
        line = f"{n} | {elapsed_ms:.2f}"
        if previous_time is not None and previous_time > 0:
            line += f" (x{elapsed_ms / previous_time:.1f})"
        print(f"{line} | {size}")
        previous_time = elapsed_ms


def main():
    book = make_book()
    while True:
        print("===== CIRCLE K LÊ LỢI - SỔ QUỸ TRONG CA =====")
        print("1. Xem sổ quỹ")
        print("2. Ghi giao dịch")
        print("3. Báo cáo")
        print("4. Đo hiệu năng")
        print("5. Thoát")
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            show_book(book)
        elif choice == "2":
            record_tx(book)
        elif choice == "3":
            show_report(book)
        elif choice == "4":
            show_benchmark()
        elif choice == "5":
            print(f"Chốt ca với số dư {money(balance(book))}. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
