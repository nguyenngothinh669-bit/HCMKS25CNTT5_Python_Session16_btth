blood_inventory = [
    "BL001-Nguyen Van A-O+-250-31/12/2026",
    "BL002-Tran Thi B-A--350-15/11/2026",
    "BL003-Le Van C-AB+-250-20/10/2026"
]


def parse_bag(bag):
    """Split a blood bag string into parts: [bag_id, donor_name, blood_type, volume, expiry_date]"""
    parts = bag.split("-")
    bag_id = parts[0]
    donor_name = parts[1]
    expiry_date = parts[-1]
    volume = parts[-2]
    blood_type = "-".join(parts[2:-2])
    return [bag_id, donor_name, blood_type, volume, expiry_date]


def display_inventory(inventory):
    print("\n--- DANH SÁCH KHO MÁU ---")
    if not inventory:
        print("Kho máu hiện chưa có túi máu nào.")
        return

    header = f"{'Mã Túi':<7}| {'Người Hiến':<17}| {'Nhóm Máu':<9}| {'Thể Tích':<9}| {'Ngày Hết Hạn'}"
    print(header)
    print("-" * 62)

    total_volume = 0
    for bag in inventory:
        bag_id, donor_name, blood_type, volume, expiry_date = parse_bag(bag)
        total_volume += int(volume)
        print(f"{bag_id:<7}| {donor_name:<17}| {blood_type:<9}| {volume} ml   | {expiry_date}")

    print("-" * 62)
    print(f"Tổng thể tích máu trong kho: {total_volume} ml.")


def add_blood_bag(inventory):
    print("\n--- NHẬP TÚI MÁU MỚI ---")

    bag_id = input("Nhập mã túi máu mới: ").strip().upper()
    if not bag_id:
        print("\nLỗi: Mã túi máu không được để trống!")
        return

    for bag in inventory:
        if parse_bag(bag)[0] == bag_id:
            print(f"\nLỗi: Mã túi máu {bag_id} đã tồn tại! Vui lòng nhập mã khác.")
            return

    donor_name = input("Nhập tên người hiến: ").strip().title()
    if not donor_name:
        print("\nLỗi: Tên người hiến không được để trống!")
        return

    blood_type = input("Nhập nhóm máu: ").strip().upper()
    if not blood_type:
        print("\nLỗi: Nhóm máu không được để trống!")
        return

    volume_input = input("Nhập thể tích (ml): ").strip()
    try:
        volume = int(volume_input)
        if volume <= 0:
            raise ValueError
    except ValueError:
        print("\nLỗi: Thể tích phải là số nguyên lớn hơn 0!")
        return

    expiry_date = input("Nhập ngày hết hạn (DD/MM/YYYY): ").strip()
    if not expiry_date:
        print("\nLỗi: Ngày hết hạn không được để trống!")
        return

    new_bag = "-".join([bag_id, donor_name, blood_type, str(volume), expiry_date])
    inventory.append(new_bag)
    print(f"\nThành công: Đã nhập túi máu {bag_id} vào kho!")


def update_expiry(inventory):
    print("\n--- GIA HẠN / SỬA NGÀY HẾT HẠN ---")

    bag_id = input("Nhập mã túi máu cần cập nhật: ").strip().upper()
    if not bag_id:
        print("\nLỗi: Mã túi máu không được để trống!")
        return

    for i, bag in enumerate(inventory):
        parts = parse_bag(bag)
        if parts[0] == bag_id:
            new_expiry = input("Nhập ngày hết hạn mới: ").strip()
            if not new_expiry:
                print("\nLỗi: Ngày hết hạn không được để trống!")
                return
            parts[4] = new_expiry
            inventory[i] = "-".join(parts)
            print(f"\nThành công: Đã cập nhật ngày hết hạn cho túi máu {bag_id}!")
            return

    print(f"\nLỗi: Không tìm thấy túi máu {bag_id} trong kho!")


def remove_blood_bag(inventory):
    print("\n--- XUẤT / HỦY TÚI MÁU ---")

    bag_id = input("Nhập mã túi máu cần xuất/hủy: ").strip().upper()
    if not bag_id:
        print("\nLỗi: Mã túi máu không được để trống!")
        return

    for bag in inventory:
        if parse_bag(bag)[0] == bag_id:
            inventory.remove(bag)
            print(f"\nThành công: Đã xuất túi máu {bag_id} khỏi kho!")
            return

    print(f"\nLỗi: Không tìm thấy túi máu {bag_id} trong kho!")


def main():
    while True:
        print("\n=== HỆ THỐNG QUẢN LÝ KHO MÁU RIKKEI ===")
        print("1. Xem danh sách túi máu trong kho")
        print("2. Nhập túi máu mới")
        print("3. Gia hạn / Sửa ngày hết hạn")
        print("4. Xuất / Hủy túi máu")
        print("5. Thoát chương trình")
        print("========================================")

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            display_inventory(blood_inventory)
        elif choice == "2":
            add_blood_bag(blood_inventory)
        elif choice == "3":
            update_expiry(blood_inventory)
        elif choice == "4":
            remove_blood_bag(blood_inventory)
        elif choice == "5":
            print("Cảm ơn bác sĩ đã sử dụng hệ thống. Hẹn gặp lại!")
            break
        else:
            print("\nLựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")


main()