def add_item(inventory_list):
    while True:
        item_id = input("Nhập mã hàng hóa (ID): ").strip()
        if not item_id:
            print("ID không được để trống. Vui lòng nhập lại!")
            continue
        break
    while True:
        item_name = input("Nhập tên hàng hóa: ").strip()
        if not item_name:
            print("Tên hàng hóa không được để trống. Vui lòng nhập lại!")
            continue
        break
    while True:
        try:
            quantity = int(input("Nhập số lượng tồn kho: "))
            if quantity <= 0:
                print("Số lượng nhập kho phải là số nguyên lớn hơn 0. Vui lòng nhập lại!")
                continue
            break
        except ValueError:
            print("Số lượng phải là một số nguyên. Vui lòng nhập lại!")
    new_item = {
        "id": item_id,
        "name": item_name,
        "quantity": quantity
    }
    inventory_list.append(new_item)
    print("Thêm hàng hóa vào kho thành công!")
    return inventory_list
def update_quantity(inventory_list):
    print("—— CẬP NHẬT SỐ LƯỢNG TỒN KHO ——")
    item_id = input("Nhập mã hàng hóa cần sửa: ").strip()

    for item in inventory_list:
        if item["id"] == item_id:
            print(f"Tìm thấy hàng hóa: {item['name']} (Số lượng hiện tại: {item['quantity']})")
            while True:
                try:
                    new_qty = int(input("Nhập số lượng mới: "))
                    if new_qty <= 0:
                        print("Số lượng cập nhật phải lớn hơn 0. Vui lòng nhập lại!")
                        continue
                    item["quantity"] = new_qty
                    print("Cập nhật số lượng thành công!")
                    return inventory_list
                except ValueError:
                    print("Số lượng phải là một số nguyên. Vui lòng nhập lại!")
                    
    print(f"Không tìm thấy hàng hóa có mã [{item_id}]!")
    return inventory_list
def show_menu():
    inventory = [
        {'id': 'G01', 'name': 'Gạo tẻ', 'quantity': 50},
        {'id': 'G02', 'name': 'Mì tôm', 'quantity': 120}
    ]
    while True:
        print("\n========================================")
        print(" QUẢN LÝ KHO HÀNG - GROCERY STORE")
        print("========================================")
        print("1. Xem danh sách hàng tồn kho")
        print("2. Nhập thêm hàng hóa mới")
        print("3. Cập nhật số lượng tồn kho theo ID")
        print("4. Thoát chương trình")
        choice = input("Mời bạn chọn chức năng (1-4): ").strip()
        match choice:
            case "1":
                if not inventory:
                    print("Kho hàng hiện tại đang trống!")
                else:
                    print("\n—— DANH SÁCH HÀNG TỒN KHO ——")
                    print(f"{'Mã hàng':<12}{'Tên hàng hóa':<25}{'Số lượng':<10}")
                    print("-" * 47)
                    for item in inventory:
                        print(f"{item['id']:<12}{item['name']:<25}{item['quantity']:<10}")
            case "2":
                inventory = add_item(inventory)
            case "3":
                inventory = update_quantity(inventory)
            case "4":
                print("Đã thoát chương trình.")
                break
            case _:
                print("Lựa chọn không hợp lệ. Vui lòng nhập lại từ 1 đến 4!")
show_menu()