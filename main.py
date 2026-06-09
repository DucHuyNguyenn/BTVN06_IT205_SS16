blood_inventory = [
    "BL001-Nguyen Van A-O+-250-31/12/2026",
    "BL002-Tran Thi B-A--350-15/11/2026",
    "BL003-Le Van C-AB+-250-20/10/2026"
]


# ==========================
# CHỨC NĂNG 1
# ==========================
def display_inventory(inventory):

    if len(inventory) == 0:
        print("Kho máu hiện chưa có túi máu nào.")
        return

    total_volume = 0

    print("\n--- DANH SÁCH KHO MÁU ---")
    print("Mã Túi | Người Hiến       | Nhóm Máu | Thể Tích | Ngày Hết Hạn")
    print("-" * 62)

    for blood_bag in inventory:

        info = blood_bag.rsplit("-", 2)

        code = info[0].split("-", 1)[0]
        donor = info[0].split("-", 1)[1]

        blood_type = info[1]
        volume = info[2].split("-", 1)[0]
        expiry = info[2].split("-", 1)[1]

        total_volume += int(volume)

        print(
            f"{code:<6} | "
            f"{donor:<15} | "
            f"{blood_type:<8} | "
            f"{volume:<5} ml | "
            f"{expiry}"
        )

    print("-" * 62)
    print(f"Tổng thể tích máu trong kho: {total_volume} ml.")


# ==========================
# CHỨC NĂNG 2
# ==========================
def add_blood_bag(inventory):

    print("\n--- NHẬP TÚI MÁU MỚI ---")

    blood_id = input("Nhập mã túi máu mới: ").strip().upper()

    if blood_id == "":
        print("\nLỗi: Mã túi máu không được để trống!")
        return

    for bag in inventory:
        if bag.startswith(blood_id):
            print(f"\nLỗi: Mã túi máu {blood_id} đã tồn tại! Vui lòng nhập mã khác.")
            return

    donor = input("Nhập tên người hiến: ").strip()

    if donor == "":
        print("\nLỗi: Tên người hiến không được để trống!")
        return

    donor = donor.title()

    blood_type = input("Nhập nhóm máu: ").strip().upper()

    volume = input("Nhập thể tích (ml): ").strip()

    if not volume.isdigit() or int(volume) <= 0:
        print("\nLỗi: Thể tích phải là số nguyên lớn hơn 0!")
        return

    expiry = input("Nhập ngày hết hạn (DD/MM/YYYY): ").strip()

    new_bag = "-".join(
        [
            blood_id,
            donor,
            blood_type,
            volume,
            expiry
        ]
    )

    inventory.append(new_bag)

    print(f"\nThành công: Đã nhập túi máu {blood_id} vào kho!")
    print("\nSau khi chuẩn hóa, dữ liệu được lưu vào list là:")
    print(new_bag)


# ==========================
# CHỨC NĂNG 3
# ==========================
def update_expiry(inventory):

    print("\n--- GIA HẠN / SỬA NGÀY HẾT HẠN ---")

    blood_id = input(
        "Nhập mã túi máu cần cập nhật: "
    ).strip().upper()

    if blood_id == "":
        print("\nLỗi: Mã túi máu không được để trống!")
        return

    for index, bag in enumerate(inventory):

        if bag.startswith(blood_id):

            parts = bag.rsplit("-", 2)

            volume = parts[2].split("-", 1)[0]

            new_expiry = input(
                "Nhập ngày hết hạn mới: "
            ).strip()

            parts[2] = volume + "-" + new_expiry

            inventory[index] = "-".join(parts)

            print(
                f"\nThành công: Đã cập nhật ngày hết hạn cho túi máu {blood_id}!"
            )

            return

    print(f"\nLỗi: Không tìm thấy túi máu {blood_id} trong kho!")


# ==========================
# CHỨC NĂNG 4
# ==========================
def remove_blood_bag(inventory):

    print("\n--- XUẤT / HỦY TÚI MÁU ---")

    blood_id = input(
        "Nhập mã túi máu cần xuất/hủy: "
    ).strip().upper()

    if blood_id == "":
        print("\nLỗi: Mã túi máu không được để trống!")
        return

    for index, bag in enumerate(inventory):

        if bag.startswith(blood_id):

            inventory.pop(index)

            print(
                f"\nThành công: Đã xuất túi máu {blood_id} khỏi kho!"
            )

            return

    print(f"\nLỗi: Không tìm thấy túi máu {blood_id} trong kho!")


# ==========================
# MAIN
# ==========================
def main():

    while True:

        print("""
=== HỆ THỐNG QUẢN LÝ KHO MÁU RIKKEI ===
1. Xem danh sách túi máu trong kho
2. Nhập túi máu mới
3. Gia hạn / Sửa ngày hết hạn
4. Xuất / Hủy túi máu
5. Thoát chương trình
========================================
""")

        choice = input("Chọn chức năng (1-5): ").strip()

        match choice:

            case "1":
                display_inventory(blood_inventory)

            case "2":
                add_blood_bag(blood_inventory)

            case "3":
                update_expiry(blood_inventory)

            case "4":
                remove_blood_bag(blood_inventory)

            case "5":
                print("Cảm ơn bác sĩ đã sử dụng hệ thống. Hẹn gặp lại!")
                break

            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")


main()