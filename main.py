"""Chương trình menu dòng lệnh bảng thông báo Tiki. Chạy: python main.py"""
from thong_bao import make_feed, push, latest, notice_at, bench_front, bench_index

FRONT_SIZES = (10000, 20000, 40000)
INDEX_SIZES = (2000, 4000, 8000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TIKI - THÔNG BÁO ĐƠN HÀNG =====")
    print("1. Xem các thông báo mới nhất")
    print("2. Thêm thông báo")
    print("3. Xem thông báo theo thứ tự")
    print("4. Đo so sánh với list")
    print("5. Thoát")


def do_latest(feed):
    """Chức năng 1: in k thông báo mới nhất."""
    print("Số thông báo:", end=" ")
    k_text = input()
    try:
        result = latest(feed, k_text)
    except ValueError as error:
        print("Lỗi:", error)
        return
    for i in range(len(result)):
        print(str(i + 1) + ".", result[i])


def do_push(feed):
    """Chức năng 2: thêm một thông báo mới."""
    print("Nội dung:", end=" ")
    text = input()
    try:
        push(feed, text)
    except ValueError as error:
        print("Lỗi:", error)
        return
    print("Đã thêm. Có", feed.size, "thông báo.")


def do_notice_at(feed):
    """Chức năng 3: in thông báo thứ i."""
    print("Thứ tự:", end=" ")
    i_text = input()
    try:
        text = notice_at(feed, i_text)
    except ValueError as error:
        print("Lỗi:", error)
        return
    print(text)


def do_bench():
    """Chức năng 4: menu phụ đo so sánh với list."""
    print()
    print("1. Thêm n phần tử vào đầu")
    print("2. Đọc vị trí rải đều")
    choice = input("Chọn phép đo (1-2): ")
    if choice == "1":
        rows = bench_front(FRONT_SIZES)
    elif choice == "2":
        rows = bench_index(INDEX_SIZES)
    else:
        print("Lựa chọn không hợp lệ.")
        return
    print("n | list (ms) | danh sách liên kết (ms)")
    for n, ms_list, ms_feed in rows:
        print(n, "|", round(ms_list, 2), "|", round(ms_feed, 2))


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    feed = make_feed()
    show_menu()
    while True:
        choice = input("Chọn chức năng (1-5): ")
        if choice == "1":
            do_latest(feed)
        elif choice == "2":
            do_push(feed)
        elif choice == "3":
            do_notice_at(feed)
        elif choice == "4":
            do_bench()
        elif choice == "5":
            print("Cảm ơn bạn đã mua sắm trên Tiki!")
            break
        else:
            if not choice.strip().isdigit():
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
            else:
                print("Lựa chọn không hợp lệ.")
        show_menu()


if __name__ == "__main__":
    main()
