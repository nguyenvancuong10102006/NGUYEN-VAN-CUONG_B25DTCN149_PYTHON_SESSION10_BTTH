# Input
# Dữ liệu giỏ hàng: list chứa các list con [ID, Tên, Số lượng, Đơn giá
# Tương tác người dùng: nhập lựa chọn menu (1–5). nhập thông tin sản phẩm (ID, tên, số lượng, đơn giá)

# Output
#Hiển thị giỏ hàng dạng bảng.
#Tổng số lượng và tổng tiền.
#Thông báo khi thêm/cập nhật/xóa thành công hoặc báo lỗi khi dữ liệu không hợp lệ

# Giải pháp
#Dùng vòng lặp while True để hiển thị menu
#Dùng try/except để kiểm tra input hợp lệ (menu, số lượng, đơn giá
#Các thao tác cính:
#append() để thêm sản phẩm mới.
#remove() để xóa sản phẩm theo ID.
#for loop hoặc index() để cập nhật số lượng.
#sum() để tính tổng số lượng và tổng tiền.

# PSEUDOCODE
# while True:
# in menu
#if choice == 1:
#in bảng giỏ hàng + tổng tiền
#elif choice == 2:
#nhập ID, tên, số lượng, đơn giá
#nếu ID tồn tại -> cộng dồn số lượng
#nếu không -> append sản phẩm mới
#elif choice == 3:
#nhập ID, số lượng mới
#nếu tồn tại -> cập nhật số lượng
#nếu không -> báo lỗi
#elif choice == 4:
#nhập ID
#nếu tồn tại -> remove
#nếu không -> báo lỗi
#elif choice == 5:
#break
#else:
#báo lỗi nhập sai menu

cart_items = [["P001", "Dien thoai iPhone 15", 1, 25000000],["P002", "Op lung Silicon", 2, 150000]]

while True:
    print("\n--- MENU ---")
    print("1. Xem giỏ hàng và tổng tiền")
    print("2. Thêm/Tăng số lượng sản phẩm")
    print("3. Cập nhật số lượng sản phẩm")
    print("4. Xóa sản phẩm khỏi giỏ hàng")
    print("5. Thoát chương trình")

    choice = input("Chọn chức năng (1-5): ")

    if choice == "1":
        total_qty = 0
        total_price = 0
        
        print("=" * 110)
        print("\n                                                    CHI TIẾT RÕ HÀNG                                                     ")
        print("=" * 110)
        print("{:<35}| {:<25}| {:<20}| {:<25}".format("ID", "Tên sản phẩm", "Số lượng", "Đơn giá"))
        for item in cart_items:
            print("=" * 110)
            print("{:<35}| {:<25}| {:<20}| {:<25}".format(item[0], item[1], item[2], item[3]))
            total_qty += item[2]
            total_price += item[2] * item[3]
        print("=" * 110)
        print(f"Tổng số lượng: {total_qty}")
        print(f"Tổng tiền: {total_price:,} VND")

    elif choice == "2":
        pid = input("Nhập mã sản phẩm: ")
        name = input("Nhập tên sản phẩm: ")
        try:
            qty = int(input("Nhập số lượng: "))
            price = int(input("Nhập đơn giá: "))
            if qty <= 0 or price < 0:
                print("Lỗi: Số lượng và đơn giá phải > 0")
                continue
        except ValueError:
            print("Lỗi: Số lượng và đơn giá phải là số nguyên")
            continue

        found = False
        for item in cart_items:
            if item[0] == pid:
                item[2] += qty
                found = True
                print("Đã cập nhật số lượng sản phẩm")
                break
        if not found:
            cart_items.append([pid, name, qty, price])
            print("Đã thêm sản phẩm mới")

    elif choice == "3":
        pid = input("Nhập mã sản phẩm cần cập nhật: ")
        try:
            new_qty = int(input("Nhập số lượng mới: "))
            if new_qty <= 0:
                print("Lỗi: Số lượng phải > 0")
                continue
        except ValueError:
            print("Lỗi: Số lượng phải là số nguyên")
            continue

        found = False
        for item in cart_items:
            if item[0] == pid:
                item[2] = new_qty
                found = True
                print("Đã cập nhật số lượng.")
                break
        if not found:
            print("Mã sản phẩm không tồn tại trong giỏ hàng.")

    elif choice == "4":
        pid = input("Nhập mã sản phẩm cần xóa: ")
        found = False
        for item in cart_items:
            if item[0] == pid:
                cart_items.remove(item)
                found = True
                print("Đã xóa sản phẩm.")
                break
        if not found:
            print("Mã sản phẩm không tồn tại trong giỏ hàng.")

    elif choice == "5":
        print("Thoát chương trình. Cảm ơn bạn đã sử dụng!")
        break

    else:
        print("Lỗi: Vui lòng chọn số từ 1-5.")
