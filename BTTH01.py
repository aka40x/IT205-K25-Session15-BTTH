inventory_stock = 100
total_revenue = 0.0

def add_stock(amount):
    global inventory_stock
    inventory_stock += amount

def process_sale(quantity):
    global inventory_stock
    if quantity > inventory_stock:
        print(f"Lỗi: Không đủ hàng trong kho. Tồn kho hiện tại chỉ còn {inventory_stock}.")
        return False
    return True

def calculate_final_price(quantity, price):
    subtotal = quantity * price
    discount = 0.0
    if subtotal >= 1000:
        discount = subtotal * 0.10
    after_discount = subtotal - discount
    vat = after_discount * 0.08
    final_total = after_discount + vat

    print("-> Hóa đơn chi tiết:")
    print(f"Số lượng: {quantity} | Đơn giá: ${price}")
    print(f"Tạm tính: ${subtotal}")
    if discount > 0:
        print(f"Giảm giá (10%): ${discount}")
    print(f"Thuế VAT (8%): ${vat}")
    print(f"Tổng thanh toán: ${final_total}")

    return final_total

def print_report():
    print("--- BÁO CÁO KINH DOANH ---")
    print(f"Tồn kho hiện tại: {inventory_stock} sản phẩm")
    print(f"Tổng doanh thu: ${total_revenue}")

while True:
    print("\n========== TECHSTORE MANAGEMENT SYSTEM ==========")
    print("1. Nhập thêm hàng vào kho")
    print("2. Bán hàng (Tính toán hóa đơn)")
    print("3. Xem báo cáo tổng quan")
    print("4. Thoát chương trình")
    print("=================================================")
    choice = input("Chọn chức năng (1-4): ")

    if choice == "1":
        print("--- NHẬP HÀNG ---")
        try:
            amount = int(input("Nhập số lượng sản phẩm muốn thêm: "))
        except ValueError:
            print("Dữ liệu nhập vào phải là số nguyên.")
            continue
        if amount <= 0:
            print("Dữ liệu nhập vào phải lớn hơn 0.")
            continue
        add_stock(amount)
        print(f"Đã nhập thành công {amount} sản phẩm.")
        print(f"Tồn kho hiện tại: {inventory_stock}")

    elif choice == "2":
        print("--- BÁN HÀNG ---")
        try:
            quantity = int(input("Nhập số lượng mua: "))
        except ValueError:
            print("Dữ liệu nhập vào phải là số nguyên.")
            continue
        if quantity <= 0:
            print("Dữ liệu nhập vào phải lớn hơn 0.")
            continue

        try:
            price = float(input("Nhập đơn giá ($): "))
        except ValueError:
            print("Dữ liệu nhập vào phải là số.")
            continue
        if price <= 0:
            print("Dữ liệu nhập vào phải lớn hơn 0.")
            continue

        if not process_sale(quantity):
            continue

        final_total = calculate_final_price(quantity, price)
        inventory_stock -= quantity
        total_revenue += final_total
        print("Đã bán thành công!")

    elif choice == "3":
        print_report()

    elif choice == "4":
        print("Đã thoát chương trình. Tạm biệt!")
        break

    else:
        print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 4.")