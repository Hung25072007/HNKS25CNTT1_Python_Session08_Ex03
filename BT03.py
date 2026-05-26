""" 
    Chức năng 1: Nhập dữ liệu đơn hàng và xem báo cáo thống kê
    Input: sender_name, sender_phone, pickup_address, receiver_name, receiver_phone, delivery_address, delivery_note
    Ouput: 
    Tên người gửi chuẩn hóa
    Tên người nhận chuẩn hóa
    Địa chỉ lấy hàng chuẩn hóa
    Địa chỉ giao hàng chuẩn hóa
    Ghi chú giao hàng
    Độ dài ghi chú
    Số lượng từ trong ghi chú
    Ghi chú viết thường
    Ghi chú viết hoa
    Chức năng 2: Chuẩn hóa mã đơn hàng
    Input: Mã đơn hàng
    Output: Mã đơn hàng chuẩn hóa
    Chức năng 3: Ẩn số điện thoại
    Input: SĐT người gửi, SĐT người nhận
    Output: SĐT sau khi ẩn
    Chức năng 4: Tìm kiếm và thay thế từ khóa
    Input: Từ khóa cần tìm, Từ khóa thay thế
    Output: Số lần xuất hiện, Ghi chú sau khi thay thế
 """

delivery_note = ""
sender_phone = ""
receiver_phone = ""

while True:

    print("\n" + "=" * 60)
    print("     HỆ THỐNG QUẢN LÝ ĐƠN GIAO HÀNG GRAB EXPRESS")
    print("=" * 60)

    print("1. Nhập dữ liệu đơn hàng và xem báo cáo")
    print("2. Chuẩn hóa mã đơn hàng")
    print("3. Ẩn số điện thoại khách hàng")
    print("4. Tìm kiếm và thay thế từ khóa")
    print("5. Thoát chương trình")

    print("=" * 60)

    choice = input("Mời bạn chọn chức năng (1-5): ").strip()

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ")
        continue

    choice = int(choice)

    if choice < 1 or choice > 5:
        print("Lựa chọn không hợp lệ")
        continue

    if choice == 1:

        sender_name = input(
            "Nhập tên người gửi: "
        ).strip()

        if sender_name == "":
            print("Tên người gửi không được bỏ trống")
            continue

        sender_phone = input(
            "Nhập SĐT người gửi: "
        ).strip()

        if sender_phone == "":
            print("Số điện thoại người gửi không được bỏ trống")
            continue

        pickup_address = input(
            "Nhập địa chỉ lấy hàng: "
        ).strip()

        if pickup_address == "":
            print("Địa chỉ lấy hàng không được bỏ trống")
            continue

        receiver_name = input(
            "Nhập tên người nhận: "
        ).strip()

        if receiver_name == "":
            print("Tên người nhận không được bỏ trống")
            continue

        receiver_phone = input(
            "Nhập SĐT người nhận: "
        ).strip()

        if receiver_phone == "":
            print("Số điện thoại người nhận không được bỏ trống")
            continue

        delivery_address = input(
            "Nhập địa chỉ giao hàng: "
        ).strip()

        if delivery_address == "":
            print("Địa chỉ giao hàng không được bỏ trống")
            continue

        delivery_note = input(
            "Nhập ghi chú giao hàng: "
        ).strip()

        if delivery_note == "":
            print("Ghi chú giao hàng không được bỏ trống")
            continue

        sender_name = sender_name.title()

        receiver_name = receiver_name.title()

        pickup_address = " ".join(
            pickup_address.split()
        )

        delivery_address = " ".join(
            delivery_address.split()
        )

        print("\n========== BÁO CÁO ĐƠN HÀNG ==========")
        print(f"Tên người gửi: {sender_name}")
        print(f"Tên người nhận: {receiver_name}")
        print(f"Địa chỉ lấy hàng: {pickup_address}")
        print(f"Địa chỉ giao hàng: {delivery_address}")
        print(f"Ghi chú giao hàng: {delivery_note}")
        print(f"Độ dài ghi chú: {len(delivery_note)} ký tự")
        print(f"Số lượng từ trong ghi chú: {len(delivery_note.split())}")
        print(f"Ghi chú viết thường: {delivery_note.lower()}")
        print(f"Ghi chú viết hoa: {delivery_note.upper()}")

    elif choice == 2:

        order_code = input(
            "Nhập mã đơn hàng: "
        ).strip()

        if order_code == "":
            print("Mã đơn hàng không được bỏ trống")
            continue

        order_code = order_code.upper()

        order_code = order_code.replace(
            " ",
            "-"
        )

        if not order_code.startswith("GRAB-"):
            order_code = "GRAB-" + order_code

        print(f"Mã đơn hàng chuẩn hóa: {order_code}")

    elif choice == 3:

        if not sender_phone.isdigit():
            print("Số điện thoại người gửi không hợp lệ")
        elif len(sender_phone) != 10:
            print(
                "Số điện thoại không hợp lệ: Số điện thoại phải có đúng 10 ký tự"
            )
        else:

            hidden_sender_phone = (
                sender_phone[:3]
                + "*****"
                + sender_phone[-2:]
            )

            print(
                f"SĐT người gửi: {hidden_sender_phone}"
            )
        if not receiver_phone.isdigit():
            print("Số điện thoại người nhận không hợp lệ")

        elif len(receiver_phone) != 10:
            print(
                "Số điện thoại không hợp lệ: Số điện thoại phải có đúng 10 ký tự"
            )

        else:
            hidden_receiver_phone = (
                receiver_phone[:3]
                + "*****"
                + receiver_phone[-2:]
            )

            print(
                f"SĐT người nhận: {hidden_receiver_phone}"
            )
    elif choice == 4:

        if delivery_note == "":
            print("Chưa có ghi chú giao hàng để tìm kiếm")
            continue
        find_keyword = input(
            "Nhập từ khóa cần tìm: "
        ).strip()

        replace_keyword = input(
            "Nhập từ khóa thay thế: "
        ).strip()

        keyword_count = delivery_note.count(
            find_keyword
        )
        if keyword_count > 0:

            new_note = delivery_note.replace(
                find_keyword,
                replace_keyword
            )

            print(
                f"Số lần xuất hiện của từ khóa: {keyword_count}"
            )

            print("Ghi chú sau khi thay thế:")

            print(new_note)
        else:
            print(
                "Không tìm thấy từ khóa trong ghi chú giao hàng"
            )
    elif choice == 5:

        print("Thoát chương trình")
        break