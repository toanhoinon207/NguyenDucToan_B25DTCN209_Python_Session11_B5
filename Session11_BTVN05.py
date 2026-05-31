product_list = [
    {"product_id": "SP001", "product_name": "Áo polo nam", "price": 299000, "quantity": 20, "sold": 5, "returned": 1, "discount": 0},
    { "product_id": "SP002","product_name": "Quần kaki nam","price": 399000,"quantity": 8,"sold": 3,"returned": 0,"discount": 10},
    {"product_id": "SP003","product_name": "Váy công sở nữ","price": 459000,"quantity": 3,"sold": 7,"returned": 1,"discount": 15}
]

while True:
    print("""
===== HỆ THỐNG QUẢN LÝ GIAO DỊCH CỬA HÀNG YODY =====
1. Hiển thị danh sách sản phẩm
2. Bán sản phẩm cho khách hàng
3. Xử lý đổi trả sản phẩm
4. Áp dụng giảm giá cho sản phẩm
5. Nhập thêm hàng vào kho cửa hàng
6. Thoát chương trình""")
    try:
        choice = int(input("Nhập lựa chọn: "))
        if choice == 1:
            if len(product_list) == 0:
                print("Danh sách sản phẩm hiện đang trống.")
            else:
                print("Danh sách sản phẩm hiện tại:")
                for index, product in enumerate(product_list, start = 1):
                    if product['quantity'] == 0:
                        status = "Hết hàng"
                    elif product['quantity'] <= 5:
                        status = "Sắp hết hàng"
                    else:
                        status = "Còn hàng"
                    print(f"{index}. Mã SP: {product['product_id']} | Tên: {product['product_name']} | Giá: {product['price']} | Tồn kho: {product['quantity']} | Đã bán: {product['sold']} | Đổi trả: {product['returned']} | Giảm giá: {product['discount']}% | Trạng thái: {status}")
        elif choice == 2:
            product_id = input("Nhập mã sản phẩm khách muốn mua: ").strip().upper()
            found = False
            for product in product_list:
                if product['product_id'] == product_id:
                    found = True
                    quantity_buy = int(input("Nhập số lượng khách mua: "))
                    if quantity_buy <= 0:
                        print("Số lượng không hợp lệ")
                        break
                    if quantity_buy > product["quantity"]:
                        print("Số lượng trong kho không đủ để bán")
                        break
                    price_after_discount = product['price'] * (100 - product['discount']) / 100
                    total_price = price_after_discount * quantity_buy
                    product['quantity'] -= quantity_buy
                    product['sold'] += quantity_buy
                    print("Tổng tiền khách cần thanh toán:", total_price)
                    break
            if found == False:
                print("Không tìm thấy sản phẩm cần bán")
        elif choice == 3:
            product_id = input("Nhập mã sản phẩm khách muốn đổi/trả: ").strip().upper()
            found = False
            for product in product_list:
                if product["product_id"] == product_id:
                    found = True
                    return_quantity = int(input("Nhập số lượng đổi/trả: "))
                if return_quantity <= 0:
                    print("Số lượng đổi/trả không hợp lệ")
                    break
                return_quantity = int(return_quantity)
                if return_quantity > product["sold"]:
                    print("Số lượng đổi/trả không được vượt quá số lượng đã bán")
                    break
                refund_price = (product["price"] * (100 - product["discount"])/ 100)
                refund_money = refund_price * return_quantity
                product["sold"] -= return_quantity
                product["quantity"] += return_quantity
                product["returned"] += return_quantity
                print(f"Số tiền hoàn lại cho khách: {refund_money}")
                break
            if not found:
                print("Không tìm thấy sản phẩm cần đổi/trả")
        elif choice == 4:
            product_id = input("Nhập mã sản phẩm cần áp dụng giảm giá: ").strip().upper()
            found = False
            for product in product_list:
                if product["product_id"] == product_id:
                    found = True
                    discount = int(input("Nhập phần trăm giảm giá: "))
                    if discount < 0 or discount > 70:
                        print("Phần trăm giảm giá không hợp lệ")
                        break
                    product["discount"] = int(discount)
                    print("Áp dụng giảm giá thành công")
                    break
            if not found:
                print("Không tìm thấy sản phẩm")
        elif choice == 5:
            product_id = input("Nhập mã sản phẩm cần nhập thêm: ").strip().upper()
            found = False
            for product in product_list:
                if product["product_id"] == product_id:
                    found = True
                    add_quantity = int(input("Nhập số lượng nhập thêm: "))
                    if add_quantity <= 0:
                        print("Số lượng nhập thêm không hợp lệ")
                        break
                    add_quantity = int(add_quantity)
                    product["quantity"] += add_quantity
                    print("Nhập thêm hàng thành công")
                    break
            if not found:
                print("Không tìm thấy sản phẩm")
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
    except:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")