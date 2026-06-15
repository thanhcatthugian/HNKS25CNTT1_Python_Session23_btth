def clock_out(list):
    while True:
        found = False
        new_id = input("Nhập mã nhân viên: ").strip().upper()
        if new_id == "":
            print("Không để trống mã nhân viên")
        else:
            for i in list:
                if i["id"] == new_id:
                    found = True
                    while True:
                        new_in = input("Nhập giờ ra (HH:MM): ").strip()
                        if new_in == "":
                            print("Không để trống giờ ra")
                        else:
                            i["times"] = (i["times"][1],new_in)
                            break
            if not found:
                print("Không tìm thấy nhân viên")
            else:
                print(f"Thành công: Đã ghi nhận {new_id} rời đi vào lúc {new_in}!")
                break
    