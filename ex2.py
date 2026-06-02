express_orders = ["GE101", "GE102", "GE103"]

add_order = input("Thêm đơn hàng mới và cuối danh sách: ")
express_orders.append(add_order)

insert_order = input("Thêm đơn hàng hỏa tốc và đầu: ")
express_orders.insert(0,insert_order)

update_index = int(input("Nhập vị trí cần cập nhật: "))
update_order = input("Cập nhật đơn hàng nhập sai: ")
express_orders[update_index] = update_order

remove_order = input("Xóa đơn hàng bị khách hủy: ")
express_orders.remove(remove_order)

first_order = express_orders.pop(0)

print(first_order)
print(express_orders)