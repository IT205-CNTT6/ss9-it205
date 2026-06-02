order_list = ["GE001", "GE002", "GE003"]

while True:
    print("""
======= MENU =======
1. Hiển thị danh sách
2. Thêm đơn hàng
3. Xóa đơn hàng
4. Thoát
""")

    choice = int(input("Nhập lựa chọn: "))

    if choice == 1:
        if len(order_list) == 0:
            print("Danh sách đơn hàng hiện đang trống.")
        else:
            print("Danh sách đơn hàng hiện tại:")
            for i in range(len(order_list)):
                print(i + 1, order_list[i])

    elif choice == 2:
        new_order = input("Nhập mã đơn hàng mới: ")
        order_list.append(new_order)
        print("Đã thêm thành công!")

    elif choice == 3:
        remove_order = input("Nhập mã đơn hàng cần xóa: ")
        if remove_order in order_list:
            order_list.remove(remove_order)
            print("Đã xóa thành công!")
        else:
            print("Không tìm thấy mã đơn hàng!")

    elif choice == 4:
        print("Thoát chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ!")