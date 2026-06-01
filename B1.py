cart_items = [
         {
         	"id": "P001", 
         	"name": "Dien thoai iPhone 15",
         	"number": 1,
         	"price": 25000000
         },
         {
         	"id": "P002",
         	"name": "Op lung Silicon", 
         	"number": 2, 
         	"price": 150000
         }
]

while True:
    print("\n===========================================")
    print("	      SHOPEE CART MANAGEMENT SYSTEM       ")
    print("1. Xem chi tiết giỏ hàng & Tính tổng tiền")
    print("2. Thêm sản phẩm mới / Cộng dồn số lượng")
    print("3. Cập nhật số lượng của một sản phẩm")
    print("4. Xóa sản phẩm khỏi giỏ hàng")
    print("5. Thoát chương trình")
    print("===========================================")
    choose = input("Mời bạn chọn chức năng (1-5): ")
    match choose:
        case "1":
            print("--- CHI TIẾT GIỎ HÀNG ---")
            print(f"{'STT':<3} | {'Mã SP':<5} | {'Tên Sản Phẩm':<20} | {'SL':<4} | {'Đơn giá':<20} | {'Thành tiền':<20}")
            total = 0
            total_quantity = 0
            for index, item in enumerate(cart_items, start=1):
                total_item_price = item["number"] * item["price"]
                total += total_item_price
                total_quantity += item['number']
                print(
					f"{index:<3} | "
					f"{item['id']:<5} | "
					f"{item['name']:<20} | "
					f"{item['number'] :<4} | "
					f"{f'{item['price']:,}đ':<20} | "
					f"{f'{total_item_price:,}đ':<20}"
				)
            print(f"=> Tổng số lượng sản phẩm trong giỏ: {total_quantity}")
            print(f"=> TỔNG TIỀN THANH TOÁN: {total:,}đ")
        
        case "2":
            found = False
            add_id = input("Nhập mã sản phẩm bạn muốn thêm: ").strip().upper()

            for product in cart_items:
                if add_id == product["id"]:
                    found = True
                    add_quantity = input("Nhập số lượng sản phẩm muốn thêm: ").strip()
                    if not add_quantity.isdigit() or int(add_quantity) <= 0:
                        print("Vui lòng nhập số lượng > 0!")
                    else:
                        product["number"] += int(add_quantity)
                        print("Cộng dồn số lượng thành công!")
                    break

            if not found:
                add_new_name = input("Nhập tên sản phẩm mới: ").strip()
                while True:
                    add_new_quantity = input("Nhập số lượng: ").strip()
                    if not add_new_quantity.isdigit() or int(add_new_quantity) <= 0:
                        print("Vui lòng nhập số lượng > 0!")
                        continue
                    add_new_quantity = int(add_new_quantity)
                    break

                while True:
                    add_new_price = input("Nhập đơn giá: ").strip()
                    if not add_new_price.isdigit() or int(add_new_price) < 0:
                        print("Vui lòng nhập đơn giá hợp lệ!")
                        continue
                    add_new_price = int(add_new_price)
                    break
                new_product = {
                    "id": add_id,
                    "name": add_new_name,
                    "number": add_new_quantity,
                    "price": add_new_price
                }
                cart_items.append(new_product)
                print("Thêm sản phẩm mới thành công!")
        
        case "3":
            found = False
            add_id = input("Nhập mã sản phẩm bạn muốn cập nhật: ").strip().upper()
            for product in cart_items:
                if add_id == product["id"]:
                    found = True
                    add_quantity = input("Nhập số lượng sản phẩm bạn muốn cập nhật: ").strip()
                    if not add_quantity.isdigit():
                        print("Vui lòng nhập số > 0!")
                        continue
                    else:
                        product["number"] = int(add_quantity)
                        print("Cập nhật số lượng thành công!")
                        break

            if found == False:
                print("Không tìm thấy sản phẩm!")
                continue
        
        case "4":
            found = False
            add_id = input("Nhập mã sản phẩm bạn muốn xóa: ").strip().upper()
            for product in cart_items:
                if add_id == product["id"]:
                    found = True
                    cart_items.remove(product)

            if found == False:
                print("Không tìm thấy sản phẩm!")
                continue