
def clock_in(list):
    while True:
        found = False
        new_id = input("Nhập mã nhân viên: ").strip().upper()
        if new_id == "":
            print("Không để trống mã nhân viên")
        else:
            for i in list:
                if i["id"] == new_id:
                    found = True
                    print("Mã nhân viên trùng")
            if not found:
                break
    while True:
        new_name = input("Nhập tên nhân viên: ").strip().title()
        if new_name == "":
            print("Không để trống tên nhân viên")
        else:
            break
    while True:
        new_in = input("Nhập giờ vào (HH:MM): ").strip()
        if new_in == "":
            print("Không để trống giờ vào")
        else:
            break
    list.append(
        {"id": new_id, "name": new_name, "times": (new_in, None)}
    )
    print(f"Thành công: Đã ghi nhận {new_id} chấm công vào lúc {new_in}!")
    


