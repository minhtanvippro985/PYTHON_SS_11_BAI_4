product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7
    }
]



while True:
    choice = input("""

===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====
1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho
2. Bán sản phẩm cho khách hàng
3. Nhập thêm hàng vào kho
4. Xem báo cáo doanh thu
5. Thoát chương trình

""")
    match choice:
        case "1":
            # print(len(product_list))
            if len(product_list) == 0:
                print("Danh sách hiện đang trống")
            else:
                for product_id , product_info in enumerate(product_list , start= 1):
                    if product_info["quantity"] == 0:
                        status = "Hết hàng"
                    elif product_info["quantity"] <= 5:
                        status = "Sắp hết hàng"
                    elif product_info["quantity"] > 5:
                        status = "Còn hàng"
                    print(f"""{product_id} - {product_info['product_id']} | Tên : {product_info['product_name']}| Gía : {product_info['price']}| Số lượng : {product_info['quantity']} | Đã bán : {product_info['sold']} | Trạng thái : {status}""")


        case "2":
            input_product_id = input("Nhập id sản phẩm mà bạn muốn mua :  ").strip().upper()
            if input_product_id == "":
                print("Không được để trống thông tin")
                continue
            found_product = False
            for product in product_list:
                if product["product_id"] == input_product_id:
                    print(f"Đã tìm thấy sản phẩm {product['product_id']} - {product['product_name']}")
                    found_product = True
                    try:
                        buy_amount = int(input("Nhập số lượng sản phẩm khách mua : "))
                    except ValueError:
                        print("Nhập sai định dạng!")
                        break
                    if buy_amount <= 0 :
                        print("Số lượng mua phải là mộ số dương!")
                        break
                    elif buy_amount > product['quantity']:
                        print("Không đủ hàng") 
                    else:
                        product['sold'] = product['sold'] + buy_amount

                        product["quantity"] = product["quantity"] - buy_amount
                        total_amount = product['price'] * buy_amount
                        print(f"Kho còn lại {product['quantity']} sản phẩm")
                        print(f"Tổng số tiền khách phải chi {total_amount} VND")


            if found_product == False:
                print(f"Không tìm thấy sản phẩm nào có mã {input_product_id}")
        case "3":
            input_quanity_id = input("Nhập id sản phẩm mà bạn muốn nhập thêm hàng :  ").strip().upper()
            if input_quanity_id == "":
                print("Không được để trống thông tin")
                continue
            found_product = False
            for product in product_list:
                if product["product_id"] == input_quanity_id:
                    print(f"Đã tìm thấy sản phẩm {product['product_name']} - Tồn kho {product['quantity']}")
                    found_product = True
                    try:
                        quantity_add = int(input("Nhập số lượng sản phẩm nhập thêm vào : "))
                    except ValueError:
                        print("Nhập sai định dạng!")
                        break
                    if quantity_add <= 0 :
                        print("Số lượng nhập vào phải là mộ số dương!")
                        break
                    else:
                        product["quantity"] = product["quantity"] + quantity_add
                        print(f"Đã nhập {quantity_add} sản phẩm vào {product['product_name']}")
                        print(f"Kho còn lại {product['product_name']} giờ có : {product['quantity']} sản phẩm")


            if found_product == False:
                print(f"Không tìm thấy sản phẩm nào có mã {input_quanity_id}")
        
        case "4":
            if len(product_list) == 0 :
                print("Hiện chưa có sản phẩm nào")
            else:
               
                total_revenue = 0

                best_product = max(product_list, key=lambda product: product['sold'] * product['price'])
                # lamda là một hàm thu gọn  , ẩn danh 
                # def tinh_doanh_thu(p):
                #      return p['sold'] * p['price']
              
                print("==== BÁO CÁO DOANH THU CỬA HÀNG YODY ====")
                for product_index , product_inf in enumerate(product_list , start= 1):
                    revenue_prod = product_inf['sold'] * product_inf['price']
                    print(f"{product_index}. {product_inf['product_name']} | Đã bán {product_inf['sold']} | Doanh thu {revenue_prod} VND")
                    total_revenue = total_revenue + revenue_prod
                   
                       
                if total_revenue == 0:
                    print("Chưa có doanh thu phát sinh")
                else:
                    print(f"Tổng doanh thu {total_revenue} VND")  
                    print(f"Sản phẩm có doanh thu lơn nhất là {best_product['product_name']}")
        case "5":
            print("Thoát chương trình")
            break
        case _ :
            print("Lựa chọn không hợp lệ")