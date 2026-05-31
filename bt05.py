# Khởi tạo danh sách sản phẩm ban đầu
product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5,
        "returned": 1,
        "discount": 0
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3,
        "returned": 0,
        "discount": 10
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7,
        "returned": 1,
        "discount": 15
    }
]

# Vòng lặp chính của chương trình
while True:
    print("\n===== HỆ THỐNG QUẢN LÝ GIAO DỊCH CỬA HÀNG YODY =====")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Xử lý đổi trả sản phẩm")
    print("4. Áp dụng giảm giá cho sản phẩm")
    print("5. Nhập thêm hàng vào kho cửa hàng")
    print("6. Thoát chương trình")
    
    choice = input("> Nhập lựa chọn của bạn (1-6): ").strip()

    match choice:
        
        # Chức năng 1: Hiển thị danh sách sản phẩm
        case "1":
            print()
            if len(product_list) == 0:
                print("Danh sách sản phẩm hiện đang trống.")
            else:
                print("Danh sách sản phẩm hiện tại:")
                for i in range(len(product_list)):
                    p = product_list[i]
                    
                    # Xác định trạng thái tồn kho
                    if p["quantity"] == 0:
                        status = "Hết hàng"
                    elif p["quantity"] <= 5:
                        status = "Sắp hết hàng"
                    else:
                        status = "Còn hàng"
                        
                    print(f"{i + 1}. Mã SP: {p['product_id']} | Tên: {p['product_name']} | Giá: {p['price']} | Tồn kho: {p['quantity']} | Đã bán: {p['sold']} | Đổi trả: {p['returned']} | Giảm giá: {p['discount']}% | Trạng thái: {status}")

        # Chức năng 2: Bán sản phẩm
        case "2":
            print()
            raw_id = input("- Nhập mã sản phẩm khách muốn mua: ")
            buy_id = raw_id.strip().upper()  # Bẫy 1
            
            found_index = -1
            for i in range(len(product_list)):
                if product_list[i]["product_id"] == buy_id:
                    found_index = i
                    break
                    
            if found_index == -1:
                print("[!] Không tìm thấy sản phẩm cần bán.")  # Bẫy 2
            else:
                try:
                    buy_qty = int(input("- Nhập số lượng khách mua: "))
                    
                    if buy_qty <= 0:
                        print("[!] Số lượng mua không hợp lệ.")
                    elif buy_qty > product_list[found_index]["quantity"]:
                        print("[!] Số lượng trong kho không đủ để bán.")  # Bẫy 3
                    else:
                        # Hợp lệ: Xử lý giao dịch
                        p = product_list[found_index]
                        p["quantity"] -= buy_qty
                        p["sold"] += buy_qty
                        
                        # Tính tiền có áp dụng giảm giá
                        discounted_price = p["price"] * (100 - p["discount"]) / 100
                        total_pay = int(discounted_price * buy_qty)
                        
                        print(f"=> Bán hàng thành công! Tổng tiền khách cần thanh toán: {total_pay:,} VNĐ")
                except ValueError:
                    print("[!] Số lượng mua không hợp lệ.")

        # Chức năng 3: Xử lý đổi trả
        case "3":
            print()
            raw_id = input("- Nhập mã sản phẩm khách muốn đổi/trả: ")
            return_id = raw_id.strip().upper()
            
            found_index = -1
            for i in range(len(product_list)):
                if product_list[i]["product_id"] == return_id:
                    found_index = i
                    break
                    
            if found_index == -1:
                print("[!] Không tìm thấy sản phẩm cần đổi trả.")  # Bẫy 4
            else:
                try:
                    return_qty = int(input("- Nhập số lượng đổi/trả: "))
                    p = product_list[found_index]
                    
                    if return_qty <= 0:
                        print("[!] Số lượng đổi trả không hợp lệ.")
                    elif return_qty > p["sold"]:
                        print("[!] Số lượng đổi/trả không được vượt quá số lượng đã bán.")  # Bẫy 5
                    else:
                        # Hợp lệ: Xử lý đổi trả
                        p["sold"] -= return_qty
                        p["quantity"] += return_qty
                        p["returned"] += return_qty
                        
                        # Hoàn tiền theo giá hiện tại sau giảm giá
                        discounted_price = p["price"] * (100 - p["discount"]) / 100
                        refund_amount = int(discounted_price * return_qty)
                        
                        print(f"=> Xử lý đổi trả thành công! Số tiền cần hoàn lại cho khách: {refund_amount:,} VNĐ")
                except ValueError:
                    print("[!] Số lượng đổi trả không hợp lệ.")

        # Chức năng 4: Áp dụng giảm giá
        case "4":
            print()
            raw_id = input("- Nhập mã sản phẩm cần áp dụng giảm giá: ")
            discount_id = raw_id.strip().upper()
            
            found_index = -1
            for i in range(len(product_list)):
                if product_list[i]["product_id"] == discount_id:
                    found_index = i
                    break
                    
            if found_index == -1:
                print("[!] Không tìm thấy sản phẩm.")
            else:
                try:
                    discount_pct = int(input("- Nhập phần trăm giảm giá (0-70): "))
                    if 0 <= discount_pct <= 70:
                        product_list[found_index]["discount"] = discount_pct
                        print(f"=> Cập nhật giảm giá {discount_pct}% cho sản phẩm thành công!")
                    else:
                        print("[!] Phần trăm giảm giá không hợp lệ.")  # Bẫy 6
                except ValueError:
                    print("[!] Phần trăm giảm giá không hợp lệ.")

        # Chức năng 5: Nhập thêm hàng vào kho
        case "5":
            print()
            raw_id = input("- Nhập mã sản phẩm cần nhập thêm: ")
            restock_id = raw_id.strip().upper()
            
            found_index = -1
            for i in range(len(product_list)):
                if product_list[i]["product_id"] == restock_id:
                    found_index = i
                    break
                    
            if found_index == -1:
                print("[!] Không tìm thấy sản phẩm cần nhập kho.")
            else:
                try:
                    restock_qty = int(input("- Nhập số lượng nhập thêm: "))
                    if restock_qty <= 0:
                        print("[!] Số lượng nhập kho không hợp lệ.")
                    else:
                        product_list[found_index]["quantity"] += restock_qty
                        print(f"=> Đã nhập thêm {restock_qty} sản phẩm vào kho thành công!")
                except ValueError:
                    print("[!] Số lượng nhập kho không hợp lệ.")

        # Chức năng 6: Thoát chương trình
        case "6":
            print("\nThoát chương trình.")
            break

        # Bẫy 7: Lựa chọn menu không hợp lệ
        case _:
            print("\n[!] Lựa chọn không hợp lệ, vui lòng nhập lại!")